# PHASE50 A2S — Admin order media thumbnails

Status: GITHUB_UPDATED / DEPLOYMENT_PENDING. Candidate commit `5f9e6a9a4aea03144b506a45ac9f95533dad00f4` is a direct child of the reviewed `fix/store-variant-rma-20261110` tip `4d6a344d04bf073f4a47ac2cc4bc9b6b5c6bd496`, whose runtime parent is verified Production `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`.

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

A fresh cPanel Disk Usage read on 2026-12-07 reports 1,998.25 MB used of 2,000 MB and the maximum-allotment warning; the deployment-backups directory uses 545.81 MB, `.trash` uses 72.37 MB, and MySQL is at 43.84/43.84 MB. The mandatory full rollback bundle cannot safely be created under this quota. Owner previously requested removal of old backups, but action-time confirmation is still required before permanently deleting the two identified rollback directories `20260923-225920-a2z-625-prepublish` and `20260924-113619-a2z-phase1-accepted`; neither has been deleted. Do not deploy or bypass rollback verification. Next: restore sufficient quota through an explicitly confirmed cleanup or hosting-capacity change, then recheck exact Host baseline and perform the guarded deploy.
