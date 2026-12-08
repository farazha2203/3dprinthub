"""Offline safety contract for the no-migration customer wizard deploy runner."""

from pathlib import Path
import unittest


RUNNER = Path(__file__).with_name("phase50_a2u_customer_journey_polish_deploy.sh")


class CustomerJourneyDeployContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = RUNNER.read_text(encoding="utf-8")

    def test_exact_host_release_lineage_and_target_are_pinned(self):
        self.assertIn('BASE="6f2ec56d876889279a6a60f3abec2b2d0b4f8d15"', self.source)
        self.assertIn('HOST_BRANCH="release/phase50-a2j-hero-20260915"', self.source)
        self.assertIn('RELEASE_BRANCH="release/phase50-a2u-order-journey-base-20261207"', self.source)
        self.assertIn('git merge-base --is-ancestor "$BASE" "$FETCHED"', self.source)
        self.assertIn('git merge --ff-only "$FETCHED"', self.source)

    def test_runner_is_narrow_no_migration_and_backups_precede_promotion(self):
        for required in (
            "templates/website/customer/order_detail.html",
            "website/views.py",
            "website/test_order_journey.py",
            "static/css/phase50-a2u-customer-order-journey.css",
        ):
            self.assertIn(required, self.source)
        self.assertIn("MIGRATION_PLAN_NOT_EMPTY", self.source)
        self.assertIn("docs/PATHS.md|docs/HOST_CONSTRAINTS.md", self.source)
        self.assertNotIn("manage.py migrate ", self.source)
        self.assertIn('CPANEL_BACKUP_HEADROOM_BELOW_28MB', self.source)
        self.assertIn('reserve 48', self.source)
        self.assertIn('reserve 32', self.source)
        backup = self.source.index("PREDEPLOY_SOURCE_ENV_DATABASE_BACKUP=PASS")
        promotion = self.source.index('git merge --ff-only "$FETCHED"')
        self.assertLess(backup, promotion)
        self.assertIn('sha256sum -c "$BACKUP/source-before.sha256"', self.source)
        self.assertIn('(cd "$BACKUP" && sha256sum .env > env.sha256 && sha256sum -c env.sha256)', self.source)
        self.assertIn('(cd "$BACKUP" && sha256sum database-before-3i53.sql.gz > database.sha256 && sha256sum -c database.sha256)', self.source)
        self.assertIn('unexpected_release_file:$changed', self.source)

    def test_live_smoke_checks_asset_and_anonymous_order_privacy(self):
        self.assertIn("CUSTOMER_JOURNEY_PUBLIC_ASSET_AND_PRIVATE_ROUTE_SMOKE=PASS", self.source)
        self.assertIn("CUSTOMER_ORDER_ANONYMOUS_GATE_UNEXPECTED", self.source)
        self.assertIn("collectstatic --noinput", self.source)


if __name__ == "__main__":
    unittest.main()
