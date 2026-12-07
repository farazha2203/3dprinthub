#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

ROOT="/home/sfkilvrs/3dprinthub"
PY="/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python"
HOST_BRANCH="release/phase50-a2j-hero-20260915"
GITHUB_BRANCH="fix/store-variant-rma-20261110"
EXPECTED_HOST_USER="sfkilvrs"
EXPECTED_HOSTNAME="nphost4.parsblog.com"
EXPECTED_DB="sfkilvrs_EmiAdmin_3dprinthub"
EXPECTED_BASELINE="0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a"
TARGET_SHA="${1:-}"
BACKUP_BASE="/home/sfkilvrs/3dprinthub-deploy-backups"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP_ROOT="$BACKUP_BASE/${STAMP}-phase50-a2s-order-media-thumbnail"
TMP_DELTA="/tmp/3dprinthub-a2s-order-media-delta-$$.txt"
trap 'rm -f "$TMP_DELTA" 2>/dev/null || true' EXIT

fail() {
  printf 'PHASE50_ORDER_MEDIA_THUMBNAIL_DEPLOY_FAIL=%s\n' "$1" >&2
  printf 'BACKUP_ROOT=%s\n' "$BACKUP_ROOT" >&2
  exit 1
}

[ -n "$TARGET_SHA" ] || fail target_sha_required
[ -d "$ROOT/.git" ] && [ -x "$PY" ] || fail project_or_python_missing
[ -f "$ROOT/passenger_wsgi.py" ] || fail passenger_entrypoint_missing
cd "$ROOT"
[ -f .env ] || fail production_env_missing
HOST_USER="$(id -un)"
HOSTNAME="$(hostname -f)"
printf 'HOST_USER=%s\nHOSTNAME=%s\n' "$HOST_USER" "$HOSTNAME"
[ "$HOST_USER" = "$EXPECTED_HOST_USER" ] || fail unexpected_host_user
[ "$HOSTNAME" = "$EXPECTED_HOSTNAME" ] || fail unexpected_host_name
ORIGIN="$(git remote get-url origin)"
CURRENT_BRANCH="$(git branch --show-current)"
CURRENT_HEAD="$(git rev-parse HEAD)"
STATUS="$(git status --porcelain --untracked-files=all)"
printf 'HOST_ROOT=%s\nORIGIN=%s\nHOST_BRANCH=%s\nHOST_HEAD=%s\nEXPECTED_BASELINE=%s\nTARGET_SHA=%s\n' \
  "$ROOT" "$ORIGIN" "$CURRENT_BRANCH" "$CURRENT_HEAD" "$EXPECTED_BASELINE" "$TARGET_SHA"
case "$ORIGIN" in *farazha2203/3dprinthub.git|*farazha2203/3dprinthub) ;; *) fail wrong_repository ;; esac
[ "$CURRENT_BRANCH" = "$HOST_BRANCH" ] || fail host_branch_changed
[ "$CURRENT_HEAD" = "$EXPECTED_BASELINE" ] || fail host_baseline_changed
[ -z "$STATUS" ] || { printf '%s\n' "$STATUS"; fail production_worktree_dirty; }

REMOTE_LINE="$(git ls-remote origin "refs/heads/$GITHUB_BRANCH")"
[ -n "$REMOTE_LINE" ] || fail github_release_branch_missing
REMOTE_SHA="$(printf '%s\n' "$REMOTE_LINE" | awk '{print $1}')"
[ "$REMOTE_SHA" = "$TARGET_SHA" ] || fail target_not_live_github_head
git fetch --no-tags origin "refs/heads/$GITHUB_BRANCH"
FETCHED="$(git rev-parse FETCH_HEAD)"
[ "$FETCHED" = "$TARGET_SHA" ] || fail fetched_target_mismatch
git merge-base --is-ancestor "$EXPECTED_BASELINE" "$FETCHED" || fail target_not_fast_forward
git diff --name-only "$EXPECTED_BASELINE" "$FETCHED" > "$TMP_DELTA"

