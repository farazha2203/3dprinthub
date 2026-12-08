#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

ROOT="/home/sfkilvrs/3dprinthub"
PY="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
DB="sfkilvrs_EmiAdmin_3dprinthub"
HOST_BRANCH="release/phase50-a2j-hero-20260915"
RELEASE_BRANCH="release/phase50-a2u-order-journey-base-20261207"
BASE="6f2ec56d876889279a6a60f3abec2b2d0b4f8d15"
TARGET="${1:-}"
BACKUPS="/home/sfkilvrs/3dprinthub-deploy-backups"
BACKUP="$BACKUPS/$(date +%Y%m%d-%H%M%S)-phase50-a2u-customer-journey-polish"
DELTA="$(mktemp)"
PROBE="$BACKUPS/.a2u-customer-quota-probe-$(date +%s)-$$"
trap 'rm -f -- "$DELTA" "$PROBE"' EXIT
fail(){ echo "PHASE50_A2U_CUSTOMER_DEPLOY_FAIL=$1" >&2; exit 1; }

[[ "$TARGET" =~ ^[0-9a-f]{40}$ ]] || fail target_sha_invalid
cd "$ROOT"
test -d .git && test -x "$PY" && test -f .env || fail project_python_or_env_missing
test "$(id -un)" = sfkilvrs || fail wrong_host_user
test "$(hostname -f)" = nphost4.parsblog.com || fail wrong_host
test "$(git branch --show-current)" = "$HOST_BRANCH" || fail wrong_host_branch
test "$(git rev-parse HEAD)" = "$BASE" || fail wrong_host_baseline
test -z "$(git status --porcelain --untracked-files=all)" || fail dirty_host
case "$(git remote get-url origin)" in *farazha2203/3dprinthub.git|*farazha2203/3dprinthub) ;; *) fail wrong_origin ;; esac
test -d "$BACKUPS" || fail backup_root_missing

"$PY" - <<'PY'
import re, subprocess
out = subprocess.run(["uapi", "StatsBar", "get_stats", "display=diskusage"], capture_output=True, text=True, check=True, timeout=30).stdout
used = re.search(r"(?m)^ *_count: *'?([0-9]+)", out)
limit = re.search(r"(?m)^ *_max: *'?([0-9]+)", out)
if not used or not limit or int(limit.group(1)) != 2000:
    raise SystemExit("CPANEL_QUOTA_UNVERIFIED")
free = 2000 - int(used.group(1))
if free < 28:
    raise SystemExit("CPANEL_BACKUP_HEADROOM_BELOW_28MB")
print(f"CPANEL_QUOTA_MB={used.group(1)}/2000 FREE={free}")
PY

reserve(){
  local count="$1"
  test ! -e "$PROBE" || fail quota_probe_path_busy
  dd if=/dev/zero of="$PROBE" bs=1048576 count="$count" conv=fsync status=none || fail "real_quota_reservation_failed_${count}MiB"
  test "$(stat -c %s "$PROBE")" -eq "$((count * 1048576))" || fail quota_reservation_incomplete
  rm -f -- "$PROBE"
  echo "REAL_ACCOUNT_RESERVE_MIB=$count PASS"
}
reserve 48

LIVE="$(git ls-remote origin "refs/heads/$RELEASE_BRANCH" | awk '{print $1}')"
test "$LIVE" = "$TARGET" || fail github_sha_changed
git fetch --no-tags origin "refs/heads/$RELEASE_BRANCH"
FETCHED="$(git rev-parse FETCH_HEAD)"
test "$FETCHED" = "$TARGET" || fail fetched_sha_changed
git merge-base --is-ancestor "$BASE" "$FETCHED" || fail not_fast_forward
git diff --name-only "$BASE" "$FETCHED" > "$DELTA"
while IFS= read -r changed; do
  case "$changed" in
    templates/website/customer/order_detail.html|website/views.py|website/test_order_journey.py|static/css/phase50-a2u-customer-order-journey.css|scripts/host/phase50_a2u_customer_journey_polish_deploy.sh|scripts/host/test_phase50_a2u_customer_journey_polish_deploy.py|docs/CURRENT_STATE.md|docs/ROADMAP.md|docs/CHANGELOG.md|docs/00_PROJECT_MASTER_ROADMAP_FA.md|docs/ERRORS.md|docs/REQUESTS.md|docs/PATHS.md|docs/HOST_CONSTRAINTS.md|docs/phases/PHASE50_A2U_ORDER_JOURNEY.md|docs/superpowers/plans/2026-12-08-customer-order-journey-polish.md) ;;
    *) fail "unexpected_release_file:$changed" ;;
  esac
done < "$DELTA"
for required in templates/website/customer/order_detail.html website/views.py website/test_order_journey.py static/css/phase50-a2u-customer-order-journey.css; do
  grep -Fxq "$required" "$DELTA" || fail "required_delta_missing:$required"
done
if grep -Eq '(^|/)migrations/[0-9]{4}_[^/]+\.py$|^requirements[^/]*\.txt$|^config/settings|(^|/)\.env$' "$DELTA"; then fail migration_dependency_settings_or_env_delta; fi

