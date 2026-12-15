#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

# Exact, fail-closed release runner for the Admin-managed ZarinPal candidate.
# This runner may only be invoked through the dedicated 3DPrintHub Host route.
root="/home/sfkilvrs/3dprinthub"
py="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
host_branch="release/phase50-a2j-hero-20260915"
release_branch="release/phase50-a2u-order-journey-base-20261207"
baseline="73087f04adff86a07aaaaf84c79cc0c357015227"
expected_user="sfkilvrs"
expected_host="nphost4.parsblog.com"
expected_db="sfkilvrs_EmiAdmin_3dprinthub"
preserved="stderr.log.20261214.gz"
preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"
target="${1:-}"
backup_base="/home/sfkilvrs/3dprinthub-deploy-backups"
stamp="$(date +%Y%m%d-%H%M%S)"
backup="$backup_base/${stamp}-phase50-zarinpal-admin"
delta="/tmp/phase50-zarinpal-admin-delta-$$.txt"
probe=""

cleanup() {
  rm -f -- "$delta" 2>/dev/null || true
  if [ -n "$probe" ]; then rm -f -- "$probe" 2>/dev/null || true; fi
}
trap cleanup EXIT
fail() {
  printf 'PHASE50_ZARINPAL_ADMIN_DEPLOY_FAIL=%s\nBACKUP_ROOT=%s\n' "$1" "$backup" >&2
  exit 1
}
check_worktree() {
  local status digest
  status="$(git status --porcelain --untracked-files=all)"
  [ "$status" = "?? $preserved" ] || fail "host_worktree_drift:$status"
  [ -f "$preserved" ] || fail preserved_evidence_missing
  digest="$(sha256sum "$preserved" | awk '{print $1}')"
  [ "$digest" = "$preserved_sha" ] || fail preserved_evidence_changed
}
free_quota_bytes() {
  "$py" - <<'PY'
import json, subprocess
p = subprocess.run(["uapi", "--output=json", "Quota", "get_local_quota_info"], capture_output=True, text=True, check=True, timeout=30)
j = json.loads(p.stdout)
if j.get("result", {}).get("status") != 1:
    raise SystemExit("CPANEL_QUOTA_QUERY_FAILED")
d = j["result"].get("data") or {}
used, limit = int(d.get("bytes_used") or 0), int(d.get("byte_limit") or 0)
if limit != 2097152000 or used <= 0 or used >= limit:
    raise SystemExit("CPANEL_QUOTA_IDENTITY_OR_USAGE_INVALID")
print(limit - used)
PY
}
reserve() {
  local mib="$1" size
  probe="$backup_base/.phase50-zarinpal-quota-probe-$stamp-$$"
  [ ! -e "$probe" ] || fail quota_probe_path_busy
  dd if=/dev/zero of="$probe" bs=1048576 count="$mib" conv=fsync status=none || fail "real_quota_reserve_failed_${mib}MiB"
  size="$(stat -c %s "$probe")"
  [ "$size" -eq "$((mib * 1048576))" ] || fail quota_reserve_size_mismatch
  rm -f -- "$probe"
  probe=""
  printf 'REAL_CPANEL_RESERVE_MIB=%s PASS\n' "$mib"
}

[[ "$target" =~ ^[0-9a-f]{40}$ ]] || fail target_sha_invalid
cd "$root"
[ -d .git ] && [ -x "$py" ] && [ -f .env ] && [ -d "$backup_base" ] || fail project_python_env_or_backup_missing
[ "$(id -un)" = "$expected_user" ] || fail wrong_host_user
[ "$(hostname -f)" = "$expected_host" ] || fail wrong_host
[ "$(git branch --show-current)" = "$host_branch" ] || fail wrong_host_branch
[ "$(git rev-parse HEAD)" = "$baseline" ] || fail wrong_host_baseline
check_worktree
case "$(git remote get-url origin)" in *farazha2203/3dprinthub.git|*farazha2203/3dprinthub) ;; *) fail wrong_repository ;; esac

