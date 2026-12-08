# Phase50.A.2U — ویزارد مسیر تحویل سفارش

**Status:** ADMIN_WIZARD_PRODUCTION_VERIFIED / CUSTOMER_PRESENTATION_IN_PROGRESS
**Production:** Existing admin/data journey is deployed; customer presentation follow-up is pending deployment.
**Baseline:** `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4`
**Branch:** `codex/order-customer-polish-release-20261208` (follow-up; based on current release head `3137bf95faac4f36c2900a3e59ef3b7f30fac9ea`)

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


## Follow-up — delivered-order state reconciliation (2026-12-07)
**Status:** `LOCAL_TESTED`; correction is not yet deployed.

Live Production evidence at `c65aef33a2903c6f555a5a00cbe8684fc9130ce5` showed Order #1 is paid and has an authoritative `ServiceOrderDelivery.status=delivered` timestamp, while the journey showed stages 1–2 complete, stage 3 current and stages 4–7 pending. The admin wizard was present; its persisted legacy progress was stale.

The runtime mapper now treats a delivered record as completion of all seven stages, with cancellation taking precedence. Migration `website.0030_reconcile_delivered_order_journey` reconciles delivered, non-cancelled records, appends an audit event, and copies only the real delivery timestamp to stage 7. It is idempotent; no quote/payment/order status or invented historical timestamps are written.

Local evidence: 43/43 relevant tests, deploy-runner safety contract, Python compile, Django system checks, no migration drift, Bash syntax and diff hygiene PASS. Existing warnings: empty optional Google OAuth, CKEditor4, and in-memory realtime channel layer.

The cPanel StatsBar read remains cached at 2020/2000 MB after the Owner-authorized cleanup of three old backup directories in `.trash`; the current verified rollback was preserved and a fresh 64 MiB allocated+fsynced+removed probe passed. Recheck that probe after Git fetch and before backups in the guarded runner.

Next: merge scoped code/migration/docs, deploy from exact Host baseline with checksum-verified fresh rollback, confirm migration 0030 and all seven Order #1 stages plus timestamp in the authenticated admin page. Customer-side visual verification is separate.


### Quota evidence refresh — 2026-12-07
The cPanel StatsBar has refreshed to 1948/2000 MB (~52 MB remaining); the earlier 2020 MB value was stale. The prior 64 MiB probe is not a fresh guarantee after this refresh. The SHA-pinned deploy runner now requires a fresh 48 MiB allocated+fsynced+removed probe after fetch and a checksummed rollback under 28 MiB. Production remains at `c65aef...`; deployment has not started.

## Customer presentation follow-up — 2026-12-08
- Replaces the plain customer timeline with a compact responsive stepper, progress summary, accessible progress bar, distinct state treatments and completion timestamps. Current-stage customer actions remain in the step card; customer responses still require admin review before progression.
- Adds server-computed journey counts only; no model, migration, payment, address, order status or transition changes.
- Local focused presentation tests pass 5/5; `manage.py check` and migration drift check pass with existing optional OAuth, CKEditor4 and in-memory realtime warnings.
- Production baseline re-read through the dedicated tunnel: clean Host at `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`; deployment is pending.
- Live customer session currently belongs to a different customer with no orders. Order #1 remains owner-protected; verify its detail page only after authenticating the rightful customer.
