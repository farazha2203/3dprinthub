"""Offline safety-contract checks for the A2S order-media release runner."""

from pathlib import Path
import unittest


RUNNER = Path(__file__).with_name("phase50_order_media_thumbnail_deploy.sh")


class OrderMediaThumbnailDeployContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = RUNNER.read_text(encoding="utf-8") if RUNNER.exists() else ""

    def test_runner_is_pinned_to_the_verified_host_and_github_lineage(self):
        self.assertIn('EXPECTED_BASELINE="0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a"', self.source)
        self.assertIn('HOST_BRANCH="release/phase50-a2j-hero-20260915"', self.source)
        self.assertIn('GITHUB_BRANCH="fix/store-variant-rma-20261110"', self.source)
        self.assertIn('EXPECTED_HOST_USER="sfkilvrs"', self.source)
        self.assertIn('EXPECTED_HOSTNAME="nphost4.parsblog.com"', self.source)
        self.assertIn("TARGET_SHA", self.source)
        self.assertIn("git merge-base --is-ancestor", self.source)

    def test_delta_allowlist_requires_the_preview_permission_and_thumbnail_surfaces(self):
        for path in (
            "website/admin.py",
            "website/support_chat.py",
            "website/test_order_image_preview.py",
            "website/test_phase50_admin_order_media_thumbnails.py",
            "scripts/host/phase50_order_media_thumbnail_deploy.sh",
            "scripts/host/test_phase50_order_media_thumbnail_deploy.py",
        ):
            self.assertIn(path, self.source)
        self.assertIn("unexpected_target_delta", self.source)
        self.assertIn("forbidden_schema_dependency_or_settings_delta", self.source)

    def test_full_source_env_and_database_backup_precedes_fast_forward(self):
        self.assertIn("PREDEPLOY_FULL_BACKUP=PASS", self.source)
        if "PREDEPLOY_FULL_BACKUP=PASS" not in self.source:
            return
        backup = self.source.index("PREDEPLOY_FULL_BACKUP=PASS")
        promotion = self.source.index('git merge --ff-only "$FETCHED"')
        self.assertLess(backup, promotion)
        for marker in (
            "source-before.tar.gz",
            "database-before-3i53.sql.gz",
            'cp -p .env',
            "tar -tzf",
            "gzip -t",
            "sha256sum -c",
            "phase49_3i53_mysql_backup.py",
        ):
            self.assertIn(marker, self.source)

    def test_media_and_permission_contract_is_checked_without_database_writes(self):
        for marker in (
            "OrderReferencePhoto",
            "OrderAttachment",
            "EXISTING_UPLOAD_FILES=ALL_PRESENT",
            "change_order",
            "order_image_preview",
            "manage.py check",
            "makemigrations --check --dry-run",
        ):
            self.assertIn(marker, self.source)
        self.assertNotIn("manage.py migrate ", self.source)
        self.assertNotIn("collectstatic --noinput", self.source)
        self.assertIn("NO_DATABASE_WRITE", self.source)

    def test_runner_restarts_and_reports_exact_runtime_and_rollback(self):
        for marker in (
            "passenger_wsgi.py",
            "DEPLOYED_HEAD=",
            "BACKUP_ROOT=",
            "FINAL_WORKTREE=CLEAN",
            "PHASE50_ORDER_MEDIA_THUMBNAIL_DEPLOY=PASS",
        ):
            self.assertIn(marker, self.source)


if __name__ == "__main__":
    unittest.main()
