# Phase 50.A.3 — Store ZarinPal Checkout

**Status:** `DEPLOYED / PRODUCTION_VERIFIED (release SHA 73087f04adff86a07aaaaf84c79cc0c357015227) / STORE_SANDBOX_E2E_PASS / SERVICE_SANDBOX_E2E_PASS / PRODUCTION_GATEWAY_DISABLED`

**Credential configuration correction (2026-12-15):** the candidate Admin-managed setup in PR #84 supersedes older notes below that instructed entering Merchant ID in Host `.env`. Owner enters Merchant ID only through Admin after that UI/migrations are deployed; it is encrypted in SiteSetting and snapshots. Current Production does not serve the setup route yet. No credential has been entered. The normal Admin form keeps Live disabled; the separate Live authorization flow remains unimplemented.

**Security review follow-up (2026-12-15):** the regular settings form now rejects Sandbox-off even when gateway enablement is false. Re-entering the same Merchant ID through Admin re-encrypts SiteSetting with the current key during planned rotation. Admin regressions 11/11 and combined payment/Admin/Provider/Store tests 60/60 pass on pinned Django 6.0.7 and in-memory SQLite; Production is unchanged.

**Owner clarification (2026-12-15):** merchant/business settings must be entered from the Admin page like the supplied screenshot; never ask the owner to place them in a project or `.env` file. The same boundary is mandatory in the multi-site adoption guide. The application encryption key is infrastructure-only and stays in the secret store.

**Historical note:** the 2026-12-14 entries below describing a readiness-only page and Host `.env` credential entry are superseded by PR #84's Admin-managed credential form. Do not follow those steps; Production still lacks that form until the candidate is released.

**Final-delivery refresh (2026-12-15):** authenticated Production browser redirects `/admin/website/sitesetting/payment-setup/` to `/admin/`; Candidate PR #84 has not been deployed. The dedicated Host tunnel and identity remain healthy at `73087f04adff86a07aaaaf84c79cc0c357015227`. The current browser cPanel tab is at its login form, so no current account-quota value is verified; the earlier ~27.8 MiB free UAPI reading is historical and below reserve. Keep all backups; do not deploy until a valid fresh quota and rollback gate pass. G0-G6 current statuses and exact task sequence are in `docs/FINAL_DELIVERY_PLAN.md` and `docs/NEXT_WORK_PACKAGE.md`.

**Authenticated Admin route check (2026-12-15):** Production GET rendered `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/website/sitesetting/`; the two earlier screenshot 500s were not reproduced. The setup route above still redirects to `/admin/`. This verifies only these three list routes, not other Admin errors.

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

## Sandbox acceptance and remaining Production gates

### 2026-12-15 Sandbox acceptance — Store and service PASS; Live remains disabled

- Store product checkout passed against the official ZarinPal Sandbox with an isolated disposable SQLite database and disposable sandbox merchant UUID: provider checkout returned `Status=OK`, the callback performed real server-side Verify, payment/order/receipt and one fulfillment event completed, and duplicate callback remained idempotent.
- Service quote checkout passed on a fresh isolated SQLite database and reachable local callback at `127.0.0.1:8765`: official Sandbox returned `Status=OK`; callback Verify returned code `100` with a reference; Payment and Order became `paid`; exactly one `PaymentLedgerEntry` was created; a repeated callback returned HTTP 302 while leaving the payment paid and ledger count at one. Browser showed the payment success message. This is no-charge Sandbox acceptance only.
- The earlier service attempt was inconclusive: its `testserver` callback was browser-inaccessible and the Authority expired; the previous `failed` assertion did not contain the actual provider error. It is superseded by the fresh passing run and is not evidence of an application Verify defect.
- Test DB and scripts are isolated temporary artifacts; no Production order/payment/ledger/inventory/fulfillment, settings or customer data were touched. Only a disposable sandbox UUID was sent to ZarinPal Sandbox; the owner's supplied Merchant ID was not used or stored. Protected Windows Catalog Center paths/runtime/data were not touched.
- Current Production remains runtime SHA `73087f04adff86a07aaaaf84c79cc0c357015227`; `PAYMENT_GATEWAY_ENABLED=False`, Sandbox is on, Merchant ID unset, and audit is OK. Customer online payments remain unavailable.
- Host quota is about 28 MiB free, below required deployment/rollback reserve. No backup was deleted and no deployment/configuration write was attempted. Live payment activation remains gated on separate authorization plus fresh quota/rollback and production credential configuration.