free="$(free_quota_bytes)"
printf 'CPANEL_QUOTA_FREE_BYTES=%s\n' "$free"
[ "$free" -ge "$((48 * 1048576))" ] || fail free_quota_below_initial_48_mib_reserve
reserve 48
remote="$(git ls-remote origin "refs/heads/$release_branch" | awk 'NR==1{print $1}')"
[ "$remote" = "$target" ] || fail target_not_live_release_branch_head
git fetch --no-tags origin "refs/heads/$release_branch"
fetched="$(git rev-parse FETCH_HEAD)"
[ "$fetched" = "$target" ] || fail fetched_target_mismatch
git merge-base --is-ancestor "$baseline" "$fetched" || fail target_not_fast_forward_from_host
git diff --name-only "$baseline" "$fetched" > "$delta"

# Exact allowlist for the reviewed Admin-managed gateway candidate (plus this runner).
while IFS= read -r path; do
  [ -n "$path" ] || continue
  case "$path" in
    .github/workflows/phase50-zarinpal-admin-ci.yml|AGENTS.md|requirements.txt|\
    docs/CHANGELOG.md|docs/CURRENT_STATE.md|docs/ERRORS.md|docs/FINAL_DELIVERY_PLAN.md|docs/HOST_CONSTRAINTS.md|docs/NEXT_WORK_PACKAGE.md|docs/PATHS.md|docs/PHASE30_ONLINE_PAYMENT_GATEWAY_FA.md|docs/REQUESTS.md|docs/ROADMAP.md|\
    docs/integrations/zarinpal/.env.example|docs/integrations/zarinpal/ACCEPTANCE_MATRIX_FA.csv|docs/integrations/zarinpal/README_FA.md|\
    docs/library/3dprinthub/ADMIN_UI_ORDERS_REPORTS_FA.md|docs/library/3dprinthub/MASTER_WORKER_MISSION_FA.md|docs/library/3dprinthub/TOOLCHAIN_AND_REFERENCES_FA.md|docs/library/3dprinthub/ZARINPAL_INTEGRATION_FA.md|docs/library/engineering/ENGINEERING_REFERENCE_LIBRARY_FA.md|\
    docs/phases/PHASE50_A3_STORE_ONLINE_PAYMENT.md|docs/phases/PHASE50_SERVICE_ORDER_PAYMENT_DELIVERY_CATALOG_20261110.md|\
    scripts/host/phase50_zarinpal_admin_deploy.sh|scripts/host/test_phase50_zarinpal_admin_deploy.py|\
    shared/REGISTRY.md|shared/__init__.py|shared/payment_gateways/__init__.py|shared/payment_gateways/base.py|shared/payment_gateways/zarinpal.py|\
    store/forms.py|store/migrations/0045_payment_attempt_gateway_snapshot.py|store/models.py|store/phase50_store_gateway.py|store/test_phase50_store_gateway.py|\
    templates/admin/phase50_command_center.html|templates/admin/website/sitesetting/change_form.html|templates/admin/website/sitesetting/payment_setup.html|\
    website/admin.py|website/checks.py|website/forms_payment_admin.py|website/management/commands/deployment_readiness_check.py|website/management/commands/phase30_payment_audit.py|\
    website/migrations/0031_phase50_zarinpal_admin_settings.py|website/migrations/0032_payment_attempt_gateway_snapshot.py|website/models.py|\
    website/payment_gateways/__init__.py|website/payment_gateways/base.py|website/payment_gateways/registry.py|website/payment_gateways/zarinpal.py|website/payment_secret_storage.py|website/payment_services.py|\
    website/phase50a_admin_command_center.py|website/test_phase30_online_payment.py|website/test_phase30_zarinpal_provider.py|website/test_phase50a_admin_command_center.py|website/test_zarinpal_admin_settings.py|website/views.py) ;;
    *) fail "unexpected_target_delta:$path" ;;
  esac
done < "$delta"
for required in website/migrations/0031_phase50_zarinpal_admin_settings.py website/migrations/0032_payment_attempt_gateway_snapshot.py store/migrations/0045_payment_attempt_gateway_snapshot.py website/payment_secret_storage.py website/forms_payment_admin.py templates/admin/website/sitesetting/payment_setup.html scripts/host/phase50_zarinpal_admin_deploy.sh scripts/host/test_phase50_zarinpal_admin_deploy.py; do
  grep -Fxq "$required" "$delta" || fail "required_delta_missing:$required"
