#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
root="/home/sfkilvrs/3dprinthub"
py="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
host_branch="release/phase50-a2j-hero-20260915"
release_branch="release/phase50-a2u-order-journey-base-20261207"
baseline="ffacd85efb97a056d5065207e02b9afaf02b0c25"
expected_user="sfkilvrs"
expected_host="nphost4.parsblog.com"
expected_db="sfkilvrs_EmiAdmin_3dprinthub"
preserved="stderr.log.20261214.gz"
preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"
target="${1:-}"
backup_base="/home/sfkilvrs/3dprinthub-deploy-backups"
stamp="$(date +%Y%m%d-%H%M%S)"
backup="$backup_base/${stamp}-phase50-a3-store-online-payment"
delta="/tmp/phase50-a3-store-delta-$$.txt"
probe=""
cleanup() {
  rm -f -- "$delta" 2>/dev/null || true
  if [ -n "$probe" ]; then rm -f -- "$probe" 2>/dev/null || true; fi
}
trap cleanup EXIT
fail() {
  printf 'PHASE50_A3_STORE_DEPLOY_FAIL=%s\nBACKUP_ROOT=%s\n' "$1" "$backup" >&2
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
payload = json.loads(subprocess.run(
    ["uapi", "--output=json", "Quota", "get_local_quota_info"],
    capture_output=True, text=True, check=True, timeout=30,
).stdout)
if payload.get("result", {}).get("status") != 1:
    raise SystemExit("CPANEL_QUOTA_QUERY_FAILED")
data = payload["result"].get("data") or {}
used, limit = int(data.get("bytes_used") or 0), int(data.get("byte_limit") or 0)
if limit != 2097152000 or used <= 0 or used >= limit:
    raise SystemExit("CPANEL_QUOTA_IDENTITY_OR_USAGE_INVALID")
print(limit - used)
PY
}
reserve() {
  local mib="$1" size
  probe="$backup_base/.phase50-a3-quota-probe-$stamp-$$"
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
[ "$remote" = "$target" ] || fail target_not_live_github_branch_head
git fetch --no-tags origin "refs/heads/$release_branch"
fetched="$(git rev-parse FETCH_HEAD)"
[ "$fetched" = "$target" ] || fail fetched_target_mismatch
git merge-base --is-ancestor "$baseline" "$fetched" || fail target_not_fast_forward_from_host
git diff --name-only "$baseline" "$fetched" > "$delta"
while IFS= read -r path; do
  [ -n "$path" ] || continue
  case "$path" in
    AGENTS.md|\
    docs/CHANGELOG.md|docs/CURRENT_STATE.md|docs/ERRORS.md|docs/HOST_CONSTRAINTS.md|docs/PATHS.md|docs/PHASE30_ONLINE_PAYMENT_GATEWAY_FA.md|docs/REQUESTS.md|docs/ROADMAP.md|\
    docs/library/3dprinthub/ADMIN_UI_ORDERS_REPORTS_FA.md|docs/library/3dprinthub/MASTER_WORKER_MISSION_FA.md|docs/library/3dprinthub/TOOLCHAIN_AND_REFERENCES_FA.md|docs/library/3dprinthub/ZARINPAL_INTEGRATION_FA.md|\
    docs/library/engineering/ENGINEERING_REFERENCE_LIBRARY_FA.md|\
    docs/library/ui-ux/UI_UX_ENGINEERING_PLAYBOOK_FA.md|docs/library/ui-ux/UI_UX_LIBRARY_INDEX_FA.md|docs/library/ui-ux/UI_UX_PROJECT_ADOPTION_CHECKLIST_FA.md|docs/library/ui-ux/UI_UX_SOURCE_MANIFEST_2026-08-29_FA.md|docs/library/ui-ux/UI_UX_SOURCE_TOPIC_MAP_FA.md|\
    docs/phases/PHASE50_A3_STORE_ONLINE_PAYMENT.md|\
    shared/AI_CORE.md|shared/AUTH_SECURITY.md|shared/GUIDED_UI.md|shared/INTEGRATIONS.md|shared/README.md|shared/REGISTRY.md|shared/REUSE_CHECKLIST.md|shared/code/README.md|\
    scripts/host/phase50_a3_store_online_payment_deploy.sh|scripts/host/test_phase50_a3_store_online_payment_deploy.py|\
    store/admin.py|store/forms.py|store/migrations/0044_storepayment_callback_token.py|store/models.py|store/phase50_checkout_snapshot.py|store/phase50_store_gateway.py|store/services.py|store/test_phase50_store_gateway.py|store/urls.py|store/views.py|\
    templates/store/checkout.html|templates/store/order_detail.html|templates/store/order_success.html|\
    website/admin.py|website/phase50a_admin_command_center.py|website/test_phase50a_admin_command_center.py) ;;
    *) fail "unexpected_target_delta:$path" ;;
  esac
