# PHASE50 A2S — Admin order media thumbnails

Status: LOCAL_TESTED. Candidate is based on verified Production source `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a` (`release/phase50-a2j-hero-20260915`).

## Requested delta
Constrain image previews in the order admin summary gallery, order image inline, reference photo inline, and private attachment inline so large uploads do not expand the admin layout.

## Scope and safety
- Touched surface: `website/admin.py` plus focused `website/test_phase50_admin_order_media_thumbnails.py`.
- Secure preview/download endpoints and permission checks remain unchanged; thumbnails reference the existing protected preview routes.
- No changes to order/payment records, DB schema, media files, credentials, or Production.

## Implementation
Image previews render at 120x120 CSS pixels, `object-fit:contain`, responsive `max-width:100%`. The summary gallery uses a responsive grid, 8px gaps, and a 480px maximum height with vertical scrolling. External preview tabs include `noopener noreferrer`.

## Verification
- Focused regression tests: 4/4 PASS. The baseline first failed all four cases, confirming the missing sizing contract.
- `manage.py check`: PASS with existing Google-membership-disabled and CKEditor4 warnings.
- `git diff --check`: PASS.
- Environment: local canonical Python venv; `DJANGO_DEBUG=1`; no DB setup was required by the focused `SimpleTestCase`s.

## Delivery state
Not committed or deployed yet. Host account disk quota was previously observed at its maximum 1.95 GB, blocking the mandatory full rollback backup. Recheck quota and exact Host baseline before a guarded deployment; do not bypass the backup gate. Next: review the isolated diff, update session state/roadmap, commit and push this scoped candidate, then deploy only after the Host backup gate can pass.