done
mapfile -t migrations < <(grep -E '(^|/)migrations/[0-9]{4}_[^/]+\.py$' "$delta" | sort)
expected_migrations=$'store/migrations/0045_payment_attempt_gateway_snapshot.py\nwebsite/migrations/0031_phase50_zarinpal_admin_settings.py\nwebsite/migrations/0032_payment_attempt_gateway_snapshot.py'
[ "$(printf '%s\n' "${migrations[@]}")" = "$expected_migrations" ] || fail unexpected_migration_delta
if grep -E '^config/settings\.py$|(^|/)\.env$|^requirements[^/]*\.txt$' "$delta" | grep -v '^requirements.txt$' >/dev/null; then
  fail forbidden_runtime_settings_or_env_delta
fi
reserve 32

"$py" - <<'PY' || fail required_dependency_or_live_guard_failed
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.conf import settings
from django.db import connection
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != "sfkilvrs_EmiAdmin_3dprinthub":
    raise SystemExit("MYSQL_IDENTITY_MISMATCH")
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)):
    raise SystemExit("LIVE_GATEWAY_MUST_REMAIN_DISABLED")
if not bool(getattr(settings, "ZARINPAL_SANDBOX", True)):
    raise SystemExit("SANDBOX_MUST_REMAIN_ENABLED")
print("MYSQL_IDENTITY_DEPENDENCY_AND_LIVE_GUARD=PASS")
PY
"$py" manage.py check || fail predeploy_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail predeploy_migration_drift
"$py" - <<'PY' || fail preexisting_migration_plan_not_empty
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
if MigrationExecutor(connection).migration_plan(MigrationExecutor(connection).loader.graph.leaf_nodes()):
    raise SystemExit("PREEXISTING_MIGRATION_PLAN_NOT_EMPTY")
print("PREDEPLOY_MIGRATION_PLAN_EMPTY=PASS")
PY

mkdir "$backup"
chmod 700 "$backup"
printf '%s\n' "$baseline" > "$backup/prior-sha.txt"
printf '%s\n' "$target" > "$backup/target-sha.txt"
printf '%s\n' "$host_branch" > "$backup/source-branch.txt"
printf '%s\n' "$preserved_sha" > "$backup/preserved-stderr.sha256"
git archive --format=tar "$baseline" | gzip -1 > "$backup/source-before.tar.gz"
tar -tzf "$backup/source-before.tar.gz" >/dev/null || fail source_backup_invalid
cp -p .env "$backup/.env"
chmod 600 "$backup/.env"
export PHASE49_PROJECT_ROOT="$root" PHASE49_BACKUP_ROOT="$backup"
"$py" scripts/host/phase49_3i53_mysql_backup.py "$expected_db" || fail mysql_backup_failed
gzip -t "$backup/database-before-3i53.sql.gz" || fail mysql_backup_gzip_invalid
sha256sum "$backup/source-before.tar.gz" > "$backup/source.sha256"
sha256sum "$backup/.env" > "$backup/env.sha256"
sha256sum "$backup/database-before-3i53.sql.gz" > "$backup/database.sha256"
(cd "$backup" && sha256sum -c source.sha256 env.sha256 database.sha256) || fail backup_checksum_invalid
backup_bytes="$(du -sb "$backup" | awk '{print $1}')"
[ "$backup_bytes" -lt "$((28 * 1048576))" ] || fail backup_exceeds_28_mib
free_after_backup="$(free_quota_bytes)"
[ "$free_after_backup" -ge "$((16 * 1048576))" ] || fail post_backup_quota_headroom_below_16_mib
printf 'PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS\nBACKUP_ROOT=%s\nBACKUP_BYTES=%s\nPOST_BACKUP_FREE_BYTES=%s\n' "$backup" "$backup_bytes" "$free_after_backup"

cat > "$backup/rollback-source.sh" <<'ROLLBACK'
#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
root="/home/sfkilvrs/3dprinthub"
py="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
branch="release/phase50-a2j-hero-20260915"
preserved="stderr.log.20261214.gz"
preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"
backup="$(cd -- "$(dirname -- "$0")" && pwd)"
baseline="$(cat "$backup/prior-sha.txt")"
target="$(cat "$backup/target-sha.txt")"
cd "$root"
[ "$(git branch --show-current)" = "$branch" ]
[ "$(git rev-parse HEAD)" = "$target" ]
[ "$(git status --porcelain --untracked-files=all)" = "?? $preserved" ]
[ "$(sha256sum "$preserved" | awk '{print $1}')" = "$preserved_sha" ]
(cd "$backup" && sha256sum -c source.sha256 env.sha256 database.sha256)
"$py" - <<'PY'
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.conf import settings
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)):
    raise SystemExit("ROLLBACK_REFUSED_WHILE_LIVE_GATEWAY_ENABLED")
