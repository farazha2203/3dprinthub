# PHASE50 A2S — Admin order media thumbnails

Status: `PRODUCTION_VERIFIED / OWNER_UI_CONFIRMATION_PENDING`. Runtime SHA `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4` is deployed from merged PR #68. Host remains on `release/phase50-a2j-hero-20260915` and is clean. The owner-facing admin browser displayed the normal login form; no credentials were entered, so visual confirmation inside Order #1 is still pending.

## Requested delta
Make uploaded order images and private attachments visible to staff who can edit an order, and constrain previews in the order admin summary gallery, order image inline, reference photo inline, and private attachment inline so large uploads do not expand the admin layout.

## Scope and safety
- Touched surface: `website/admin.py` plus focused `website/test_phase50_admin_order_media_thumbnails.py`.
- The secure order-file endpoint now allows staff with either `view_order` or `change_order`, matching Django Admin's ability to open/change that order. Customer ownership checks remain unchanged.
- Secure preview/download endpoints remain protected; staff access now matches Admin view/change permissions, while customer ownership checks remain unchanged. Thumbnails reference the existing protected preview routes.
- No changes to order/payment records, DB schema, uploaded media, or credentials. Production source was changed only through the guarded GitHub-first runner.

## Implementation
Image previews render at 120x120 CSS pixels, `object-fit:contain`, responsive `max-width:100%`. The summary gallery uses a responsive grid, 8px gaps, and a 480px maximum height with vertical scrolling. External preview tabs include `noopener noreferrer`.

## Verification
- Focused regression tests: 4/4 PASS. The baseline first failed all four cases, confirming the missing sizing contract.
- A new role-specific regression first reproduced the file-visibility defect: staff with `change_order` but without `view_order` received HTTP 404. After aligning the private-file check with Admin permissions, image/file preview regressions and thumbnail regressions pass 9/9.
- `manage.py check`: PASS with existing Google-membership-disabled and CKEditor4 warnings.
- `git diff --check`: PASS.
- Environment: project Python venv; `DJANGO_DEBUG=1`; tests used an ephemeral in-memory SQLite database. Production DB was not accessed.
- Deploy-runner contract 5/5 and reverse-tunnel bootstrap contract 3/3 passed; Git Bash syntax passed. GitHub reported no CI run for the candidate SHA.
- Production runner verified MySQL identity, migration plan 0, four order-reference photos and one attachment with stored files present, `change_order` preview responses 4/4, gallery rendering, exact deployed SHA and clean Host worktree. No database or uploaded-media writes occurred.
- Production Django checks passed with the existing CKEditor 4 support warning and `store.W026` in-memory realtime-layer warning.

## Delivery state
PR [#68](https://github.com/farazha2203/3dprinthub/pull/68) was merged to `fix/store-variant-rma-20261110` and deployed at exact runtime SHA `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4`.

The owner requested cleanup of old backups and the two exact obsolete directories `20260923-225920-a2z-625-prepublish` and `20260924-113619-a2z-phase1-accepted` were subsequently removed after path verification. The newer rollback `20261110-144004-store-variant-rma` remains intact. Before deploy, cPanel reported 1,934.36/2,000 MB used (about 65.64 MB free); the 21 MB full rollback was created and fully checksum-verified at `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-094529-phase50-a2s-order-media-thumbnail`. Production upload counts and files were reverified read-only.

The watchdog lock issue is resolved and verified: bridge PID `68544` held fd 3 on the lock inode. After restarting only that bridge with the deployed bootstrap, bridge PID `2284812` became healthy, the following scheduled cron minute advanced the watchdog log to `2026-12-07 09:51:03 +0330`, and the lock was available. Reverse SSH tunnel PID `2171596` was preserved.
