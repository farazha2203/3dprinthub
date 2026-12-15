"""Offline safety-contract tests for the Admin-managed ZarinPal Host runner."""

from pathlib import Path
import subprocess


SCRIPT = Path(__file__).with_name("phase50_zarinpal_admin_deploy.sh").read_text(encoding="utf-8")

for marker in (
    'baseline="73087f04adff86a07aaaaf84c79cc0c357015227"',
    'host_branch="release/phase50-a2j-hero-20260915"',
    'release_branch="release/phase50-a2u-order-journey-base-20261207"',
    "get_local_quota_info",
    "free_quota_below_initial_48_mib_reserve",
    "reserve 48",
    "reserve 32",
    'git merge-base --is-ancestor "$baseline" "$fetched"',
    'git diff --name-only "$baseline" "$fetched"',
    "website/migrations/0031_phase50_zarinpal_admin_settings.py",
    "website/migrations/0032_payment_attempt_gateway_snapshot.py",
    "store/migrations/0045_payment_attempt_gateway_snapshot.py",
    "EXACT_MIGRATIONS_PENDING_OR_ALREADY_APPLIED_AND_GATEWAY_DISABLED=PASS",
    "ADMIN_MIGRATION_STATE=PENDING",
    "ADMIN_MIGRATION_STATE=APPLIED",
    "LIVE_GATEWAY_MUST_REMAIN_DISABLED",
    "ZARINPAL_ADMIN_SETUP_ROUTE=HTTP_200_MASKED",
    "PHASE49_BACKUP_ROOT",
    "phase49_3i53_mysql_backup.py",
    'git archive --format=tar "$baseline"',
    'cp -p .env "$backup/.env"',
    "sha256sum -c source.sha256 env.sha256 database.sha256",
    "rollback-source.sh",
    "SITE_PAYMENT_SETTINGS_CHANGED_BY_MIGRATION",
    "Keep the forward schema so Admin-entered encrypted",
    "do not reverse/drop payment data",
    'git merge --ff-only "$fetched"',
    "PUBLIC_HTTP=200",
    'preserved_sha="eb91d3514bcf1a3d385a69767105f8e00caa9d09f055bddc36176135b7a2d0a8"',
):
    assert marker in SCRIPT, f"missing required Admin-payment deploy guard: {marker}"

assert SCRIPT.index("CPANEL_QUOTA_FREE_BYTES=") < SCRIPT.index('git merge --ff-only "$fetched"')
assert SCRIPT.index("PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS") < SCRIPT.index('git merge --ff-only "$fetched"')
assert SCRIPT.index('git merge --ff-only "$fetched"') < SCRIPT.index(
    'manage.py migrate website 0031_phase50_zarinpal_admin_settings --noinput'
)
assert SCRIPT.index('manage.py migrate website 0031_phase50_zarinpal_admin_settings --noinput') < SCRIPT.index(
    'manage.py migrate store 0045_payment_attempt_gateway_snapshot --noinput'
)
assert "git reset --hard \"$baseline\"" in SCRIPT  # exact code rollback; schema/data remain additive
assert "--fake" not in SCRIPT
assert "git clean" not in SCRIPT
assert "rm -rf" not in SCRIPT
assert SCRIPT.count('*) fail "unexpected_target_delta:$path" ;;') == 1

allow_block = SCRIPT.split('case "$path" in', 1)[1].split('*) fail "unexpected_target_delta:$path" ;;', 1)[0]
allow_tokens = {
    token.strip()
    for token in allow_block.replace("\\\n", "").replace(") ;;", "").split("|")
    if token.strip() and token.strip() != ";;"
}
changed = subprocess.run(
    [
        "git", "diff", "--name-only",
        "73087f04adff86a07aaaaf84c79cc0c357015227...HEAD",
    ],
    check=True,
    capture_output=True,
    text=True,
).stdout.splitlines()
unexpected = sorted(path for path in changed if path not in allow_tokens)
assert not unexpected, f"candidate files absent from exact Host deploy allowlist: {unexpected}"
migrations = sorted(
    path for path in changed
    if "/migrations/" in path and path.endswith(".py")
)
assert migrations == [
    "store/migrations/0045_payment_attempt_gateway_snapshot.py",
    "website/migrations/0031_phase50_zarinpal_admin_settings.py",
    "website/migrations/0032_payment_attempt_gateway_snapshot.py",
], f"unexpected candidate database delta: {migrations}"

print("PHASE50_ZARINPAL_ADMIN_DEPLOY_SELFTEST=PASS")
