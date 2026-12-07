# Phase50.A.2U — ویزارد مسیر تحویل سفارش

**Status:** LOCAL_TESTED
**Production:** NOT DEPLOYED
**Baseline:** `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4`
**Branch:** `codex/order-journey-inline`

## Requested delta
در صفحهٔ فعلی سفارش ادمین و حساب مشتری، مسیر مرحله‌ای شماره‌دار برای ثبت و مشاهدهٔ مراحل تکمیل‌شده، جاری و منتظر اضافه شود. ادمین مالک پیشبرد مسیر است؛ مشتری فقط اقدام فعالِ درخواست‌شده را انجام می‌دهد.

## Touched surfaces
- `website/models.py`, migration `0029_phase50_a2u_order_journey.py`
- `website/order_journey.py`, `order_journey_admin.py`, `order_journey_signals.py`
- customer order detail, customer response form/view/URL
- existing admin order change form gets a read-only progress section and retains existing finance/order fields
- focused tests in `website/test_order_journey.py`

## Must not touch
- Production source/database/media before verified backup and rollback capacity.
- Existing quote snapshot and payment records, customer ownership, private attachments, mature OrderAdmin fields/finance panels.
- Unrelated dirty canonical checkout or another project tunnel.

## Behavior
- Seven default numbered stages; historical status mapping is conservative (accepted quote proves only quote approval, `done` closes the path, canceled orders are skipped); new orders are seeded on creation.
- Admin can edit public/internal descriptions and requested actions; progression, skip and override are recorded in append-only events.
- Customer detail renders public journey steps; customer responses are scoped to their own order and active requested step. Stored addresses are owner-filtered and snapshotted for the order.
- Extra-payment actions are blocked until a ledger-backed adjustment/allocation flow is implemented; journey steps never alter frozen quote totals or payment capacity. Existing quote and payment history remains authoritative.

## Verification
- `python -m compileall -q website`: PASS
- `manage.py check`: PASS with existing warnings for empty Google OAuth, CKEditor4 and production in-memory realtime layer.
- `makemigrations --check --dry-run`: PASS, no unexpected model drift.
- Existing website test suite: 36/36 PASS.
- Focused journey/admin/customer/payment/ownership tests: 4/4 PASS.
- `git diff --check`: PASS after whitespace cleanup.

## Database, media, secret and Production safety
Migration adds only the two journey tables and seeds stage/event rows for existing orders. There is no custom row-level reverse operation. Reversing the schema migration drops the two new tables, so a Production rollback must restore the verified MySQL backup or preserve the journey rows before reversing. No media or secrets are changed. Production database is MySQL and is currently at migration 0028; do not apply 0029 until exact GitHub revision, fresh source/environment/MySQL backup, rollback validation and quota headroom are verified.

## Delivery plan
1. Inspect scoped diff and finish local QA.
2. Commit/push only this phase on the isolated branch.
3. Recheck dedicated Host tunnel, quota, backup destination, exact Host SHA and migration plan.
4. Deploy exact GitHub commit and apply only pending 0029 through the documented Host workflow.
5. Verify admin order #1 and customer-owned order journey at the live site; then update status to DEPLOYED/PRODUCTION_VERIFIED with receipts.

**Remaining work:** GitHub delivery and gated Production deployment/verification.

## Production deployment and verification - 2026-12-07
Status: `PRODUCTION_VERIFIED` (admin wizard scope). GitHub PR #70 feature and PR #72 runner correction are merged; final Production SHA is `c65aef33a2903c6f555a5a00cbe8684fc9130ce5` on the preserved A2U release branch. The deploy fast-forwarded from `fdddc874f8654598f302746f03a8d552c27fdf9b`; the only changed file in the final correction was the runner drift-check invocation.

Migration `website.0029_phase50_a2u_order_journey` was applied during the first attempt. Its post-migration drift gate then exposed the runner bug before restart. The correction was merged through GitHub; the verified source/env/MySQL rollback package was reused and preserved. Checksums and archive integrity passed. The corrected deploy confirmed migration 0029 already applied, migration plan empty, no makemigrations drift, seven valid stages for order #1, Django checks passing with existing warnings, and Passenger restart complete.

Live admin verification: after reload, `/admin/website/order/1/change/` shows the wizard inline above order details. Visible status: stages 1-2 complete, stage 3 current, stages 4-7 pending, plus the admin edit/progress link. Customer-side wizard remains to be verified separately. Additional-payment actions remain disabled pending ledger-backed allocation.