done < "$delta"
for required in store/migrations/0044_storepayment_callback_token.py store/phase50_store_gateway.py store/test_phase50_store_gateway.py website/phase50a_admin_command_center.py website/test_phase50a_admin_command_center.py scripts/host/phase50_a3_store_online_payment_deploy.sh scripts/host/test_phase50_a3_store_online_payment_deploy.py docs/phases/PHASE50_A3_STORE_ONLINE_PAYMENT.md; do
  grep -Fxq "$required" "$delta" || fail "required_delta_missing:$required"
done
migration_count="$(grep -Ec '(^|/)migrations/[0-9]{4}_[^/]+\.py$' "$delta" || true)"
[ "$migration_count" -eq 1 ] || fail unexpected_migration_count
grep -Fxq store/migrations/0044_storepayment_callback_token.py "$delta" || fail unexpected_migration_path
if grep -E '(^|/)migrations/[0-9]{4}_[^/]+\.py$|^requirements[^/]*\.txt$|^config/settings\.py$|(^|/)\.env$' "$delta" | grep -v '^store/migrations/0044_storepayment_callback_token.py$' >/dev/null; then
  fail forbidden_migration_dependency_settings_or_env_delta
fi
reserve 32
"$py" manage.py check || fail predeploy_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail predeploy_migration_drift
"$py" - "$expected_db" <<'PY'
import os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from collections import Counter
from django.conf import settings
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from store.models import StoreOrder, StorePayment
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("MYSQL_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
if executor.migration_plan(executor.loader.graph.leaf_nodes()):
    raise SystemExit("PREEXISTING_MIGRATION_PLAN_NOT_EMPTY")
if dict(Counter(StorePayment.objects.values_list("status", flat=True))) != {"awaiting_review": 1}:
    raise SystemExit("STORE_PAYMENT_STATE_CHANGED_SINCE_AUDIT")
if dict(Counter(StoreOrder.objects.values_list("status", flat=True))) != {"payment_review": 1}:
    raise SystemExit("STORE_ORDER_STATE_CHANGED_SINCE_AUDIT")
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)):
    raise SystemExit("ENV_GATEWAY_MUST_REMAIN_DISABLED_DURING_A3_DEPLOY")
if not bool(getattr(settings, "ZARINPAL_SANDBOX", True)):
    raise SystemExit("SANDBOX_MUST_REMAIN_ENABLED_DURING_A3_DEPLOY")
print("MYSQL_IDENTITY_AND_EMPTY_BASELINE_PLAN=PASS")
print("STORE_PAYMENT_ORDER_PRESTATE=PASS")
print("LIVE_GATEWAY_GUARD=PASS")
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
(cd "$backup" && sha256sum -c source.sha256 && sha256sum -c env.sha256 && sha256sum -c database.sha256) || fail backup_checksum_invalid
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
host_branch="release/phase50-a2j-hero-20260915"
preserved="stderr.log.20261214.gz"
preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"
backup="$(cd -- "$(dirname -- "$0")" && pwd)"
baseline="$(cat "$backup/prior-sha.txt")"
target="$(cat "$backup/target-sha.txt")"
cd "$root"
[ "$(git branch --show-current)" = "$host_branch" ]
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
    raise SystemExit("ROLLBACK_REFUSED_GATEWAY_ENABLED")