## 2026-12-14 — Payment setup operator page (LOCAL_TESTED)
- Added an authenticated page at `/admin/website/sitesetting/payment-setup/` and a shortcut from SiteSetting Admin. It reports environment/site gates separately, Sandbox/currency, manual payment preservation, and both Store product and service-quote checkout coverage without exposing credential values.
- At this historical checkpoint the readiness page did not collect Merchant ID. This is superseded by PR #84's Admin-managed credential form; the current Production still does not serve the new route.
- Focused payment and admin regression: 42/42 passed, including auth and secret-safe page checks. `manage.py check`, compileall, and `git diff --check` passed; known Google OAuth/CKEditor and production in-memory realtime warnings remain.
- Production remains gateway-disabled and no sandbox end-to-end attempt, live charge, deploy, or credential write was made. The owner supplied a Merchant ID in chat; it was not copied into code, logs, database, or browser fields.
- Historical next-step superseded: do not enter Merchant ID into Host environment. The current next step is release the Admin form after quota/rollback gates, then enter it from that form and complete Sandbox acceptance.

- [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) merged; Production is deployed at `73087f04adff86a07aaaaf84c79cc0c357015227`.
- Guarded deployment passed real 48/32 MiB quota probes, full verified source/.env/MySQL backup (`/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment`, 21,317,527 bytes), Store.0044 migration, empty migration plan, unchanged real order/payment states, unique callback-token backfill, 13/13 read-only changelist renders, and public Home/Store HTTP 200.
- Authenticated browser verified `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/website/sitesetting/` now render. Payment settings form is available at `/admin/website/sitesetting/2/change/#phase49-admin-panel-5`.
- Post-deploy masked configuration at that historical checkpoint: SiteSetting switch was on, global `PAYMENT_GATEWAY_ENABLED=False`, Sandbox on, `ZARINPAL_MERCHANT_ID` unset. Credentials were not entered through Admin at that time. The later Admin-only form in PR #84 is not deployed; therefore checkout still offers no online payment.
- Fresh Production audit: `phase30_payment_audit` returns `PHASE30_AUDIT=OK`, `gateway_ready=0`, with no gateway payments, pending attempts, stale attempts, paid-without-reference, missing ledger, or duplicate-reference findings. Existing Django warnings are CKEditor 4 support and in-memory realtime channels.
- Authenticated live browser verified StorePayment, Website Payment, PaymentLedgerEntry, StorePaymentSettings, BusinessFinanceDashboard, StoreInvoice, CostEntry, and Command Center pages load. The online-payment readiness panel still correctly reports the gateway disabled and Merchant credential unset.
- A direct provider request to the official Sandbox endpoint returned an Authority and a `sandbox.zarinpal.com` checkout URL using a disposable UUID under temporary Django settings. This was request-connectivity smoke only: no Production setting, order, payment row, ledger, receipt, stock, or fulfillment state changed. The Authority was not used for checkout or verification.
- Historical remaining-step superseded: do not configure Merchant ID through a Host secret channel. Current next step is release the Admin form, enter Merchant ID from that page, and finish Sandbox checkout, callback verification, receipt/ledger and exactly-once fulfillment. Other reported 500s require exact URLs for targeted diagnosis.
- Do not edit MySQL timezone tables or Production source directly. Any further Host change must come from GitHub through the dedicated tunnel with rollback evidence.

## 2026-12-14 — Admin 500 / merchant setup follow-up
The dedicated 22024 route is now healthy. Production MySQL `CONVERT_TZ()` failure and related Admin rendering defects were reproduced; isolated no-schema correction passes 6/6 tests and covers 13 affected changelists. Production still returns 500 until deployment. Current quota is ~49.65 MiB nominally free; inspected same-phase rollback snapshots differ, so none was removed.

