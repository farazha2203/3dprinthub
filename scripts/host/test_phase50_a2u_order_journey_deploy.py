"""Offline safety contract for the Phase50.A2U journey deploy runner."""
from pathlib import Path

script = Path(__file__).with_name("phase50_a2u_order_journey_deploy.sh").read_text(encoding="utf-8")
assert "BASELINE=\"a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4\"" in script
assert 'TARGET_BRANCH="release/phase50-a2u-order-journey-base-20261207"' in script
assert 'HOST_BRANCH="release/phase50-a2j-hero-20260915"' in script
assert "need_at_least_60_MB_cpanel_headroom" in script
assert "website/migrations/0029_phase50_a2u_order_journey.py" in script
assert 'git merge-base --is-ancestor "$BASELINE" "$FETCHED"' in script
assert 'git merge --ff-only "$FETCHED"' in script
assert 'git diff --name-only "$BASELINE" "$FETCHED"' in script
assert 'git archive --format=tar "$BASELINE"' in script
assert 'gzip -t "$BACKUP/database-before-3i53.sql.gz"' in script
assert "sha256sum -c source.sha256" in script
assert "sha256sum -c env.sha256" in script
assert "sha256sum -c database.sha256" in script
assert "BACKUP_BYTES" in script and "backup_exceeds_quota_budget" in script
assert "PREDEPLOY_BACKUP=PASS" in script
assert "MigrationExecutor" in script and "0029_phase50_a2u_order_journey" in script
assert "ORDER_1_WIZARD_STAGES=7" in script
assert "git reset --hard" not in script
assert "--fake" not in script and "rm -rf" not in script
assert script.index("PREDEPLOY_BACKUP=PASS") < script.index('git merge --ff-only "$FETCHED"')
assert script.index('git merge --ff-only "$FETCHED"') < script.index("manage.py migrate website 0029_phase50_a2u_order_journey")
assert script.count('*) fail "unexpected_target_delta:$p" ;;') == 1
print("PHASE50_A2U_ORDER_JOURNEY_DEPLOY_SELFTEST=PASS")
