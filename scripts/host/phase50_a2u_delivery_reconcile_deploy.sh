#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
ROOT="/home/sfkilvrs/3dprinthub"
PY="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
HOST_BRANCH="release/phase50-a2j-hero-20260915"
TARGET_BRANCH="release/phase50-a2u-order-journey-base-20261207"
EXPECTED_USER="sfkilvrs"
EXPECTED_HOST="nphost4.parsblog.com"
EXPECTED_DB="sfkilvrs_EmiAdmin_3dprinthub"
BASELINE="c65aef33a2903c6f555a5a00cbe8684fc9130ce5"
TARGET_SHA="${1:-}"
BACKUP_BASE="/home/sfkilvrs/3dprinthub-deploy-backups"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="$BACKUP_BASE/${STAMP}-phase50-a2u-delivery-reconcile"
TMP="/tmp/phase50-a2u-reconcile-delta-$$"
PROBE="$BACKUP_BASE/.phase50-a2u-reconcile-quota-probe-$$"
trap 'rm -f "$TMP" "$PROBE" 2>/dev/null || true' EXIT
fail(){ printf 'PHASE50_A2U_RECONCILE_FAIL=%s\nBACKUP_ROOT=%s\n' "$1" "$BACKUP" >&2; exit 1; }
[ -n "$TARGET_SHA" ] || fail target_sha_required
[ -d "$ROOT/.git" ] && [ -x "$PY" ] && [ -f "$ROOT/.env" ] || fail project_or_env_missing
cd "$ROOT"
[ "$(id -un)" = "$EXPECTED_USER" ] || fail unexpected_host_user
[ "$(hostname -f)" = "$EXPECTED_HOST" ] || fail unexpected_host
[ "$(git branch --show-current)" = "$HOST_BRANCH" ] || fail host_branch_changed
[ "$(git rev-parse HEAD)" = "$BASELINE" ] || fail host_baseline_changed
[ -z "$(git status --porcelain --untracked-files=all)" ] || fail production_worktree_dirty
ORIGIN="$(git remote get-url origin)"
case "$ORIGIN" in *farazha2203/3dprinthub.git|*farazha2203/3dprinthub) ;; *) fail wrong_repository ;; esac
REMOTE="$(git ls-remote origin "refs/heads/$TARGET_BRANCH" | awk 'NR==1{print $1}')"
[ "$REMOTE" = "$TARGET_SHA" ] || fail target_not_live_github_head
git fetch --no-tags origin "refs/heads/$TARGET_BRANCH"
FETCHED="$(git rev-parse FETCH_HEAD)"
[ "$FETCHED" = "$TARGET_SHA" ] || fail fetched_target_mismatch
git merge-base --is-ancestor "$BASELINE" "$FETCHED" || fail target_not_fast_forward
git diff --name-only "$BASELINE" "$FETCHED" > "$TMP"
while IFS= read -r p; do
 case "$p" in
 docs/00_PROJECT_MASTER_ROADMAP_FA.md|docs/CHANGELOG.md|docs/CURRENT_STATE.md|docs/ERRORS.md|docs/HOST_CONSTRAINTS.md|docs/REQUESTS.md|docs/ROADMAP.md|docs/phases/PHASE50_A2U_ORDER_JOURNEY.md|scripts/host/phase50_a2u_delivery_reconcile_deploy.sh|scripts/host/test_phase50_a2u_delivery_reconcile_deploy.py|website/migrations/0030_reconcile_delivered_order_journey.py|website/order_journey.py|website/test_order_journey.py) ;;
 *) fail "unexpected_target_delta:$p" ;;
 esac
done < "$TMP"
grep -Fxq website/migrations/0030_reconcile_delivered_order_journey.py "$TMP" || fail migration_missing
grep -Fxq website/order_journey.py "$TMP" || fail delivered_mapping_missing
"$PY" manage.py check
"$PY" manage.py makemigrations --check --dry-run
mkdir -p "$BACKUP_BASE"
# cPanel StatsBar can lag after trash cleanup; prove fresh account-backed allocation after Git fetch.
python3 - "$PROBE" <<'PY'
import os, sys
p=sys.argv[1]
fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
try:
    block=b'Q'*(1024*1024)
    for _ in range(48): os.write(fd,block)
    os.fsync(fd)
finally:
    os.close(fd)
