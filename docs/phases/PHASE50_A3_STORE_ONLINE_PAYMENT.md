# Phase 50.A.3 — Store ZarinPal Checkout

**Status:** `LOCAL_TESTED / GITHUB_UPDATED (DRAFT PR #82) / DEPLOYMENT_PENDING / PRODUCTION_PENDING / ACCEPTANCE_PENDING`

## Requested delta

Connect the existing Store checkout to the approved ZarinPal adapter, preserve bank transfer, verify the final result server-to-server, and complete the order receipt/fulfillment cycle exactly once.

## Touched surfaces

- `store/forms.py`, `store/views.py`, `store/urls.py`, `store/phase50_checkout_snapshot.py`
- `store/phase50_store_gateway.py`, `store/services.py`, `store/models.py`, `store/admin.py`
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
- Existing manual receipt route remains available.

## Regression evidence

- `website.test_phase30_online_payment`, `website.test_phase30_zarinpal_provider`, `store.test_phase50_store_gateway`, and `store.tests.StoreCheckoutTests`: 28 passed.
- `store.test_phase50_store_gateway.StorePaymentAdminRouteTests`: passed within the suite; four Admin list URLs and the SiteSetting change form returned 200 locally.
- `makemigrations store --dry-run --check`: no model drift. Test database applied `store.0044` after `store.0043`.
- `manage.py check`: passed with existing CKEditor 4 and in-memory realtime warnings.

## Remaining acceptance

- Review and merge [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) before any Host rollout.
- Investigate Host 500s from a fresh correlated traceback; local GET smoke test does not identify/fix the Production exception.
- Add operator reconciliation for uncertain provider requests and verification timeouts.
- Render checkout, payment review, receipt and invoice pages in an authenticated disposable browser session at desktop/mobile sizes.
- Exercise the merchant sandbox with explicit test account procedure. Keep live merchant mode off until owner-authorized live UAT.
- Push an isolated reviewed commit, deploy from GitHub using the dedicated 3DPrintHub reverse tunnel, run migration and Production smoke checks, then document exact runtime SHA.