Historical state at that checkpoint (superseded by the Admin-only operator contract above): SiteSetting online switch true; environment gateway disabled; `ZARINPAL_MERCHANT_ID` unset; Sandbox enabled; effective gateway readiness false. Credential entry was then expected through Host `.env`; do not follow that retired instruction. `ZARINPAL_ACCESS_TOKEN` is not consumed by the provider adapter.

Exact next: establish an approved masked secret-entry channel for the owner-provided Merchant ID, without sending it in chat or storing it in Django Admin; then complete ZarinPal Sandbox checkout/callback/receipt UAT. Production Admin 500 repair and Store.0044 rollout are verified at `73087f04adff86a07aaaaf84c79cc0c357015227`.
Historical exact-next instruction above is retired and must not be followed: do not create an alternate secret-entry channel or keep the Merchant ID out of Admin. The controlling 2026-12-15 owner requirement is Admin-only entry after deploying PR #84.
## 2026-12-15 follow-up — Admin credential setup supersedes previous environment instructions

The operator setup contract has changed: Merchant ID and gateway fields are entered at `/admin/website/sitesetting/payment-setup/` and stored encrypted in SiteSetting. Do not direct the owner to place Merchant ID in Host `.env`. The stable application `SECRET_KEY` remains an infrastructure dependency for encryption. Implementation is local in PR #84 and not deployed; 65 focused payment/Admin/provider/Store tests pass. Deployment still waits on fresh Host quota/rollback evidence; after deployment, configure via Admin and finish Sandbox UAT before any separately authorized live activation.

### 2026-12-15 — Admin entry and per-attempt isolation follow-up
- Owner enters Merchant ID only at `/admin/website/sitesetting/payment-setup/`; the normal form cannot enable live payments.
- New Store and service attempts keep encrypted Merchant/Sandbox/currency snapshots for callback/operator Verify. Additive migrations: `store.0045` and `website.0032`.
- Focused Admin/service/store tests 50/50 PASS. Not deployed; current Host quota remains below deployment reserve. Fresh Admin-entered credential Sandbox UAT and separate live activation remain outstanding.

### 2026-12-15 — Admin runner and CI gate
- Latest docs evidence refresh: branch `codex/zarinpal-sandbox-uat-status-20261214` is at `3aed5dd1bbcdef0bc95ce0859970f805e6e5602f`; workflow run `49544975250` on that exact SHA completed successfully. Fresh read-only Host UAPI through the dedicated tunnel reports 29,138,944 bytes (27.79 MiB) free, below the runner's 48 MiB initial gate. Host remains `73087f04adff86a07aaaaf84c79cc0c357015227`; no reserve probe, backup deletion or deploy was attempted. The exact Admin-only operator requirement remains unchanged.
- Candidate PR #84 head `8e2cdb8e64b1d005583b520ec7e33954f27e3a34` has GitHub CI PASS: 78 focused tests plus compile, Django check, migration drift, pip, diff, runner allowlist/migration contract and Bash syntax. Independent scoped source review reported no findings; GitHub reviewer approval is still pending.
- Added `scripts/host/phase50_zarinpal_admin_deploy.sh`, pinned to Host SHA `73087f04adff86a07aaaaf84c79cc0c357015227`, exact release branch and allowlist, migrations `website.0031/0032` plus `store.0045`, fresh 48/32 MiB quota probes, source/.env/MySQL backup, SHA checksums, Live-off guard and actual Admin route smoke. Offline and GitHub contract/syntax checks PASS. Runner is pushed but has not been run on Host.
- Source rollback retains additive DB columns and all encrypted Admin config/payment-attempt values; it never reverses migrations or discards post-deploy data. Exact-source reset occurs only after branch/SHA/preserved-artifact checks.
- Fresh read-only UAPI at 2026-12-15 12:31 UTC reports 29,151,232 bytes (~27.8 MiB) free, below required 48 MiB. No reserve probe, backup, migration, Host Git mutation, restart, credential entry or Production payment was attempted. The runner must not execute until quota and rollback gates pass.