if os.path.getsize(p)!=48*1024*1024: raise SystemExit("QUOTA_PROBE_SIZE_MISMATCH")
os.unlink(p)
print("FRESH_48_MIB_CPANEL_QUOTA_PROBE=PASS")
PY
mkdir "$BACKUP"
chmod 700 "$BACKUP"
printf '%s\n' "$BASELINE" > "$BACKUP/source-head.txt"
printf '%s\n' "$TARGET_SHA" > "$BACKUP/target-sha.txt"
git archive --format=tar "$BASELINE" | gzip -1 > "$BACKUP/source-before.tar.gz"
gzip -t "$BACKUP/source-before.tar.gz" && tar -tzf "$BACKUP/source-before.tar.gz" >/dev/null || fail source_backup_invalid
cp -p .env "$BACKUP/.env"; chmod 600 "$BACKUP/.env"
export PHASE49_PROJECT_ROOT="$ROOT" PHASE49_BACKUP_ROOT="$BACKUP"
"$PY" scripts/host/phase49_3i53_mysql_backup.py "$EXPECTED_DB"
gzip -t "$BACKUP/database-before-3i53.sql.gz" || fail database_backup_invalid
sha256sum "$BACKUP/source-before.tar.gz" > "$BACKUP/source.sha256"
sha256sum "$BACKUP/.env" > "$BACKUP/env.sha256"
sha256sum "$BACKUP/database-before-3i53.sql.gz" > "$BACKUP/database.sha256"
(cd "$BACKUP" && sha256sum -c source.sha256 && sha256sum -c env.sha256 && sha256sum -c database.sha256) || fail checksum_invalid
BACKUP_BYTES="$(du -sb "$BACKUP" | awk '{print $1}')"
[ "$BACKUP_BYTES" -lt $((28*1024*1024)) ] || fail backup_exceeds_quota_budget
printf 'PREDEPLOY_BACKUP=PASS\nBACKUP_ROOT=%s\nBACKUP_BYTES=%s\n' "$BACKUP" "$BACKUP_BYTES"
git merge --ff-only "$FETCHED" || fail fast_forward_failed
[ "$(git rev-parse HEAD)" = "$TARGET_SHA" ] || fail deployed_sha_mismatch
"$PY" - <<'PY'
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","config.settings")
import django; django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
expected="sfkilvrs_EmiAdmin_3dprinthub"
if connection.vendor!="mysql" or str(connection.settings_dict.get("NAME") or "")!=expected:
    raise SystemExit("MYSQL_IDENTITY_MISMATCH")
executor=MigrationExecutor(connection)
plan=executor.migration_plan(executor.loader.graph.leaf_nodes())
names=[(m.app_label,m.name) for m,_ in plan]
if names != [("website","0030_reconcile_delivered_order_journey")]:
    raise SystemExit("UNEXPECTED_MIGRATION_PLAN:"+repr(names))
print("MYSQL_IDENTITY_AND_EXACT_MIGRATION_PLAN=PASS")
PY
"$PY" manage.py migrate website 0030_reconcile_delivered_order_journey || fail "migration_failed_inspect_backup_and_schema_before_retry"
"$PY" manage.py check || fail post_deploy_check_failed
"$PY" manage.py makemigrations --check --dry-run || fail migration_drift
"$PY" - <<'PY'
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","config.settings")
import django; django.setup()
from django.db.models import Q
from website.models import Order, OrderJourneyStep, ServiceOrderDelivery
order=Order.objects.get(pk=1)
delivery=ServiceOrderDelivery.objects.get(order_id=1)
steps=list(OrderJourneyStep.objects.filter(order_id=1).order_by("number"))
if delivery.status!="delivered" or order.status=="cancelled": raise SystemExit("ORDER_1_DELIVERY_STATE_CHANGED")
if len(steps)!=7 or [s.number for s in steps]!=list(range(1,8)): raise SystemExit("ORDER_1_JOURNEY_STAGE_COUNT_INVALID")
if any(s.status!="completed" for s in steps): raise SystemExit("ORDER_1_JOURNEY_NOT_COMPLETE")
if steps[-1].completed_at!=delivery.delivered_at: raise SystemExit("ORDER_1_DELIVERY_TIMESTAMP_MISMATCH")
delivered=ServiceOrderDelivery.objects.filter(status="delivered").exclude(order__status="cancelled")
for item in delivered.iterator(chunk_size=500):
    if not OrderJourneyStep.objects.filter(order_id=item.order_id, number=1, status="completed").exists():
        raise SystemExit("DELIVERED_ORDER_NOT_RECONCILED:"+str(item.order_id))
print("ORDER_1_ALL_7_STAGES_COMPLETED=PASS")
print("ORDER_1_DELIVERED_AT_MATCH=PASS")
print("ALL_NONCANCELLED_DELIVERED_ORDERS_RECONCILED=PASS")
PY
mkdir -p tmp; touch tmp/restart.txt; sleep 8
printf 'DEPLOYED_HEAD=%s\nBACKUP_ROOT=%s\n' "$(git rev-parse HEAD)" "$BACKUP"
printf '%s\n' PHASE50_A2U_DELIVERY_RECONCILE_DEPLOY=PASS