while IFS= read -r path; do
  [ -n "$path" ] || continue
  case "$path" in
    website/admin.py|website/support_chat.py|website/test_order_image_preview.py|website/test_phase50_admin_order_media_thumbnails.py|\
    scripts/host/phase50_order_media_thumbnail_deploy.sh|scripts/host/test_phase50_order_media_thumbnail_deploy.py|\
    scripts/host/phase50_reverse_tunnel_bootstrap.sh|scripts/host/test_phase50_reverse_tunnel_bootstrap.py|\
    docs/CHANGELOG.md|docs/CURRENT_STATE.md|docs/ERRORS.md|docs/HOST_CONSTRAINTS.md|docs/PATHS.md|docs/REQUESTS.md|docs/ROADMAP.md|\
    docs/phases/PHASE50_A2S_ADMIN_ORDER_MEDIA_THUMBNAILS.md|docs/phases/PHASE50_STORE_VARIANT_RMA_20261110.md|\
    docs/operations/REVERSE_TUNNEL_REMOTE_MANAGEMENT.md|docs/superpowers/plans/2026-12-07-phase50-a2s-order-media-release.md) ;;
    *) fail "unexpected_target_delta:$path" ;;
  esac
done < "$TMP_DELTA"

for required in \
  website/admin.py website/support_chat.py website/test_order_image_preview.py website/test_phase50_admin_order_media_thumbnails.py \
  scripts/host/phase50_order_media_thumbnail_deploy.sh scripts/host/test_phase50_order_media_thumbnail_deploy.py \
  scripts/host/phase50_reverse_tunnel_bootstrap.sh scripts/host/test_phase50_reverse_tunnel_bootstrap.py; do
  grep -Fxq "$required" "$TMP_DELTA" || fail "required_target_delta_missing:$required"
done
if grep -Eq '(^|/)migrations/[0-9]{4}_[^/]+\.py$|^requirements[^/]*\.txt$|^config/settings|(^|/)\.env$' "$TMP_DELTA"; then
  fail forbidden_schema_dependency_or_settings_delta
fi
git grep -q 'secure-order-images/' "$EXPECTED_BASELINE" -- website/urls.py || fail protected_image_route_not_in_baseline
printf '%s\n' 'GITHUB_TARGET_AND_ALLOWLIST=PASS' 'NO_SCHEMA_DEPENDENCY_OR_SETTINGS_DELTA=PASS'

"$PY" - "$EXPECTED_DB" <<'PY'
import os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from website.models import Order, OrderReferencePhoto, OrderAttachment
if connection.vendor != "mysql" or str(connection.settings_dict.get("NAME") or "") != sys.argv[1]:
    raise SystemExit("database_identity_mismatch")
executor = MigrationExecutor(connection)
plan = executor.migration_plan(executor.loader.graph.leaf_nodes())
print("DB_IDENTITY=PASS\nMIGRATION_PLAN_COUNT=" + str(len(plan)))
if plan: raise SystemExit("migration_plan_not_empty")
if not Order.objects.filter(pk=1).exists(): raise SystemExit("order_1_missing")
photos = list(OrderReferencePhoto.objects.filter(order_id=1).order_by("id"))
attachments = list(OrderAttachment.objects.filter(order_id=1).order_by("id"))
print("ORDER_1_REFERENCE_PHOTOS=" + str(len(photos)))
print("ORDER_1_ATTACHMENTS=" + str(len(attachments)))
if len(photos) != 4 or len(attachments) != 1: raise SystemExit("order_1_media_inventory_changed")
if any(not photo.image or not photo.image.storage.exists(photo.image.name) for photo in photos):
    raise SystemExit("reference_photo_file_missing")
if any(not item.file or not item.file.storage.exists(item.file.name) for item in attachments):
    raise SystemExit("order_attachment_file_missing")
print("EXISTING_UPLOAD_FILES=ALL_PRESENT")
PY
"$PY" manage.py check
"$PY" manage.py makemigrations --check --dry-run