"$PY" manage.py check
"$PY" manage.py makemigrations --check --dry-run
"$PY" - "$DB" <<'PY'
import os, sys, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
if connection.vendor != "mysql" or connection.settings_dict.get("NAME") != sys.argv[1]:
    raise SystemExit("MYSQL_DATABASE_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
if executor.migration_plan(executor.loader.graph.leaf_nodes()):
    raise SystemExit("MIGRATION_PLAN_NOT_EMPTY")
print("MYSQL_IDENTITY_AND_EMPTY_MIGRATION_PLAN=PASS")
PY
reserve 32

mkdir "$BACKUP"
chmod 700 "$BACKUP"
printf '%s\n' "$BASE" > "$BACKUP/prior-sha.txt"
printf '%s\n' "$TARGET" > "$BACKUP/target-sha.txt"
mkdir "$BACKUP/source-before"
while IFS= read -r changed; do
  [ -n "$changed" ] || continue
  if [ -f "$ROOT/$changed" ]; then
    mkdir -p "$BACKUP/source-before/$(dirname "$changed")"
    cp -p "$ROOT/$changed" "$BACKUP/source-before/$changed"
  else
    printf '%s\n' "$changed" >> "$BACKUP/source-absent-before.txt"
  fi
done < "$DELTA"
cp -p .env "$BACKUP/.env"
chmod 600 "$BACKUP/.env"
(cd "$BACKUP/source-before" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > "$BACKUP/source-before.sha256"
(cd "$BACKUP/source-before" && sha256sum -c "$BACKUP/source-before.sha256")
(cd "$BACKUP" && sha256sum .env > env.sha256 && sha256sum -c env.sha256)
export PHASE49_PROJECT_ROOT="$ROOT" PHASE49_BACKUP_ROOT="$BACKUP"
"$PY" scripts/host/phase49_3i53_mysql_backup.py "$DB"
gzip -t "$BACKUP/database-before-3i53.sql.gz"
(cd "$BACKUP" && sha256sum database-before-3i53.sql.gz > database.sha256 && sha256sum -c database.sha256)
BACKUP_BYTES="$(du -sb "$BACKUP" | awk '{print $1}')"
[ "$BACKUP_BYTES" -lt $((28*1024*1024)) ] || fail backup_exceeds_28_mib
echo "PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS"
echo "BACKUP_ROOT=$BACKUP"
echo "BACKUP_BYTES=$BACKUP_BYTES"

cat > "$BACKUP/rollback-source.sh" <<EOF
#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
cd "$ROOT"
test "\$(git branch --show-current)" = "$HOST_BRANCH"
test "\$(git rev-parse HEAD)" = "$TARGET"
test -z "\$(git status --porcelain --untracked-files=all)"
git reset --hard "$BASE"
test "\$(git rev-parse HEAD)" = "$BASE"
touch tmp/restart.txt
echo "ROLLBACK_SOURCE_SHA=$BASE"
EOF
chmod 700 "$BACKUP/rollback-source.sh"
sha256sum "$BACKUP/rollback-source.sh" > "$BACKUP/rollback-source.sha256"
sha256sum -c "$BACKUP/rollback-source.sha256"

git merge --ff-only "$FETCHED"
test "$(git rev-parse HEAD)" = "$TARGET" || fail deployed_sha_mismatch
test -z "$(git status --porcelain --untracked-files=all)" || fail dirty_after_merge
"$PY" -m py_compile website/views.py website/test_order_journey.py
"$PY" manage.py check
"$PY" manage.py makemigrations --check --dry-run
"$PY" manage.py collectstatic --noinput
mkdir -p tmp
touch tmp/restart.txt
sleep 8
"$PY" - <<'PY'
import urllib.error, urllib.request
css_url = "https://3dprinthub.ir/static/css/phase50-a2u-customer-order-journey.css"
with urllib.request.urlopen(css_url, timeout=20) as response:
    css = response.read().decode("utf-8")
if response.status != 200 or ".order-journey__header" not in css or ".is-current" not in css:
    raise SystemExit("CUSTOMER_JOURNEY_CSS_SMOKE_FAILED")
req = urllib.request.Request("https://3dprinthub.ir/customer/orders/1/", method="GET")
class StopRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, new_url):
        return None
opener = urllib.request.build_opener(StopRedirect)
try:
    with opener.open(req, timeout=20) as response:
        code = response.status
        location = response.headers.get("Location", "")
except urllib.error.HTTPError as response:
    code = response.code
    location = response.headers.get("Location", "")
if code != 302 or "/customer/login/" not in location:
    raise SystemExit(f"CUSTOMER_ORDER_ANONYMOUS_GATE_UNEXPECTED={code}:{location}")
print("CUSTOMER_JOURNEY_PUBLIC_ASSET_AND_PRIVATE_ROUTE_SMOKE=PASS")
PY
echo "PHASE50_A2U_CUSTOMER_JOURNEY_POLISH_DEPLOY=PASS"
echo "PRODUCTION_SHA=$(git rev-parse HEAD)"
echo "BACKUP_ROOT=$BACKUP"