PY
# These are additive fields. Keep the forward schema so Admin-entered encrypted
# configuration and any sandbox attempt snapshots survive a source rollback.
# The old source ignores these columns; do not reverse/drop payment data.
git reset --hard "$baseline"
[ "$(git rev-parse HEAD)" = "$baseline" ]
touch tmp/restart.txt
[ "$(git status --porcelain --untracked-files=all)" = "?? $preserved" ]
printf 'PHASE50_ZARINPAL_ADMIN_ROLLBACK=PASS\nRESTORED_SHA=%s\n' "$baseline"
ROLLBACK
chmod 700 "$backup/rollback-source.sh"
sha256sum "$backup/rollback-source.sh" > "$backup/rollback-source.sha256"
sha256sum -c "$backup/rollback-source.sha256" || fail rollback_script_checksum_invalid

backup_bytes="$(du -sb "$backup" | awk '{print $1}')"
[ "$backup_bytes" -lt "$((28 * 1048576))" ] || fail backup_exceeds_28_mib_after_rollback_script
free_after_backup="$(free_quota_bytes)"
[ "$free_after_backup" -ge "$((16 * 1048576))" ] || fail post_backup_quota_headroom_below_16_mib_after_rollback_script
printf 'ROLLBACK_SOURCE_SCRIPT=VERIFIED\n'

git merge --ff-only "$fetched" || fail fast_forward_failed
[ "$(git rev-parse HEAD)" = "$target" ] || fail promoted_sha_mismatch
check_worktree
"$py" -m compileall -q shared/payment_gateways website/payment_gateways website/payment_secret_storage.py website/forms_payment_admin.py website/payment_services.py store/phase50_store_gateway.py
"$py" -m pip check || fail host_dependency_check_failed
"$py" manage.py check || fail postpromotion_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail postpromotion_migration_drift

migration_state="$("$py" - "$expected_db" "$backup" <<'PY'
import json, os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("POSTPROMOTION_MYSQL_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
plan = sorted((m.app_label, m.name, backwards) for m, backwards in executor.migration_plan(executor.loader.graph.leaf_nodes()))
expected = sorted([
    ("website", "0031_phase50_zarinpal_admin_settings", False),
    ("website", "0032_payment_attempt_gateway_snapshot", False),
    ("store", "0045_payment_attempt_gateway_snapshot", False),
])
if plan not in (expected, []):
    raise SystemExit("UNEXPECTED_MIGRATION_PLAN:" + repr(plan))
applied = executor.recorder.applied_migrations()
required = {("website", "0031_phase50_zarinpal_admin_settings"), ("website", "0032_payment_attempt_gateway_snapshot"), ("store", "0045_payment_attempt_gateway_snapshot")}
if plan == expected and required.intersection(applied):
    raise SystemExit("REQUIRED_MIGRATIONS_ALREADY_PARTIALLY_APPLIED")
if plan == [] and not required.issubset(applied):
    raise SystemExit("REQUIRED_MIGRATION_GRAPH_NOT_FULLY_APPLIED")
from website.models import SiteSetting
before = list(SiteSetting.objects.order_by("pk").values_list("pk", "online_payment_enabled"))
with open(os.path.join(sys.argv[2], "site-payment-prestate.json"), "w", encoding="utf-8") as f:
    json.dump(before, f)
from django.conf import settings
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)) or not bool(getattr(settings, "ZARINPAL_SANDBOX", True)):
    raise SystemExit("LIVE_GATEWAY_GUARD_FAILED")
print("EXACT_MIGRATIONS_PENDING_OR_ALREADY_APPLIED_AND_GATEWAY_DISABLED=PASS")
print("ADMIN_MIGRATION_STATE=" + ("PENDING" if plan else "APPLIED"))
PY
)" || fail unexpected_postpromotion_migration_plan
printf '%s\n' "$migration_state"

