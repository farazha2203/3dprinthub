"""Offline safety-contract test for the Phase 50.A3 Production runner."""

from pathlib import Path

script = Path(__file__).with_name("phase50_a3_store_online_payment_deploy.sh").read_text(encoding="utf-8")

for marker in (
    'baseline="ffacd85efb97a056d5065207e02b9afaf02b0c25"',
    'host_branch="release/phase50-a2j-hero-20260915"',
    'release_branch="release/phase50-a2u-order-journey-base-20261207"',
    "get_local_quota_info",
    "reserve 48",
    "reserve 32",
    'git merge-base --is-ancestor "$baseline" "$fetched"',
    'git diff --name-only "$baseline" "$fetched"',
    "store/migrations/0044_storepayment_callback_token.py",
    'git archive --format=tar "$baseline"',
    'phase49_3i53_mysql_backup.py "$expected_db"',
    "sha256sum -c source.sha256",
    "sha256sum -c env.sha256",
    "sha256sum -c database.sha256",
    "backup_exceeds_28_mib",
    "PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS",
    'git merge --ff-only "$fetched"',
    'manage.py migrate store 0044_storepayment_callback_token --noinput',
    "CALLBACK_TOKEN_UNIQUE_BACKFILL=PASS",
    "ADMIN_CHANGELISTS_HTTP_200=13/13",
    'preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"',
    "PAYMENT_GATEWAY_ENABLED",
    "ZARINPAL_SANDBOX",
    "rollback-source.sh",
):
    assert marker in script, f"missing required deploy guard: {marker}"

assert script.index("PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS") < script.index(
    'git merge --ff-only "$fetched"'
)
assert script.index('git merge --ff-only "$fetched"') < script.index(
    "manage.py migrate store 0044_storepayment_callback_token --noinput"
)
assert "--fake" not in script
assert "rm -rf" not in script
assert script.count('*) fail "unexpected_target_delta:$path" ;;') == 1

print("PHASE50_A3_STORE_ONLINE_PAYMENT_DEPLOY_SELFTEST=PASS")
