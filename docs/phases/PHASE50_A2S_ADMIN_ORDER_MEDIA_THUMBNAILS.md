# PHASE50 A2S — Admin order media thumbnails

Status: IN_PROGRESS / GITHUB PR #68 DRAFT / DEPLOYMENT_PENDING. Production was freshly reverified at `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`; no candidate source has been promoted. The current worktree is extending the PR with a dedicated guarded runner and a reverse-tunnel watchdog fd 3 fix. Update candidate SHA after commit/push.

## Requested delta
Make uploaded order images and private attachments visible to staff who can edit an order, and constrain previews in the order admin summary gallery, order image inline, reference photo inline, and private attachment inline so large uploads do not expand the admin layout.

## Scope and safety
- Touched surface: `website/admin.py` plus focused `website/test_phase50_admin_order_media_thumbnails.py`.
- The secure order-file endpoint now allows staff with either `view_order` or `change_order`, matching Django Admin's ability to open/change that order. Customer ownership checks remain unchanged.
- Secure preview/download endpoints remain protected; staff access now matches Admin view/change permissions, while customer ownership checks remain unchanged. Thumbnails reference the existing protected preview routes.
- No changes to order/payment records, DB schema, uploaded media, credentials, or Production.

## Implementation
Image previews render at 120x120 CSS pixels, `object-fit:contain`, responsive `max-width:100%`. The summary gallery uses a responsive grid, 8px gaps, and a 480px maximum height with vertical scrolling. External preview tabs include `noopener noreferrer`.

## Verification
- Focused regression tests: 4/4 PASS. The baseline first failed all four cases, confirming the missing sizing contract.
- A new role-specific regression first reproduced the file-visibility defect: staff with `change_order` but without `view_order` received HTTP 404. After aligning the private-file check with Admin permissions, image/file preview regressions and thumbnail regressions pass 9/9.
- `manage.py check`: PASS with existing Google-membership-disabled and CKEditor4 warnings.
- `git diff --check`: PASS.
- Environment: project Python venv; `DJANGO_DEBUG=1`; tests used an ephemeral in-memory SQLite database. Production DB was not accessed.

## Delivery state
Committed and pushed on `codex/phase50-a2s-order-admin-thumbnails-release` through latest source SHA `d0f83b634be4356e81abe73f5b238db7e870e3ab`; draft PR [#68](https://github.com/farazha2203/3dprinthub/pull/68) is open. Production remains unchanged.

The owner requested cleanup of old backups and the two exact obsolete directories `20260923-225920-a2z-625-prepublish` and `20260924-113619-a2z-phase1-accepted` were subsequently removed after path verification. The newer rollback `20261110-144004-store-variant-rma` remains intact. Last cPanel read after cleanup reported 1,934.36/2,000 MB used (about 65.64 MB free); recheck immediately before a full backup. Production upload counts and files were reverified read-only. Do not deploy or bypass full rollback verification.

The one-minute cron watchdog is configured but its log is stale since 2026-11-29. Code inspection identified inherited fd 3 on detached bridge and SSH launchers as a likely lock-retention cause. Local regression now passes after both launchers close fd 3; Production log freshness after deployment is a required operational acceptance check.