mkdir -p "$BACKUP_BASE"
mkdir "$BACKUP_ROOT"
chmod 700 "$BACKUP_ROOT"
printf '%s\n' "$CURRENT_HEAD" > "$BACKUP_ROOT/source-head.txt"
printf '%s\n' "$TARGET_SHA" > "$BACKUP_ROOT/target-sha.txt"
git archive --format=tar "$CURRENT_HEAD" | gzip -1 > "$BACKUP_ROOT/source-before.tar.gz"
gzip -t "$BACKUP_ROOT/source-before.tar.gz"
tar -tzf "$BACKUP_ROOT/source-before.tar.gz" >/dev/null
cp -p .env "$BACKUP_ROOT/.env"
chmod 600 "$BACKUP_ROOT/.env"
export PHASE49_PROJECT_ROOT="$ROOT" PHASE49_BACKUP_ROOT="$BACKUP_ROOT"
"$PY" scripts/host/phase49_3i53_mysql_backup.py "$EXPECTED_DB"
gzip -t "$BACKUP_ROOT/database-before-3i53.sql.gz"
sha256sum "$BACKUP_ROOT/source-before.tar.gz" > "$BACKUP_ROOT/source.sha256"
sha256sum "$BACKUP_ROOT/.env" > "$BACKUP_ROOT/env.sha256"
sha256sum "$BACKUP_ROOT/database-before-3i53.sql.gz" > "$BACKUP_ROOT/database.sha256"
(cd "$BACKUP_ROOT" && sha256sum -c source.sha256 && sha256sum -c env.sha256 && sha256sum -c database.sha256)
printf 'PREDEPLOY_FULL_BACKUP=PASS\nBACKUP_ROOT=%s\nNO_DATABASE_WRITE=YES\n' "$BACKUP_ROOT"

git merge --ff-only "$FETCHED"
[ "$(git rev-parse HEAD)" = "$TARGET_SHA" ] || fail deployed_head_mismatch
[ -z "$(git status --porcelain --untracked-files=all)" ] || fail worktree_dirty_after_merge
mkdir -p tmp
touch tmp/restart.txt
sleep 8

"$PY" - <<'PY'
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from django.contrib.auth import get_user_model
from django.contrib.admin.sites import AdminSite
from django.test import RequestFactory
from django.urls import reverse
from website.admin import OrderAdmin
from website.models import Order, OrderReferencePhoto
from website.support_chat import order_image_preview
order = Order.objects.get(pk=1)
photos = list(OrderReferencePhoto.objects.filter(order_id=1).order_by("id"))
if len(photos) != 4: raise SystemExit("order_1_reference_photo_count_mismatch")
gallery = str(OrderAdmin(Order, AdminSite()).media_gallery(order))
if gallery.count("secure-order-images/reference/") != 8: raise SystemExit("protected_gallery_links_mismatch")
if "/media/orders/" in gallery: raise SystemExit("private_media_url_leaked_into_admin_gallery")
User = get_user_model()
staff = User(is_staff=True, is_superuser=False)
staff._perm_cache = {"website.change_order"}
if staff.has_perm("website.view_order") or not staff.has_perm("website.change_order"):
    raise SystemExit("change_only_staff_permission_probe_invalid")
factory = RequestFactory()
for photo in photos:
    url = reverse("website:order_image_preview", args=["reference", photo.pk])
    request = factory.get(url); request.user = staff
    response = order_image_preview(request, "reference", photo.pk)
    try:
        if response.status_code != 200 or not str(response.get("Content-Type", "")).startswith("image/"):
            raise SystemExit("change_only_staff_preview_response_invalid")
        if not next(iter(response.streaming_content), b""): raise SystemExit("protected_preview_file_empty")
    finally: response.close()
print("CHANGE_ONLY_STAFF_ORDER_IMAGE_PREVIEW=4/4")
print("ORDER_1_ADMIN_MEDIA_GALLERY=RENDERED")
PY
"$PY" manage.py check
"$PY" manage.py makemigrations --check --dry-run
[ -z "$(git status --porcelain --untracked-files=all)" ] || fail final_worktree_not_clean

printf 'DEPLOYED_HEAD=%s\n' "$(git rev-parse HEAD)"
printf 'FINAL_WORKTREE=CLEAN\nBACKUP_ROOT=%s\n' "$BACKUP_ROOT"
printf '%s\n' 'PHASE50_ORDER_MEDIA_THUMBNAIL_DEPLOY=PASS'