PY
"$py" manage.py migrate store 0043 --noinput
git reset --hard "$baseline"
[ "$(git rev-parse HEAD)" = "$baseline" ]
touch tmp/restart.txt
[ "$(git status --porcelain --untracked-files=all)" = "?? $preserved" ]
printf 'A3_SOURCE_AND_SCHEMA_ROLLBACK=PASS\nRESTORED_SHA=%s\n' "$baseline"
ROLLBACK
chmod 700 "$backup/rollback-source.sh"
sha256sum "$backup/rollback-source.sh" > "$backup/rollback-source.sha256"
sha256sum -c "$backup/rollback-source.sha256" || fail rollback_script_checksum_invalid
backup_bytes="$(du -sb "$backup" | awk '{print $1}')"
[ "$backup_bytes" -lt "$((28 * 1048576))" ] || fail backup_exceeds_28_mib_after_rollback_script
free_after_backup="$(free_quota_bytes)"
[ "$free_after_backup" -ge "$((16 * 1048576))" ] || fail post_backup_quota_headroom_below_16_mib_after_rollback_script
sha256sum "$backup/rollback-source.sh" > "$backup/rollback-source.sha256"
sha256sum -c "$backup/rollback-source.sha256" || fail rollback_script_checksum_invalid_after_final_quota_check
printf 'ROLLBACK_SOURCE_SCRIPT=VERIFIED\n'
git merge --ff-only "$fetched" || fail fast_forward_failed
[ "$(git rev-parse HEAD)" = "$target" ] || fail promoted_sha_mismatch
check_worktree
"$py" -m py_compile store/phase50_store_gateway.py store/views.py store/services.py store/admin.py website/phase50a_admin_command_center.py
"$py" manage.py check || fail postpromotion_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail postpromotion_migration_drift
"$py" - "$expected_db" "$backup" <<'PY'
import json, os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from collections import Counter
from django.conf import settings
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from store.models import StoreOrder, StorePayment
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("POSTPROMOTION_MYSQL_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
plan = [(m.app_label, m.name, backwards) for m, backwards in executor.migration_plan(executor.loader.graph.leaf_nodes())]
if plan != [("store", "0044_storepayment_callback_token", False)]:
    raise SystemExit("UNEXPECTED_MIGRATION_PLAN:" + repr(plan))
state = {
    "store_payments": dict(Counter(StorePayment.objects.values_list("status", flat=True))),
    "store_orders": dict(Counter(StoreOrder.objects.values_list("status", flat=True))),
}
with open(os.path.join(sys.argv[2], "commerce-pre-migration.json"), "w", encoding="utf-8") as f:
    json.dump(state, f, sort_keys=True)
if bool(getattr(settings, "PAYMENT_GATEWAY_ENABLED", False)):
    raise SystemExit("ENV_GATEWAY_MUST_REMAIN_DISABLED_DURING_A3_DEPLOY")
if not bool(getattr(settings, "ZARINPAL_SANDBOX", True)):
    raise SystemExit("SANDBOX_MUST_REMAIN_ENABLED_DURING_A3_DEPLOY")
print("MYSQL_IDENTITY_AND_EXACT_MIGRATION_PLAN=PASS")
PY
"$py" manage.py migrate store 0044_storepayment_callback_token --noinput || fail migration_failed_keep_verified_backup
"$py" manage.py check || fail postmigration_django_check_failed
"$py" manage.py makemigrations --check --dry-run || fail postmigration_migration_drift
"$py" - "$expected_db" "$backup" <<'PY'
import json, os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from collections import Counter
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import RequestFactory
from store.models import AffiliatePayout, BambuFilamentCatalogItem, BambuFilamentPriceHistory, CostEntry, ExchangeRateSnapshot, ExternalSourceFetchLog, FilamentPurchase, MaterialMarketPriceSnapshot, ProductionJob, StoreOrder, StorePayment
from website.models import Payment, PaymentLedgerEntry
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("POSTMIGRATION_MYSQL_IDENTITY_MISMATCH")
executor = MigrationExecutor(connection)
if executor.migration_plan(executor.loader.graph.leaf_nodes()):
    raise SystemExit("POSTMIGRATION_PLAN_NOT_EMPTY")
after = {
    "store_payments": dict(Counter(StorePayment.objects.values_list("status", flat=True))),
    "store_orders": dict(Counter(StoreOrder.objects.values_list("status", flat=True))),
}
with open(os.path.join(sys.argv[2], "commerce-pre-migration.json"), encoding="utf-8") as f:
    before = json.load(f)
if before != after:
    raise SystemExit("STORE_ORDER_PAYMENT_STATE_CHANGED_BY_MIGRATION")
tokens = list(StorePayment.objects.values_list("callback_token", flat=True))
if len(tokens) != len(set(tokens)) or any(token is None for token in tokens):
    raise SystemExit("CALLBACK_TOKEN_BACKFILL_OR_UNIQUENESS_FAILED")
models = (Payment, PaymentLedgerEntry, StorePayment, StoreOrder, FilamentPurchase, CostEntry, ProductionJob, AffiliatePayout, ExchangeRateSnapshot, MaterialMarketPriceSnapshot, ExternalSourceFetchLog, BambuFilamentCatalogItem, BambuFilamentPriceHistory)
operator = get_user_model().objects.filter(is_active=True, is_superuser=True).order_by("pk").first()
if operator is None:
    raise SystemExit("NO_ACTIVE_ADMIN_FOR_READONLY_CHANGE_LIST_SMOKE")
factory = RequestFactory()
for model in models:
    model_admin = admin.site._registry.get(model)
    if model_admin is None:
        raise SystemExit("ADMIN_NOT_REGISTERED:" + model.__name__)
    request = factory.get("/admin/{}/{}/".format(model._meta.app_label, model._meta.model_name))
    request.user = operator
    request.session = {}
    request._messages = []
    response = model_admin.changelist_view(request)
    response.render()
    if response.status_code != 200:
        raise SystemExit("ADMIN_CHANGELIST_NOT_200:" + model.__name__ + ":" + str(response.status_code))
print("STORE_ORDER_PAYMENT_STATE_PRESERVED=PASS")
print("CALLBACK_TOKEN_UNIQUE_BACKFILL=PASS")
print("ADMIN_CHANGELISTS_HTTP_200=13/13")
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
printf 'PHASE50_A3_STORE_ONLINE_PAYMENT_DEPLOY=PASS\nPRODUCTION_SHA=%s\nBACKUP_ROOT=%s\n' "$target" "$backup"

