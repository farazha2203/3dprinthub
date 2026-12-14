# Phase 50.A.3 — Store ZarinPal Checkout

**Status:** `LOCAL_TESTED / GITHUB_UPDATED (Draft PR #82 current head 7e857986587fc5a63a105af656564bd0af7de823) / DEPLOYMENT_PENDING / PRODUCTION_PENDING / ACCEPTANCE_PENDING`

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

- Review and merge [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) before any Host rollout. The branch now includes the scoped guarded A3 migration/deployment runner and its offline contract test.
- Production `/admin/store/storepayment/` remains HTTP 500 until release. Dedicated Host route and identity are currently healthy; cPanel UAPI reports about 49.63 MiB nominal free. The runner must pass real 48/32 MiB reserve probes, create and verify a complete source/.env/MySQL rollback package under its size/headroom caps, and pass all identity/delta/payment guards before promotion. It stops before Git promotion if those conditions fail.
- Verify exact Admin action visibility and responsive customer checkout/status-check views in an authenticated disposable browser session at desktop/mobile sizes.
- Exercise the merchant sandbox with explicit test account procedure. Keep live merchant mode off until owner-authorized live UAT.
- Do not edit MySQL timezone tables or Production source directly. Any Store.0044 schema change is applied only by the guarded runner after a fresh full backup.
- Merge/release the tested PR from GitHub, invoke the guarded runner only through the dedicated tunnel, then verify every affected route live. After that, configure Merchant ID via hidden prompt, keep Sandbox enabled and complete provider Sandbox UAT; live payments stay disabled.

## 2026-12-14 — Admin 500 / merchant setup follow-up
The dedicated 22024 route is now healthy. Production MySQL `CONVERT_TZ()` failure and related Admin rendering defects were reproduced; isolated no-schema correction passes 6/6 tests and covers 13 affected changelists. Production still returns 500 until deployment. Current quota is ~49.65 MiB nominally free; inspected same-phase rollback snapshots differ, so none was removed.

Masked gateway state: SiteSetting online switch true; environment gateway disabled; `ZARINPAL_MERCHANT_ID` unset; Sandbox enabled; effective gateway readiness false. Credentials are intentionally supplied through Host `.env`, not Django Admin. `ZARINPAL_ACCESS_TOKEN` is not consumed by current provider adapter.

Exact next: finish review and GitHub release of PR #82, then run `scripts/host/phase50_a3_store_online_payment_deploy.sh` through the dedicated project tunnel. If reserve/backup gate fails, stop and retain all rollback evidence. On success, verify live Admin routes, configure the Merchant ID using a hidden prompt, and run Sandbox checkout/callback/receipt UAT while live mode stays off.