case "$migration_state" in
  *ADMIN_MIGRATION_STATE=PENDING*)
    "$py" manage.py migrate website 0031_phase50_zarinpal_admin_settings --noinput || fail website_admin_settings_migration_failed_keep_backup
    "$py" manage.py migrate website 0032_payment_attempt_gateway_snapshot --noinput || fail website_attempt_snapshot_migration_failed_keep_backup
    "$py" manage.py migrate store 0045_payment_attempt_gateway_snapshot --noinput || fail store_attempt_snapshot_migration_failed_keep_backup
    ;;
  *ADMIN_MIGRATION_STATE=APPLIED*) printf 'ADMIN_PAYMENT_MIGRATIONS_ALREADY_APPLIED=PASS\n' ;;
  *) fail migration_state_marker_missing ;;
esac
"$py" manage.py check || fail postmigration_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail postmigration_migration_drift

"$py" - "$expected_db" "$backup" <<'PY' || fail postmigration_acceptance_failed
import json, os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.conf import settings
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import RequestFactory
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.urls import resolve
from website.models import SiteSetting
from website.payment_secret_storage import AESGCM
from website.forms_payment_admin import ZarinPalAdminSettingsForm
from website import admin as website_admin
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("POSTMIGRATION_MYSQL_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
if executor.migration_plan(executor.loader.graph.leaf_nodes()):
    raise SystemExit("POSTMIGRATION_PLAN_NOT_EMPTY")
after = list(SiteSetting.objects.order_by("pk").values_list("pk", "online_payment_enabled"))
with open(os.path.join(sys.argv[2], "site-payment-prestate.json"), encoding="utf-8") as f:
    before = json.load(f)
if [[int(pk), enabled] for pk, enabled in after] != [[int(pk), enabled] for pk, enabled in before]:
    raise SystemExit("SITE_PAYMENT_SETTINGS_CHANGED_BY_MIGRATION")
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)) or not bool(getattr(settings, "ZARINPAL_SANDBOX", True)):
    raise SystemExit("LIVE_GATEWAY_GUARD_FAILED")
admin_user = get_user_model().objects.filter(is_active=True, is_superuser=True).order_by("pk").first()
if admin_user is None:
    raise SystemExit("NO_ADMIN_USER_FOR_READONLY_CHANGEFORM_SMOKE")
factory = RequestFactory()
for model in (SiteSetting,):
    model_admin = admin.site._registry.get(model)
    request = factory.get("/admin/website/sitesetting/")
    request.user, request.session, request._messages = admin_user, {}, []
    response = model_admin.changelist_view(request)
    response.render()
    if response.status_code != 200:
        raise SystemExit("SITESETTING_ADMIN_LIST_NOT_200")
request = factory.get("/admin/website/sitesetting/payment-setup/")
request.user, request.session, request._messages = admin_user, {}, []
response = resolve("/admin/website/sitesetting/payment-setup/").func(request)
response.render()
if response.status_code != 200 or b"تنظیمات درگاه پرداخت زرین" not in response.content:
    raise SystemExit("ZARINPAL_ADMIN_SETUP_ROUTE_NOT_200")
if b"gateway_config_encrypted" in response.content or b"online_payment_merchant_encrypted" in response.content:
    raise SystemExit("ENCRYPTED_GATEWAY_STORAGE_LEAKED_IN_ADMIN_HTML")
print("POSTMIGRATION_SETTINGS_PRESERVED=PASS")
print("GLOBAL_GATEWAY_DISABLED_SANDBOX_ON=PASS")
print("ADMIN_SITESETTING_CHANGELIST=HTTP_200")
print("ZARINPAL_ADMIN_SETUP_ROUTE=HTTP_200_MASKED")
PY

mkdir -p tmp
touch tmp/restart.txt
sleep 8
"$py" - <<'PY'
from urllib import request
for path in ("/", "/store/"):
    with request.urlopen(request.Request("https://3dprinthub.ir" + path, headers={"Cache-Control":"no-cache"}), timeout=25) as response:
        if response.status != 200:
            raise SystemExit("PUBLIC_HTTP_FAILED:" + path)
        print("PUBLIC_HTTP=200 " + path)
PY
check_worktree
[ "$(git rev-parse HEAD)" = "$target" ] || fail final_head_mismatch
printf 'PHASE50_ZARINPAL_ADMIN_DEPLOY=PASS\nPRODUCTION_SHA=%s\nBACKUP_ROOT=%s\n' "$target" "$backup"
