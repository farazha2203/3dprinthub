"""Offline safety contract for the delivered-order reconciliation deploy runner."""
from pathlib import Path

script = Path(__file__).with_name("phase50_a2u_delivery_reconcile_deploy.sh").read_text(encoding="utf-8")
assert 'BASELINE="c65aef33a2903c6f555a5a00cbe8684fc9130ce5"' in script
assert 'TARGET_BRANCH="release/phase50-a2u-order-journey-base-20261207"' in script
assert 'HOST_BRANCH="release/phase50-a2j-hero-20260915"' in script
assert "FRESH_48_MIB_CPANEL_QUOTA_PROBE=PASS" in script
assert "website/migrations/0030_reconcile_delivered_order_journey.py" in script
assert 'git merge-base --is-ancestor "$BASELINE" "$FETCHED"' in script
assert 'git merge --ff-only "$FETCHED"' in script
assert 'git diff --name-only "$BASELINE" "$FETCHED"' in script
assert 'git archive --format=tar "$BASELINE"' in script
assert 'gzip -t "$BACKUP/database-before-3i53.sql.gz"' in script
assert "sha256sum -c source.sha256" in script
assert "sha256sum -c env.sha256" in script
assert "sha256sum -c database.sha256" in script
assert "backup_exceeds_quota_budget" in script
assert "PREDEPLOY_BACKUP=PASS" in script
assert "UNEXPECTED_MIGRATION_PLAN" in script
assert '("website","0030_reconcile_delivered_order_journey")' in script
assert "ORDER_1_ALL_7_STAGES_COMPLETED=PASS" in script
assert "ORDER_1_DELIVERED_AT_MATCH=PASS" in script
assert "ALL_NONCANCELLED_DELIVERED_ORDERS_RECONCILED=PASS" in script
assert "git reset --hard" not in script
assert "--fake" not in script and "rm -rf" not in script
assert script.index("PREDEPLOY_BACKUP=PASS") < script.index('git merge --ff-only "$FETCHED"')
assert script.index('git merge --ff-only "$FETCHED"') < script.index(
    "manage.py migrate website 0030_reconcile_delivered_order_journey"
)
assert script.count('*) fail "unexpected_target_delta:$p" ;;') == 1
print("PHASE50_A2U_DELIVERY_RECONCILE_DEPLOY_SELFTEST=PASS")
