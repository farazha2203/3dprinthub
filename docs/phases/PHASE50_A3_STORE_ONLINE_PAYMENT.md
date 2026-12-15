# Phase 50.A.3 — Store ZarinPal Checkout

**Status:** `PRODUCTION_VERIFIED / PAYMENT_ENVIRONMENT_DISABLED / SANDBOX_UAT_PENDING / LIVE_DISABLED` (PR #82 merged at `73087f04adff86a07aaaaf84c79cc0c357015227`; Admin routes freshly browser-verified).

## Requested delta

Connect the existing Store checkout to the approved ZarinPal adapter, preserve bank transfer, verify the final result server-to-server, and complete the order receipt/fulfillment cycle exactly once.

## Touched surfaces

- `store/forms.py`, `store/views.py`, `store/urls.py`, `store/phase50_checkout_snapshot.py`
- `store/phase50_store_gateway.py`, `store/services.py`, `store/models.py`, `store/admin.py`
- `website/phase50a_admin_command_center.py`, `website/test_phase50a_admin_command_center.py`
- `store/migrations/0044_storepayment_callback_token.py`
- Store checkout/success templates and `store/test_phase50_store_gateway.py`

## Must not touch

- Merchant secrets or Production environment flags.
- Real charges/refunds, Production payment state, orders or customer files.
- Existing quote-payment ledger, which is a separate checkout domain.
- Unrelated dirty owner WIP on the WIP branch.

## Contract and safety

- Checkout only offers ZarinPal when both `PAYMENT_GATEWAY_ENABLED` and the existing SiteSetting switch are enabled and merchant configuration is present.
- Amount comes from the immutable Store order total. Exact currency and provider amount are captured per attempt.
- Callback token and exact Authority must match. Only a successful provider Verify with `ref_id` marks the order paid.
- Repeated callbacks do not re-consume reserved stock or create duplicate invoice/commission/production/event work.
- Provider PAN/hash values are redacted before persistence. A network-ambiguous create request is blocked from automatic retry to avoid duplicate charges.
- Existing manual receipt route remains available as a separate payment record; it cannot overwrite an unresolved Gateway attempt.
- Customer and operator reconciliation only Verify the saved Authority and amount. A timeout stays pending and is surfaced for review; a confirmed result uses the existing idempotent fulfillment boundary.
- Callback finalization rechecks payment/order state under locks. A verified late payment for a cancelled/refunded order is recorded with verify state `verified_order_terminal` and its provider reference while order/payment status remains pending and is not auto-fulfilled. Incomplete/mismatched callbacks cannot cancel a valid pending attempt.
- Manual receipts already awaiting review cannot be replaced from a stale form; paid orders no longer create a fresh transfer row when their payment page is opened.
- Customer order detail exposes a CSRF-protected, owner-scoped status-check action when a usable Authority exists. Ambiguous create requests without an Authority direct the customer to support instead of starting another potentially chargeable attempt.
- Gateway Verify states `unknown`, `not_verified`, and `amount_mismatch` are visible to operators and available through a permission-protected Admin reconciliation action.

## Regression evidence

- Fresh Host reproduction confirmed MySQL `CONVERT_TZ(..., 'Asia/Tehran')` returns `NULL` while `USE_TZ=True`; affected Admin lists failed in `date_hierarchy` conversion with Django's “Are time zone definitions for your database installed?” ValueError. MySQL migration plan is empty; this is not schema drift.
- All date-hierarchy Admins now use Django's date-range list filter instead. Fixed two additional live changelist render errors: the StoreOrder profit display had an incorrect bound-method signature, and ProductionJob profit applied numeric formatting after `format_html()` escaped the number to text.
- Host read-only in-process changelist rendering, with the candidate fixes applied only in memory, returned HTTP 200 for all 13 affected payment/order/finance/source lists. Production files, settings and database were not changed.
- Combined local Admin, ZarinPal provider, Store gateway and Store checkout regression: 47 tests passed on Django 6.0.7. The Admin regression directly renders all 13 relevant ModelAdmin changelists and checks both profit display helpers.
- The four focused suites `website.test_phase30_online_payment`, `website.test_phase30_zarinpal_provider`, `store.test_phase50_store_gateway`, and `store.tests.StoreCheckoutTests`: 40 passed on the current local candidate, including the final callback/UI hardening.
- Added regressions for order ownership, stale bank-receipt resubmission, accurate receipt-review success messaging, incomplete callbacks, cancelled-order late verification, and state change during provider verification.
- `store.test_phase50_store_gateway.StorePaymentAdminRouteTests`: passed within the suite; four Admin list URLs and the SiteSetting change form returned 200 locally.
- `makemigrations store --dry-run --check`: no model drift. Test database applied `store.0044` after `store.0043`.
- `manage.py check`: passed with existing CKEditor 4 and in-memory realtime warnings.

## Remaining acceptance

- [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) merged; Production is deployed at `73087f04adff86a07aaaaf84c79cc0c357015227`.
- Guarded deployment passed real 48/32 MiB quota probes, full verified source/.env/MySQL backup (`/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment`, 21,317,527 bytes), Store.0044 migration, empty migration plan, unchanged real order/payment states, unique callback-token backfill, 13/13 read-only changelist renders, and public Home/Store HTTP 200.
- Authenticated browser verified `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/website/sitesetting/` now render. Payment settings form is available at `/admin/website/sitesetting/2/change/#phase49-admin-panel-5`.
- Post-deploy masked configuration: SiteSetting switch is on, global `PAYMENT_GATEWAY_ENABLED=False`, Sandbox on, `ZARINPAL_MERCHANT_ID` unset. Therefore the checkout does not offer a live/online charge yet. Credentials are not entered through Django Admin; no credential value was supplied in this session.
- Remaining: owner enters merchant ID through a secure, masked server-side secret channel; then run provider Sandbox request/callback/receipt/fulfillment UAT. Keep live charges disabled pending separate live acceptance. Other alleged 500 pages without exact URLs remain to be identified and checked.
- Do not edit MySQL timezone tables or Production source directly. Any further Host change must come from GitHub through the dedicated tunnel with rollback evidence.

## 2026-12-14 — Admin 500 / merchant setup follow-up
The dedicated 22024 route is now healthy. Production MySQL `CONVERT_TZ()` failure and related Admin rendering defects were reproduced; isolated no-schema correction passes 6/6 tests and covers 13 affected changelists. Production still returns 500 until deployment. Current quota is ~49.65 MiB nominally free; inspected same-phase rollback snapshots differ, so none was removed.

Masked gateway state: SiteSetting online switch true; environment gateway disabled; `ZARINPAL_MERCHANT_ID` unset; Sandbox enabled; effective gateway readiness false. Credentials are intentionally supplied through Host `.env`, not Django Admin. `ZARINPAL_ACCESS_TOKEN` is not consumed by current provider adapter.

Exact next: establish an approved masked secret-entry channel for the owner-provided Merchant ID, without sending it in chat or storing it in Django Admin; then complete ZarinPal Sandbox checkout/callback/receipt UAT. Production Admin 500 repair and Store.0044 rollout are verified at `73087f04adff86a07aaaaf84c79cc0c357015227`.

## Refreshed status — 2026-12-14

PR #82 is merged and deployed at `73087f04adff86a07aaaaf84c79cc0c357015227`. Authenticated Production browser verification confirms StorePayment, service Payment, and PaymentLedgerEntry lists render without the reported 500. Current cPanel UAPI free capacity is 29,503,488 bytes (~28.1 MiB), below the 32/48 MiB deployment reserve; no further deployment or backup deletion is justified by current evidence.

The owner previously supplied the Merchant ID in chat, but it has not been applied to Host configuration. Keep the global gateway disabled and Sandbox UAT pending. Never write the value into repository files or logs. PR #84 is the setup/readiness UI candidate and remains Draft; its fresh isolated Admin suite passed 9/9. Isolated provider Sandbox request/callback/Verify/receipt/fulfillment and live acceptance remain outstanding.

### Full isolated regression refresh — 2026-12-15

Exact PR #84 head `ef8c7c8a05c91d4240ab6e1b25492e69fb42fc1a`: combined Admin, Phase30 service payment, ZarinPal provider, Store gateway, and Store checkout suite 49/49 PASS on Django 6.0.7 using in-memory SQLite. No real provider call or financial transaction was issued. Sandbox UAT, protected Host credential configuration, and live acceptance remain pending.
