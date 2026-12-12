#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

ROOT="/home/sfkilvrs/3dprinthub"
PY="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
HOST_BRANCH="release/phase50-a2j-hero-20260915"
RELEASE_BRANCH="release/phase50-a2u-order-journey-base-20261207"
BASE="82fd59d0f99ab8ec2283ea9d0f94dafae2acfe89"
TARGET="${1:-}"
BACKUPS="/home/sfkilvrs/3dprinthub-deploy-backups"
DELTA="$(mktemp)"
PROBE=""
cleanup(){ rm -f -- "$DELTA"; if [ -n "$PROBE" ]; then rm -f -- "$PROBE"; fi; }
trap cleanup EXIT
fail(){ echo "PHASE50_ENAMAD_HOME_DEPLOY_FAIL=$1" >&2; exit 1; }

[[ "$TARGET" =~ ^[0-9a-f]{40}$ ]] || fail target_sha_invalid
cd "$ROOT"
test -x "$PY" && test -f .env || fail project_python_or_env_missing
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
if free < 8:
    raise SystemExit("CPANEL_QUOTA_FREE_BELOW_8MB")
print(f"CPANEL_QUOTA_MB={used.group(1)}/2000 FREE={free}")
PY

PROBE="$BACKUPS/.enamad-home-quota-probe-$(date +%s)-$$"
test ! -e "$PROBE" || fail quota_probe_path_busy
dd if=/dev/zero of="$PROBE" bs=1048576 count=4 conv=fsync status=none || fail real_quota_reservation_failed_4MiB
test "$(stat -c %s "$PROBE")" -eq $((4 * 1048576)) || fail quota_reservation_incomplete
rm -f -- "$PROBE"
PROBE=""
echo "REAL_ACCOUNT_RESERVE_MIB=4 PASS"

LIVE="$(git ls-remote origin "refs/heads/$RELEASE_BRANCH" | awk '{print $1}')"
test "$LIVE" = "$TARGET" || fail github_sha_changed
git fetch --no-tags origin "refs/heads/$RELEASE_BRANCH"
FETCHED="$(git rev-parse FETCH_HEAD)"
test "$FETCHED" = "$TARGET" || fail fetched_sha_changed
git merge-base --is-ancestor "$BASE" "$FETCHED" || fail not_fast_forward
git diff --name-only "$BASE" "$FETCHED" > "$DELTA"
while IFS= read -r changed; do
  case "$changed" in
    templates/website/index.html|templates/website/partials/enamad_seal.html|scripts/host/phase50_enamad_home_deploy.sh|docs/CURRENT_STATE.md|docs/ROADMAP.md|docs/CHANGELOG.md|docs/ERRORS.md|docs/REQUESTS.md|docs/HOST_CONSTRAINTS.md|docs/phases/PHASE50_ENAMAD_HOME_EMBED.md) ;;
    *) fail "unexpected_release_file:$changed" ;;
  esac
done < "$DELTA"
for required in templates/website/index.html templates/website/partials/enamad_seal.html; do
  grep -Fxq "$required" "$DELTA" || fail "required_delta_missing:$required"
done
git show "$FETCHED:templates/website/index.html" | grep -Fxq '    {% include "website/partials/enamad_seal.html" %}' || fail target_home_include_missing
git show "$FETCHED:templates/website/partials/enamad_seal.html" | grep -Fxq "<a referrerpolicy='origin' target='_blank' href='https://trustseal.enamad.ir/?id=9234313&Code=bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ'><img referrerpolicy='origin' src='https://trustseal.enamad.ir/logo.aspx?id=9234313&Code=bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ' alt='' style='cursor:pointer' code='bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ'></a>" || fail target_official_markup_mismatch
! grep -Fq "enamad-seal" "$ROOT/templates/website/index.html" || fail stale_local_template

"$PY" manage.py check

BACKUP="$BACKUPS/$(date +%Y%m%d-%H%M%S)-phase50-enamad-home"
test ! -e "$BACKUP" || fail backup_path_exists
mkdir "$BACKUP"
chmod 700 "$BACKUP"
printf '%s\n' "$BASE" > "$BACKUP/prior-sha.txt"
printf '%s\n' "$TARGET" > "$BACKUP/target-sha.txt"
mkdir -p "$BACKUP/source-before/templates/website"
cp -p templates/website/index.html "$BACKUP/source-before/templates/website/index.html"
printf '%s\n' templates/website/partials/enamad_seal.html > "$BACKUP/source-absent-before.txt"
(cd "$BACKUP/source-before" && find . -type f -print0 | sort -z | xargs -0 sha256sum) > "$BACKUP/source-before.sha256"
(cd "$BACKUP/source-before" && sha256sum -c "$BACKUP/source-before.sha256")
BACKUP_BYTES="$(du -sb "$BACKUP" | awk '{print $1}')"
[ "$BACKUP_BYTES" -lt $((2*1024*1024)) ] || fail backup_exceeds_2_mib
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
echo "PREDEPLOY_TEMPLATE_BACKUP=PASS"
echo "DATABASE_MEDIA_STATIC_MUTATIONS=NONE"
echo "BACKUP_ROOT=$BACKUP"
echo "BACKUP_BYTES=$BACKUP_BYTES"

git merge --ff-only "$FETCHED"
test "$(git rev-parse HEAD)" = "$TARGET" || fail deployed_sha_mismatch
test -z "$(git status --porcelain --untracked-files=all)" || fail dirty_after_merge
touch tmp/restart.txt
sleep 8
"$PY" - <<'PY'
import urllib.request
with urllib.request.urlopen("https://3dprinthub.ir/", timeout=25) as response:
    html = response.read().decode("utf-8", "replace")
    if response.status != 200:
        raise SystemExit(f"HOME_HTTP_STATUS={response.status}")
expected = (
    'id="enamad-seal"',
    "https://trustseal.enamad.ir/?id=9234313&Code=bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ",
    "https://trustseal.enamad.ir/logo.aspx?id=9234313&Code=bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ",
    "alt='' style='cursor:pointer' code='bNlUUA7cRYPTjVauR08FkhZQ5DTL15iJ'",
)
missing = [item for item in expected if item not in html]
if missing:
    raise SystemExit(f"ENAMAD_HOME_MARKUP_MISSING={len(missing)}")
print(f"ENAMAD_HOME_HTTP=200 HTML_BYTES={len(html)} OFFICIAL_MARKUP=PASS")
PY
echo "PHASE50_ENAMAD_HOME_DEPLOY=PASS"
echo "PRODUCTION_SHA=$(git rev-parse HEAD)"
