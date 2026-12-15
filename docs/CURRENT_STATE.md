## 2026-12-15 — Admin-managed ZarinPal configuration (CI_PASSED / NOT_DEPLOYED)
- Fresh verification: latest Candidate/docs SHA is `a3709044e53f837e5f0d09d021c08d10c8588e78`; its payment-admin CI passed. PR #84 remains OPEN, CLEAN, and without a GitHub review approval. Authenticated Production admin redirected `/admin/website/sitesetting/payment-setup/` to `/admin/`; the form is not live. The cPanel tab currently shows its login form, so there is no newly verified quota number. The last exact UAPI reading in the Host log is historical (~27.8 MiB free), not a current reading. No Host mutation, Merchant ID entry, or real transaction occurred.
- Additional live route check: `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/website/sitesetting/` each rendered their Admin changelist under the authenticated session; the two payment pages did not reproduce the earlier screenshot 500s. SiteSetting still has no deployed dedicated payment-setup form. Exact Host identity was rechecked read-only at `73087f04adff86a07aaaaf84c79cc0c357015227`, preserving `stderr.log.20261214.gz`.
- Implemented the dedicated Admin route `/admin/website/sitesetting/payment-setup/` so the owner can enter Merchant ID and gateway options in the web UI, as requested; no Merchant ID is written into source or `.env`.
- Merchant ID uses AES-GCM ciphertext in SiteSetting, is masked in UI/status, blank-on-edit preserves the stored value, and explicit clear is supported. Requires stable Django `SECRET_KEY`; legacy environment config remains fallback only.
- Admin form now covers display name/description, min/max Toman, IRT/IRR, fee display, enable/default, and Sandbox. Sandbox remains default. Fee percent is explicitly informational and does not change customer totals. Max amount is enforced server-side for Store and service quote paths.
- Added migrations `website.0031/0032` and `store.0045`, encrypted Admin setup, per-attempt snapshots and fail-closed runner `scripts/host/phase50_zarinpal_admin_deploy.sh`. Latest exact GitHub candidate `8e2cdb8e64b1d005583b520ec7e33954f27e3a34` passes 78 payment/Admin tests, compile, Django, migration, dependency/diff checks, exact deploy allowlist/migration contract and Bash syntax.
- PR #84 at `8e2cdb8e` is ready for review, CI green; independent scoped source review found no findings, while Sourcery skipped because the diff exceeded its review limit. No GitHub approval recorded. Canonical checkout and protected Windows Catalog Center remain untouched.
- Production unchanged: dedicated route identity `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`, SHA `73087f04adff86a07aaaaf84c79cc0c357015227`; preserve `stderr.log.20261214.gz`. The last exact quota reading (~27.8 MiB free) is historical and below the 48 MiB reserve; a fresh reading awaits authenticated cPanel access. Host's installed cryptography is 49.0.0, matching candidate requirement. No Merchant ID was entered, no real payment or Host mutation occurred.
- Exact next: finish independent GitHub review of PR #84; keep the exact-delta Runner in CI contract tests; do not run it until quota and rollback gates pass. After deploy, verify the live Admin route so the owner can enter Merchant ID there, then execute Admin-credential Sandbox UAT and continue G0-G6.

## 2026-12-15 — Service quote Sandbox acceptance correction
A fresh no-charge run through an isolated SQLite database and a local callback reachable from the checkout browser passed: provider `Status=OK`; server Verify code `100` and reference present; service Payment and Order `paid`; one ledger entry; duplicate callback preserved paid state and ledger count `1`. The earlier `testserver`/expired-Authority result was inconclusive and is superseded, not a confirmed application failure. Production gateway remains disabled; Host quota is still below deploy/rollback reserve. No Production/customer data or the protected Windows Catalog Center was accessed.
## 2026-12-15 — Phase50.A3 real Sandbox UAT continuation (STORE PASS / SERVICE PASS / LIVE DISABLED)
- On the isolated PR #84 worktree, a disposable UUID and in-memory SQLite were used for two official no-charge Sandbox checkout attempts. The Store product payment completed provider checkout, returned `Status=OK`, ran the callback and real server-side Verify, produced a paid receipt/order, emitted exactly one fulfillment event, and a repeated callback was idempotent (`SANDBOX_E2E=PASS`). No Production state or customer data was used.
- The first service attempt was inconclusive: callback used unreachable `testserver` and the Authority expired. A fresh reachable local callback run now passes Verify code 100, paid state, one ledger entry and duplicate-callback idempotency; see the newest correction at the top.
- Store DB was in-memory; the service test used a dedicated SQLite file and temporary scripts under `D:\projects\expert-runtime\temp\3dprinthub-service-sandbox-uat-20261215`. The test server is stopped. A filesystem safety review rejected cleanup outside the repository, so these disposable artifacts remain for now. No project source or protected Windows Catalog Center path/runtime/data was changed. Owner-supplied Merchant ID was not used; only a disposable sandbox UUID was sent. No Production configuration or real-money transaction occurred.
- Fresh dedicated-route Host check: `nphost4.parsblog.com`, branch `release/phase50-a2j-hero-20260915`, runtime `73087f04adff86a07aaaaf84c79cc0c357015227`; tracked worktree clean with one preserved untracked artifact. cPanel quota is about 1.92 GB / 2,000 MB used (~28 MiB free), below deploy/rollback reserve; no backup was removed and no deployment attempted.
- Production `phase30_payment_audit=OK`; gateway readiness is false, global gateway disabled, Sandbox enabled, and no gateway payment/pending/ledger-integrity findings were reported. Merchant ID remains unset; customer online payment remains unavailable.
- Exact next: continue G0-G6 acceptance and reconcile release work; Sandbox Store and service payment paths pass. Keep live charges disabled until Production secret/configuration and quota/rollback gates are met.
- Current Local documentation branch: `codex/zarinpal-sandbox-uat-status-20261214`, based on merged release/doc checkpoint `78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e`. Canonical `D:\projects\3DPrintHub` remains dirty owner WIP and untouched.
- Fresh dedicated-route Host check: `nphost4.parsblog.com`, branch `release/phase50-a2j-hero-20260915`, runtime `73087f04adff86a07aaaaf84c79cc0c357015227`; one preserved untracked Host artifact remains. `phase30_payment_audit` is `OK`; gateway readiness is false, global gateway is disabled, Sandbox is on, and no gateway payment/pending/ledger-integrity findings were reported.
- Authenticated Production browser loaded `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, `/admin/store/storepaymentsettings/`, `/admin/store/businessfinancedashboard/`, `/admin/store/storeinvoice/`, `/admin/store/costentry/`, and `/admin/command-center/`. This verifies these routes only; other alleged 500 URLs were not supplied.
- Store and service Sandbox checkout, browser success return, server-side Verify, paid receipt/payment/order and duplicate-callback idempotency passed in isolated SQLite. Store produced exactly one fulfillment event; service created exactly one ledger entry. The earlier testserver/expired-Authority attempt was inconclusive and is superseded.
- Merchant ID remains unset in Production `.env`; checkout remains unavailable to customers. Store and service Sandbox checkout/callback/Verify UAT passed; Store exactly-once fulfillment and service exactly-one ledger entry passed. No live charge was initiated. A transient attempt to `source .env` in Bash failed on shell syntax; the file was not read to output, changed, or used as a shell environment. Django loads it with `python-dotenv`.
- Exact next task: continue G0-G6 release reconciliation; do not activate real payments until the authorized Production secret/configuration, separate live activation boundary, and sufficient quota/rollback gates are met. Diagnose other 500s only from exact supplied routes.

## 2026-12-12 — Enamad trust seal on homepage (LOCAL_TESTED / GITHUB_PENDING / PRODUCTION_PENDING)
- Production identity was read through the dedicated 3DPrintHub tunnel: clean Host branch release/phase50-a2j-hero-20260915, SHA 82fd59d0f99ab8ec2283ea9d0f94dafae2acfe89; corresponding GitHub release base verified.
- Canonical D:\\projects\\3DPrintHub contains unrelated WIP and is preserved. Isolated Windows worktree is based on the verified Production release.
- Change scope: render the exact owner-provided Enamad anchor/image markup below the Home footer only. No database, migrations, media, static collection, credentials, or Instagram actions.
- cPanel quota check: 2,075,529,216 / 2,097,152,000 bytes used (~20.6 MiB free). Standard deploy reserve is incompatible; a dedicated template-only runner uses an 8 MiB floor, a real 4 MiB probe, checksummed template rollback, and no DB backup because no database state changes.
- Local Bash syntax and fail-closed invalid-SHA gate pass; exact owner snippet source/render equality and Home-template compilation pass; Django system check passes with the existing Google-membership and CKEditor warnings. The cPanel logo endpoint returned HTTP 403 to a direct Windows fetch; the official snippet remains unchanged, and final display must be confirmed from the live page/browser.
- Exact next task: push and merge the scoped candidate, deploy from GitHub through the dedicated tunnel, verify live Home HTTP/markup and logo rendering, then close this phase.
## 2026-12-08 — Phase50.A2U customer journey visual completion (IN_PROGRESS)
- Starting release base: GitHub `release/phase50-a2u-order-journey-base-20261207` at `3137bf95faac4f36c2900a3e59ef3b7f30fac9ea`; isolated worktree `C:\Users\Emad-PC\.codex\worktrees\order-customer-polish\3DPrintHub`, branch `codex/order-customer-polish-release-20261208`. Canonical `D:\projects\3DPrintHub` has unrelated dirty WIP and remains untouched.
- Production read-only identity: dedicated project route healthy; Host branch `release/phase50-a2j-hero-20260915`, runtime `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`, clean worktree, correct account/host.
- Existing seven-stage admin/customer journey and delivered-order reconciliation are already deployed. This slice improves the customer-owned detail page with responsive timeline cards, explicit progress/current-step summary, accessible progress bar, state-specific badges, action panel, completion timestamps and mobile styles. Journey/payment/order schemas and transitions remain unchanged; no migration.
- Local checks so far: five `OrderJourneyPresentationTests` PASS; `manage.py check` PASS with known optional Google OAuth, CKEditor4 and production in-memory realtime warnings; `makemigrations --check --dry-run` reports no changes.
- Production verification remains pending. Browser session is a different customer with no own service orders; order #1 is not owned by that session. Never bypass order ownership. Continue with related website regressions, local layout QA, CI/GitHub, then a fresh rollback/deploy from GitHub and public runtime verification. Customer-owned Order #1 browser UAT requires the rightful customer session.
- Exact next task: run full website + A2U regression; then review responsive UI and finalize the deploy runner pinned to the live Host baseline without schema work.

## 2026-10-13 — Owner footer A restoration / PRODUCTION_VERIFIED
Runtime SHA: 76f12e22c3ba62913ad0701abac986c9a7bbfb50; GitHub release branch release/phase50-a2w-service-seo-20261010; Local branch codex/site-footer-release-allowlist. The invented dark B is removed. Original contact/map area A is the single shared footer on Home/Store/customer/auth page shells; reviews precede it. Map is top-aligned; address and branded WhatsApp/Instagram SVG links are beneath it. Headers remain free of social shortcuts. Home regression 10/10, runner contract 7/7, guarded deploy and eight-service-route public smoke passed. Real browser confirms map rendered, icons 28px, one shared footer; mobile map fits its panel and precedes contact details; Store includes the same map/footer. Versioned main.css resolves stale browser styling. No DB/media data changes. Verified rollback: /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo. Later documentation-only SHA may be ahead without changing runtime. Next task: owner-selected next scoped change; this footer correction is complete.

## 2026-10-13 — A2Z existing footer + customer feedback correction / PRODUCTION_VERIFIED
Status: `PRODUCTION_VERIFIED` at runtime SHA `dd1d679a9033146849283a7851dceaa6396fa695` on GitHub release branch `release/phase50-a2w-service-seo-20261010`.

Owner clarified that the existing shared footer is the only footer; do not create another. The white/unstyled appearance came from global light-theme CSS overriding `.bg-slate-950` and slate text colors. The Home page also rendered explicit empty-state testimonial/review sections. Scoped CSS now restores contrast only inside `.site-footer`; both review sections render only when approved/available records exist, and actual reviews remain before the shared footer. Added regressions for empty and populated feedback and one-footer ordering. No screenshot/media capture or other workflows changed.

Local checks: HomePageTests 10/10; deploy-runner contract 7/7; Django check PASS with known warnings; migration drift none; compile, Bash syntax, and diff checks PASS. Production deploy passed exact-SHA, cPanel quota/reserves, verified full source/.env/MySQL rollback, zero migration, ff-only promotion and restart. Live `SOCIAL_CONTACT_SMOKE=PASS` verified Home/Store single footer, footer CSS, empty feedback hidden, and all eight service pages. Host is clean at the exact runtime SHA. Backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-180246-phase50-a2w-service-seo`. No duplicate footer or customer data changes. The first deploy attempt failed closed on the runner allowlist before Host source promotion; the allowlist was corrected and contract tests passed before the successful run.

## 2026-10-13 — PHASE50.A2Z PUBLIC SOCIAL CONTACT / PRODUCTION_VERIFIED
Status: `PRODUCTION_VERIFIED`.

The isolated Release worktree is `D:\projects\3DPrintHub-contact-current`, branch `codex/site-contact-social-current`, based on live GitHub release SHA `9a546de40fa3bce0d13dc50b06fc21f2b551741f`. The canonical `D:\projects\3DPrintHub` checkout contains broad dirty WIP and was not staged or modified by this slice. Current verified Host is clean at `f9d7968d0e157326bff3c060cfa67230432b91ac` on `release/phase50-a2j-hero-20260915`; this Host SHA is an ancestor of the live GitHub A2W release branch.

A2Z reads existing SiteSetting values for clickable WhatsApp links and the configured/verified Instagram profile in the desktop/mobile header, Home contact section, and shared footer; the footer is included in Home, Store and customer account/auth/order/password pages. The Production-only read confirmed WhatsApp exists, while both Instagram settings fields are blank; the UI safely falls back to the same owner-verified `@3dprinthub_ir` already emitted by the Organization schema, without DB writes. Final Local verification: Home/contact/customer pages 8/8 PASS; A2W deploy-runner contract 7/7 PASS; Django check PASS with known CKEditor/in-memory-channel warnings; `makemigrations --check --dry-run` reports no changes; Python compile, Bash syntax and `git diff --check` PASS. Production release SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895` passed the guarded A2W runner via the dedicated tunnel: full source/.env/MySQL rollback and checksum/gzip verification, zero migration, fast-forward, restart, Home+Store social smoke, and all eight service routes PASS. Backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261013-162447-phase50-a2w-service-seo`. No Product/order/media/Instagram-post/Google/Search Console/Production DB data change occurred.

Exact next operation: read-only verify the clean Host runtime remains at deployed code SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895` and the GitHub release branch contains that commit; then ask owner to visually confirm the public contact links on desktop/mobile. Any later documentation-only commit does not change the deployed application SHA and does not require a runtime deploy.

## 2026-10-10 — CURRENT Phase50.A2Y service vertical SEO
Status: PRODUCTION_VERIFIED at runtime SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`, GitHub branch `release/phase50-a2w-service-seo-20261010`. Production Host branch `release/phase50-a2j-hero-20260915`, clean HEAD exactly matches; canonical Local `D:\projects\3DPrintHub` dirty WIP untouched. Six Persian service pages are linked from Home/Isfahan and included in sitemap. A read-only inventory audit found 47 active/indexable products, all in `general`; the figure page matches `creative` + `general` so genuine figure products can appear. Studio props has 6 matching items; car, motorcycle, appliance and maquette pages do not yet have verified matching public inventory and honestly show no examples rather than unrelated products. Search includes persisted hashtags/technical notes and studio synonyms. Per owner confidentiality request, equipment/model disclosure has been removed from the shared service-page template; tests and post-deploy public smoke explicitly reject machine names and build dimensions across all eight service routes. Local service regression 22/22 and A2W runner contract 6/6 PASS; Python compile, Django check (known CKEditor/in-memory realtime warnings), migration drift, Bash syntax and diff checks PASS. Production follow-up passed cPanel quota/reserves, verified source/env/full-MySQL rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-151538-phase50-a2w-service-seo`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, migration plan 0, ff-only and restart. Final public smoke PASS for all 8 URLs; dedicated-router read-only verification confirmed clean Host SHA exactly matches. No DB/product/order changes, migrations, Instagram posts/credential changes or Search Console mutation. Owner must inspect/request indexing for the new URLs; indexing/rank is not guaranteed. No Iran Post API/tariff integration in scope.

## 2026-09-21 - Phase50.A.2X PRODUCTION_VERIFIED / CLOSED

A2X runtime is Production-verified on branch `release/phase50-a2j-hero-20260915`; the accepted runtime-bearing commit is `94e53831be67368ec199c1ea5b3ab728cbfff445`. Host worktree is clean, MySQL remains `sfkilvrs_EmiAdmin_3dprinthub`, and migration plan is empty. The dedicated reverse tunnel was used for every Host operation.

The original #620 case-only material parity failure is closed. Controlled retry used new batch `desktop_catalog_v85_20260921_163452` / UUID `2cb55e9e-35fa-40b0-8901-2606e7a4118c` and published Site Product #41 revision 1 plus Slider #17 revision 1 with `republish_parity.ok=true`, zero mismatches, one media row and exactly 160 authoritative active CC Variants; stale active Variants are zero. Windows final state remains `uploaded`, `upload_ready=0`, `needs_update=0`, empty sync error, and no new batch was created during Hero repair.

ERR-49-212 is also closed. Hero #17 no longer persists the intentionally private `store/imported-models` working-media URL. Stored URL is now `https://3dprinthub.ir/media/p/620/6495fc086c41/autumn-apple-3d-print-01.webp`; effective render URL is `/media/p/620/6495fc086c41/autumn-apple-3d-print-01.webp`. The one-time normalization changed exactly one Hero row while keeping Hero revision=1 and ProductCatalogProfile revision=1; Product #620 was not re-published.

Verification is complete: Unified Sync/Hero ownership/import E2E 11/11 PASS; Home/Slicebox/Hero regression 16/16 PASS; compile/diff/Django/no-drift PASS. Production Home/Store/Product return HTTP 200; canonical Hero image returns HTTP 200 and matches Windows SHA. Real Chrome/Playwright at 1440x900 found 3 Hero images, all with nonzero natural dimensions, canonical #620 image present, Product link present, zero private imported-media refs, zero broken images, zero page errors and zero console errors.

Fresh rollback for the final Hero follow-up is `/home/sfkilvrs/3dprinthub-deploy-backups/20260921-165608-phase50-a2x-hero-media-minimal`; exact pre-change runtime file, `.env` and full MySQL gzip all checksum-verify. ERR-49-213 records why the first full-bundle backup attempt hit quota and was replaced by this scoped verified rollback. Exact next project step: start the next explicitly approved Phase50 slice from the current verified repository/Production state; do not re-publish #620 merely for A2X closure.

## 2026-09-21 - A2X material-parity incident history / CLOSED

The failed #620 batch `desktop_catalog_v85_20260921_160339` / UUID `8be482aa-5469-439d-bad3-6dcab3f9f8de` exposed only material-name case mismatches (`pla/petg` versus canonical `PLA/PETG`). Hotfix `143848eeeeac7be8ec64c33ab7aa4c95c9f42165` aligned only material identity comparison with the Store's existing case-insensitive resolver while keeping all other parity fields strict, and carried authoritative Desktop SEO assignment onto the release lineage. Focused Server 6/6 plus compile/diff/Django/no-drift passed before GitHub-first deployment.

The changed condition was then proven by the successful new #620 batch documented above. This historical incident requires no further retry or repair.

## 2026-09-20 - A2R release freeze reached; Production preflight BLOCKED by dedicated tunnel

After Canonical Windows Local PASS, the WIP lineage contains docs-only closure commits beyond tested source `fef8a27dfb66f367a3b383004e21dc7ca18e4659`; runtime/source files are unchanged across those commits. Central gateway preflight exposed and corrected ERR-49-187 with rollback backup `D:\projects\.chatgpt-gateway\project-host.ps1.before-array-fix-20260920-1523.bak`.

The dedicated 3DPrintHub transport itself is currently down: no listener exists on Windows `127.0.0.1:22024` and no active reverse-tunnel SSH process is present. Because project policy forbids cPanel/FTPS/another-project tunnel/alternate router fallback, Production read-only Host/DB/migration verification cannot legally proceed. No Production backup, settings write, deploy or restart has been attempted in A2R.

Exact next: restore the existing dedicated 3DPrintHub reverse tunnel only -> authenticated router Health PASS -> Production read-only repository/branch/HEAD/clean worktree + DB identity + empty migration plan -> fresh source/env/MySQL rollback backup -> GitHub deploy -> masked Payment Readiness and browser checkout/receipt/Admin smoke.

## 2026-09-20 - A2R Canonical Windows Local Gate PASS

Canonical Windows verification ran from isolated clean worktree `D:\projects\3DPrintHub-a2r-local-fef8a27` because the primary Local clone contains unrelated owner/workflow documentation changes and was intentionally left untouched. Exact tested commit: `fef8a27dfb66f367a3b383004e21dc7ca18e4659`; Python 3.12.10.

PASS evidence: touched-surface compile; Django system check (only known Google-credential and CKEditor warnings); `makemigrations --check --dry-run` with no changes; focused payment/Admin regression 29/29; `git diff --check`. The isolated worktree's checkout SQLite has no operational migration history, so its first `migrate --plan` correctly listed the full graph. The required empty-plan check was then run against a disposable copy of the verified canonical Local `db.sqlite3` (133 migration rows; latest Store 0042 / Website 0024) and returned `No planned migration operations`. Original Local DB and primary dirty worktree were not modified.

Production remains unchanged by A2R. Exact next: freeze docs-only release SHA -> reverse-tunnel Production read-only identity/branch/HEAD/worktree/DB/migration preflight -> fresh source/env/MySQL rollback backup -> deploy from GitHub -> masked Payment Readiness + browser checkout/receipt/Admin-review smoke.

## 2026-09-20 - A2R GitHub CI gate PASS; Canonical Windows Local next

A2R GitHub Actions run `35499242459` completed SUCCESS on exact tested source SHA `22437cbbfe263db9134c74fb1ed65b04eab015f8`. Compile, Django system check, no unintended migrations, focused payment/Admin regressions and diff hygiene passed. The preceding failed run was isolated to a test-fixture `patch` import error and is documented as ERR-49-186.

The canonical Windows repository at `D:\projects\3DPrintHub` was verified before Local execution and is currently on unrelated branch `wip/phase50-a2l-owner-qa-20260917 @ 21a1ae27c8f57ce7dbd6cd78bf6a3d548e9bd158` with existing local documentation changes. It must not be reset or overwritten. A2R Local verification therefore proceeds from an isolated Windows worktree pulled from the exact GitHub WIP lineage. Production remains unchanged by A2R at this point.

Exact next: isolated Canonical Windows Local gate -> freeze tested SHA -> Production read-only Host/DB/migration preflight through the dedicated reverse tunnel -> fresh verified source/env/MySQL rollback backup -> GitHub-based deploy -> masked Payment Readiness + browser checkout/receipt/Admin-review smoke.

## 2026-09-20 - Phase50.A.2S finance/receipt ACCEPTED / Production verified

A2S finance/receipt runtime is live on Production at exact clean `a8baf281f2a60cb4acbf301d9db32ef12a627811` on Host branch `release/phase50-a2j-hero-20260915`. MySQL remains `sfkilvrs_EmiAdmin_3dprinthub`; migration plan count is zero. Fresh rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-180912-phase50-a2s-finance-receipt` independently re-verifies source bundle, protected .env and MySQL gzip/checksum.

Production acceptance PASS: `phase30_payment_audit` = OK; `phase50_finance_reconciliation` = OK; manual-payment readiness remains configured+active; StorePayment/paid StoreOrder/Website Payment/PaymentLedgerEntry/ProductionJob counts remain zero, so no financial correction write was required. Home and Store return HTTP 200 after Passenger restart; Host worktree is clean.

ERR-49-193 records the first fail-closed deploy attempt that hit account quota before source promotion. Only a checksum-verified redundant A2L backup plus the incomplete 4KB A2S directory were removed, reclaiming exactly 15,600,484 bytes; the rerun then completed with verified rollback evidence.

Manual-payment reviewer auditing is now durable without a schema change: Store Admin approval carries the authenticated reviewer into existing StoreOrderEvent.created_by; Website manual approval writes reviewer source/id into existing PaymentLedgerEntry metadata. The reconciliation command will fail closed if future paid manual receipts lack reviewer evidence or cross-authority integrity.

A2S Social workflow is also present in this Production source lineage, but no new Instagram publication was triggered by this deploy; #625 current revision remains protected by duplicate Feed/Story receipts. Finance/receipt scope is ACCEPTED. Exact next project work is the next explicitly approved Phase50 slice, not additional financial reconciliation repair.

## 2026-09-20 - Phase50.A.2S finance/receipt deploy runner LOCAL_TESTED / Production preflight PASS

Finance/receipt source is pushed at `8fabbcd59e1b5526e96833238f4999fffc678aed`. Dedicated reverse tunnel is currently healthy. Fresh authenticated Production read-only preflight proves Host branch `release/phase50-a2j-hero-20260915`, exact clean HEAD `888af6b4551b2e6b1e5681aab4c3d9610735474a`, correct GitHub origin, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, migration plan count 0 and `PHASE30_AUDIT=OK`.

A dedicated `phase50_a2s_finance_receipt_deploy.sh` is Local-tested with verified Git Bash syntax and diff hygiene. It requires the exact Production baseline/live GitHub target, rejects migration/dependency/settings/env or unexpected file deltas, requires manual-payment readiness, creates checksum-verified source/.env/MySQL rollback evidence before ff-only promotion, runs post-merge compile/check/no-drift + Phase30 + Phase50 reconciliation, restarts Passenger and verifies public Home/Store HTTP.

Production has not yet been mutated by A2S finance/receipt. Exact next: commit/push runner+docs -> execute the exact GitHub runner through the authenticated reverse tunnel -> require backup PASS + reconciliation PASS + clean final HEAD -> update closure docs.

## 2026-09-20 - Phase50.A.2S finance reconciliation + receipt reviewer audit LOCAL_TESTED

Finance authority remains single-source by domain: Store manual/gateway payments remain `StorePayment/StoreOrder`; custom-order payments remain `website.Payment/PaymentLedgerEntry`; profitability remains derived from `ProductionJob/CostEntry`. No new ledger/model/migration was introduced.

New read-only `phase50_finance_reconciliation` checks Store payment/order/job parity, Website payment/ledger/quote parity, manual receipt presence/storage, ProductionJob coverage and finance-summary totals. Manual Admin approval now preserves reviewer evidence without schema changes: Store passes the authenticated actor into the existing `StoreOrderEvent.created_by`; Website records `review_source=admin_manual` + reviewer user id in the existing payment-ledger metadata.

Verification: touched compile PASS; focused reconciliation 7/7 PASS; Store manual-payment/checkout + Phase8 finance + Phase30 payment/ledger regression 39/39 PASS; Django check PASS with known warnings; `makemigrations --check --dry-run` = no changes; diff-check PASS. First framework-test invocation failed before test execution because the isolated worktree lacked `DJANGO_SECRET_KEY`; ERR-49-192 documents the changed-condition CI-only test environment fix.

Production baseline read-only evidence before this source change: StorePayment=0, Store paid orders=0, Website Payment=0, PaymentLedgerEntry=0, ProductionJob=0; existing `phase30_payment_audit` = OK. No financial data correction is needed. Exact next: documentation commit/push -> authenticated Production preflight -> guarded no-migration GitHub deploy -> Production read-only `phase30_payment_audit` + `phase50_finance_reconciliation` -> close A2S finance/receipt audit if both remain clean.

## 2026-09-20 - Phase50.A.2S Social LOCAL_TESTED / Buffer verified / no repost

A2S starts from accepted A2R release `1d602fcb221ba2e86204d2c18dbd4802df6166fc` on isolated worktree `D:\projects\3DPrintHub-a2s-social-finance`. The historical Social line is parallel to the current release, so it is not merged wholesale. Only the final hardened Social service/config/tests plus the `InstagramCore` and Instagram Settings wiring are ported; unrelated Hero/Image/Product/payment changes are excluded.

Verification: Social tests 32/32 PASS; existing Qt regressions 32/32 PASS; SettingsPage construction 1/1 PASS; compile/diff-check PASS. Real Buffer credential/channel connection succeeds and resolves to Instagram. Real Catalog scan finds 6 public-social-ready Products and zero policy-v4 forbidden-free violations.

Current-ACK Feed/Story-missing candidates are 628, 309, 301, 273, 303. No new post was sent. Product #625 current ACK fingerprint is already represented by both Feed and Story receipts, and the new duplicate guards return true for each; revision 8 remains protected from repost.

Exact next: commit/push this Social slice -> audit StorePayment vs Website Payment/PaymentLedgerEntry vs finance summaries -> implement read-only reconciliation and manual-receipt audit if a reporting gap exists.

## 2026-09-20 - Phase50.A.2R ACCEPTED / Production payment flow verified

Manual-payment configuration is now present and active on Production; masked checks confirm holder + destination configured without printing financial values. Fresh pre-activation rollback remains verified at `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-163425-phase50-a2r-manual-payment-activation`.

A rollback-only Production UAT used real Product #39 and the current Store views/forms with HTTPS Test Client behavior. PASS: Cart add, Checkout redirect to manual payment, destination render, receipt upload -> awaiting_review, authenticated Admin payment review page, Admin approve action -> paid, receipt file cleanup, DB rollback and inventory rollback. No UAT user/order remains in Production; notification side effects were suppressed during the controlled test.

Post-UAT Production remains clean at `888af6b4551b2e6b1e5681aab4c3d9610735474a`, migration plan empty, manual payment ready/active and zero A2R UAT residue. Phase50.A.2R is ACCEPTED.

Exact next: Instagram/SEO Social bounded audit + changed-revision-only publication -> finance reconciliation across StorePayment / Website PaymentLedgerEntry / finance summaries -> receipt audit trail closure.

## 2026-09-20 - A2R manual-payment activation rollback READY / Admin entry required

Before any payment-setting write, the first fresh MySQL backup attempt stopped fail-closed on Host quota (ERR-49-191). The newest existing A2R rollback was re-verified, only one older redundant A2R rollback plus the incomplete activation directory were removed, and exactly 15,669,731 bytes were reclaimed.

Fresh pre-activation rollback is now verified at `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-163425-phase50-a2r-manual-payment-activation`; MySQL gzip and SHA256 validation PASS. Production source remains clean at `888af6b4551b2e6b1e5681aab4c3d9610735474a`, and no payment settings row currently exists.

Raw financial destination values are not propagated through repository/logging paths. The owner must enter the approved destination once through authenticated Django Admin. After that, exact next is masked read-back -> explicit activation -> Checkout/manual receipt/Admin-review UAT -> A2R ACCEPTED.

## 2026-09-20 - A2R PRODUCTION_VERIFIED / secure manual-payment configuration required

A2R guarded resume completed successfully. Production is exact clean `888af6b4551b2e6b1e5681aab4c3d9610735474a` on Host branch `release/phase50-a2j-hero-20260915`; migration plan remains empty. Fresh verified resume rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-160219-phase50-a2r-resume`. The earlier pre-promotion rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-155814-phase50-a2r-payment-finance-admin` is also valid.

Post-deploy Payment Readiness checks PASS: Admin read-only render contains the structural readiness panel, provider/merchant state and no secret identifiers. Manual-payment dry-run PASS. Public Home/Store HTTP smoke PASS after Passenger restart.

Real Windows Playwright browser smoke PASS with zero page errors/console errors/server-error markers: Home 200, Store 200, Product #39 200, Checkout 200 after expected redirect to `/customer/login/?next=/store/checkout/`, and Admin Command Center 200 after expected redirect to `/admin/login/?next=/admin/command-center/`. Authenticated Admin readiness content was separately verified server-side against Production.

Remaining A2R acceptance blocker is configuration, not code: `StorePaymentSettings` row is absent and every `STORE_PAYMENT_*` key is absent from Production `.env`; ZarinPal remains disabled with no merchant credential. No financial destination can be invented or recovered implicitly from historical Git. Exact next for A2R acceptance: provide/store the approved manual-payment destination through the protected environment/Admin path -> take a fresh DB rollback backup -> explicit apply/activate -> masked read-back -> authenticated checkout/manual receipt upload/Admin-review UAT. Only then mark A2R ACCEPTED and proceed to Instagram/SEO Social + finance reconciliation + receipt audit.

## 2026-09-20 - A2R partial promotion safely stopped; resume runner LOCAL_TESTED

First guarded A2R Production execution completed all preflight and rollback gates, including verified source bundle, protected `.env` checksum and valid MySQL gzip backup at `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-155814-phase50-a2r-payment-finance-admin`. It then ff-only promoted Source to `0c9d328299a77c26fdef9450d985276178ecc120` and stopped fail-closed before Passenger restart on ERR-49-189, a runner-only mojibake marker assertion.

Read-only diagnosis proves Production source/worktree is clean, the new Payment Readiness template renders, Merchant/provider state is visible, and no secret environment identifiers are present in rendered HTML. DB/payment settings remain unchanged: manual payment row absent and online gateway disabled/unconfigured.

The original runner now uses ASCII structural markers. A dedicated `phase50_a2r_payment_finance_admin_resume.sh` is Local Bash-tested from exact Production baseline `0c9d328…`; it creates a fresh second source/env/MySQL backup before promoting only the runner/docs correction, then completes post-merge checks, dry-run, Passenger restart and public HTTP smoke.

## 2026-09-20 - A2R release candidate LOCAL_TESTED / Production preflight PASS

Dedicated 3DPrintHub reverse management is restored and authenticated from Windows: `127.0.0.1:22024` -> Host bridge PID 775486 returned `ok=true`, version `1.0.0`, base `/home/sfkilvrs/3dprinthub`. Owner-side break-glass bootstrap returned `REVERSE_TUNNEL_BOOTSTRAP=PASS` with tunnel PID 3898571; the one-minute `flock` watchdog remains installed.

Authenticated read-only Production preflight PASS: Host `nphost4.parsblog.com`, account `sfkilvrs`, repository `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`, exact clean HEAD `65d42e40979830b306e92457093aefe068086f66`, Python 3.12.13, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, and `No planned migration operations`.

Masked payment state before A2R deploy: `StorePaymentSettings` row absent; manual payment inactive/unconfigured; ZarinPal provider selected but environment/site enable are false and Merchant ID is not configured. No payment destination or credential value was printed.

New guarded release runner `scripts/host/phase50_a2r_payment_finance_admin_deploy.sh` is Local-tested. It requires the exact clean Production baseline, live GitHub target equality and fast-forward ancestry, rejects migrations/dependencies/settings/unexpected delta, creates checksum-verified source + `.env` + MySQL gzip rollback evidence before source promotion, performs no migration or payment-settings write, verifies payment dry-run/readiness and a read-only Admin render smoke, restarts Passenger, and checks public Home/Store HTTP.

Release Local gate PASS on Windows: compile, Django check, no model drift, canonical Local migration plan empty, focused payment/Admin regression 29/29, Git Bash syntax and diff hygiene. Exact next: commit/push release branch -> verify live GitHub SHA -> execute guarded runner from fetched GitHub commit -> verify backup + final Production HEAD -> browser Payment Readiness/checkout/receipt/Admin-review smoke -> only then configure/activate manual payment through the secure environment/Admin path after a fresh DB rollback boundary.

## 2026-09-20 - A2R payment readiness panel WIP

The second A2R slice adds a read-only Payment Readiness panel to the existing Phase50 Admin Command Center. It reuses \`payment_gateway_status()\` plus the existing \`StorePaymentSettings\` singleton and exposes only booleans/non-secret provider metadata. Merchant ID and manual-payment destination values are never rendered. Treasury now links directly to the manual-payment singleton Admin. No migration or Production mutation.

## 2026-09-20 - Phase50.A.2R payment/finance/admin WIP started

Status: \`WIP SOURCE IMPLEMENTED / CANONICAL LOCAL TEST REQUIRED / PRODUCTION UNCHANGED\`.

A2R starts from Site release \`65d42e40979830b306e92457093aefe068086f66\` on isolated branch \`wip/phase50-a2r-payment-finance-admin-20260920\`. Audit confirmed that Store migration 0037 already owns the singleton \`StorePaymentSettings\` and \`phase50_commerce_policy_admin.py\` already registers it in Django Admin. The gap is operational: it is not classified in the Finance navigation group, and the historical seed command/tests embed payment destination data in repository source.

The first A2R slice removes payment destination literals from current command/tests, makes the command environment-only + dry-run-by-default + explicit apply/activate/deactivate, suppresses financial values from logs, and places the singleton under Finance Admin. No model or migration change is introduced. Canonical Windows Local regression is still mandatory before any release promotion. Production DB/settings are untouched.

## 2026-09-20 - Phase50.A.2Q legacy-shadow cache hardening LOCAL_TESTED
Owner's new screenshot still shows the historical dark band below the Slicebox. Production was reverified clean at `release/phase50-a2j-hero-20260915 @ 36a69e76f9cd553273862ee400f9391573f3dd01`; public Home is HTTP 200, serves Hero 50.9.0 and current server HTML contains no `id="shadow"`. This is therefore not a regression of the current template; it is the retired Example-4 shadow presentation surviving through stale/cached client markup/style.

A2Q keeps the accepted 1280px Hero and native 3D cuboids, arrows/dots and Product SEO overlay. It adds an explicit `#shadow` hard-kill (display/visibility/background/box-shadow/size all disabled), removes any surviving legacy node before Slicebox boot, and bumps Hero CSS/JS cache keys to `50.10.0`. First local gate failed only because the existing no-shadow test correctly forbids the literal retired asset filename and that literal appeared in the new explanatory CSS comment; the comment was corrected and the changed-condition rerun passed.

Local verification: Django check PASS with historical CKEditor warning; no migration drift; Hero/Home media 19/19 PASS; Node syntax, deploy-runner Bash syntax and diff-check PASS. Rollback ref `backup/pre-phase50-a2q-hero-shadow-cache-20260920 @ 36a69e76...` exists locally. Exact next: commit/push A2Q release -> guarded reverse-tunnel deploy -> fresh Production browser/computed-style acceptance on desktop/mobile.

## 2026-09-19 - ERR-49-181 profile-driven parity hotfix LOCAL_TESTED
Production is already clean at `6f55e0341f3e2ed747421be85cbff218e4fc973e`; A2M authoritative variant code and A2N Hero 50.9 are live. The first changed-condition #625 acceptance retry did not expose another stale Variant bug: it rolled back on a verifier ownership error, `product.fixed_price expected=1095000 actual=0`. For profile-driven Products, zero is correct because active Variants/ProductCatalogProfile own pricing.

The verifier now expects Product.fixed_price=0 whenever current `sales_profiles_json` exists, while still requiring the exact ProductCatalogProfile range and per-Variant facts. A dedicated no-migration hotfix runner is prepared from exact Production baseline `6f55e034...` with source/.env/MySQL rollback evidence and a focused Host regression. The failed receiver transaction did not commit a new Product revision. Exact next: commit/push hotfix -> guarded deploy -> repair the Windows local linkage from the verified pre-attempt Catalog backup -> retry #625 once under the corrected contract -> strict Production read-back -> Buffer Feed+Story.

## 2026-09-19 - Phase50.A.2N Hero frame cleanup LOCAL_TESTED
Owner screenshot reproduced the remaining homepage visual defect: the apparent border was not a CSS border. Slicebox JS re-enabled the original `shadow.png` in `onReady` after wrapper CSS had hidden it, producing both the dark drop shadow and the rectangular raster edge beneath the slider. A2N removes the shadow DOM/runtime path entirely, keeps arrows/dots + 3D cuboids, and bumps public Hero cache keys to `50.9.0`. The accepted frame remains 1280px. A stale Phase45 test still expected 840px; that test contract was corrected before rerun rather than changing the accepted UI back.

Hero/Profile/Import focused gate is 32/32 PASS; Node syntax and diff-check PASS. A2M authoritative re-publish remains bundled in the same release candidate. Production is still `9ce01fdc...` until this combined release is committed/pushed and deployed from GitHub through the dedicated reverse tunnel.

## 2026-09-19 - Phase50.A.2M authoritative full republish LOCAL_TESTED
Real Catalog #625 reached Site Product #39 revision 7 with a nominal republish parity PASS, but read-only Production evidence exposed five active Variants: three current CC-P rows plus two stale EP49-3F rows carrying legacy 1g / 104500-Toman state. The current Windows authority contains exactly three profiles with 60g final weight, 110g material weight and current 1,095,000-1,215,000 Toman pricing. ProductImage currently contains two canonical images; the owner-added screenshot exists locally but was not selected/finalized into the publish batch.

A2M changes the contract from additive merge to authoritative replacement for Product-owned active commerce state. Explicit Windows sales profiles suppress legacy EP49 regeneration, all non-current ProductVariant rows are deactivated, and post-import parity now rejects any extra active Variant by comparing total active count with the current Desktop matrix. Historical rows remain physically present for order/FK rollback safety. No schema migration is required.

Focused Server suite 32/32 PASS; Django check PASS with known CKEditor warning; migration drift none; diff-check PASS. Production remains unchanged at 9ce01fdc until GitHub commit + guarded deploy + fresh rollback backup. Next after deploy is one controlled #625 republish and browser/API read-back proving only the three current profiles remain active.

## 2026-09-19 - Canonical /media/p + manual card-transfer release LOCAL_TESTED
Production was reverified through the dedicated authenticated tunnel as clean `release/phase50-a2j-hero-20260915 @ f13ba8134cf6569c5a95da080bb97077c0cd6745`; MySQL remains `sfkilvrs_EmiAdmin_3dprinthub`. Real #625 import batch `desktop_catalog_v85_20260919_153311` already passed transactional `republish_parity.ok=true`, retained Site Product #39 and advanced Product revision to 6. The remaining public failure is now isolated: canonical Product files are stored under effective Production `MEDIA_ROOT=/home/sfkilvrs/3dprinthub/media` as `p/625/<sha12>/<seo>.webp`, but the DEBUG=False public media allowlist only routed legacy `store/products|categories|seo`, so `/media/p/...` returned HTTP 404.

Local fix extends only the public image allowlist/URL route to `p/`; private `store/imported-models/` remains rejected. Windows verifier is handled separately on the canonical Windows branch and accepts only legacy public Product media plus canonical `/media/p/`. Manual bank-transfer commerce already existed; this release adds the approved dry-run-by-default payment-settings seed and best-effort operator notification after receipt persistence. Production currently has no StorePaymentSettings row, so card transfer is implemented but not configured until post-deploy backup + explicit seed apply.

Verification: compile/check/no-drift PASS; public-media/manual-payment/checkout/unified-import 18/18 PASS; `git diff --check` PASS. Two stale StoreCheckout test fixtures were corrected after they hit migration-seeded `ShippingMethod(code=post)` and the current weighted shipping signature; no Production behavior was changed by those test-only fixes. Exact next: commit/push + rollback ref -> guarded no-migration deploy from GitHub -> public #625 canonical media HTTP verification -> fresh DB backup/readiness -> apply payment settings -> safe read-back -> reconcile Local #625 ACK without re-import -> Instagram Feed+Story -> conservative Host backup retention cleanup.

## 2026-09-19 - #625 stale Profile range root cause fixed LOCAL_TESTED
Production is clean and verified at `8ec35d269ddab05bed5fab7d9c3fcc3fb6691fc7`; Hero 50.8 and the shared Desktop pricing formula are live. Real #625 retry batch `desktop_catalog_v85_20260919_151926` correctly failed closed with only `profile.price_min/max` stale: expected 1095000-1215000, actual 705000-825000. The absence of Filament/Variant mismatches proved fresh 150k/50k Offer facts had reached the managed Variants while the persisted ProductCatalogProfile range had not been finalized after the last matrix mutation.

Root cause is now closed at the actual mutable boundary: `sync_desktop_profile_matrix()` calls one reusable `finalize_product_variant_prices()` immediately after updating/deactivating CC-P Variants. The existing Catalog Profile wrapper uses the same finalizer, so there is one range authority and no dependency on post-save signal ordering. Exact #625 regression starts from stale 705k-825k and proves Bambu/no-preheat=1095000 plus eSUN/preheat=1215000 => Profile range 1095000-1215000.

Verification: exact regression PASS; pricing/API + Unified Import E2E 12/12 PASS; Python compile/check/no-drift PASS. One unrelated stale UI assertion for removed `filament_visual_options` remains the already-documented Production-lineage contract and was not retried unchanged. Deploy runner baseline is now exact Production `8ec35d...`; next is commit/push -> guarded deploy with fresh rollback backup -> re-mark #625 ready -> fresh Local backup -> one changed-condition republish retry -> full Product #39 read-back/browser -> Instagram Feed+Story.

## 2026-09-19 - Hero border/mobile image-priority + pricing release LOCAL_TESTED
Dedicated 3DPrintHub reverse tunnel is healthy again: Windows `127.0.0.1:22024=True`, authenticated bridge `ok=true`, base `/home/sfkilvrs/3dprinthub`. Production identity was reverified read-only as clean `release/phase50-a2j-hero-20260915 @ ba05c7fc479ae94d4a85676442008e018dbbcc67`.

Owner screenshot acceptance adds a presentation-only Hero correction on top of the already-tested pricing release. The Slicebox outer runtime frame is explicitly border/outline/box-shadow free. Mobile <=720px is now image-priority: 4:3 media area, long description hidden, SEO keyword pill hidden, CTA hidden, and only a compact maximum-two-line white title remains over a low-height translucent strip. Desktop Product SEO copy/link behavior is unchanged. Hero CSS cache key is `50.8.0`.

Combined focused gate: 16/16 Hero mobile/Slicebox + pricing tests PASS; Python compile PASS; Django check PASS with known CKEditor warning only; no migration drift; deploy runner Bash syntax and `git diff --check` PASS. Guarded runner now also backs up the current collected Hero CSS, runs collectstatic under temporary `umask 022`, requires exact source/collected SHA parity and verifies public Home/CSS `50.8.0` markers after restart.

Exact next: docs/commit/push new release SHA -> execute guarded runner through recovered tunnel -> Production Home/CSS verify -> one official #625 publish from already-refreshed Windows snapshot -> strict Product #39 read-back/browser -> real Buffer Feed+Story and Highlight target `اسباب بازی`.

## 2026-09-19 - ERR-49-174 unified Desktop-managed pricing LOCAL_TESTED
Production media-path baseline is the prior `ba05c7fc...` release pending fresh Host verification through the dedicated reverse tunnel. The next Server delta is pricing-only/no-migration: Desktop-managed `CC-P...` Variants now calculate from the same Catalog formula (material sale cost + print + supervision + preheat + assembly) using exact Desktop profile inputs, and when managed Variants exist they alone define the Product Catalog public price range.

Targeted Server verification: Python compile PASS; Django check PASS with known CKEditor warning only; `makemigrations --check --dry-run` = no changes; five focused pricing/mapping/API regressions PASS. Rollback ref: `backup/pre-phase50-a2l-pricing-engine-20260919 @ ba05c7fc479ae94d4a85676442008e018dbbcc67`. Pricing source is pushed at `a5f02ecef9321cf148451f1b1a60df42511cd7dc`. A dedicated guarded runner `scripts/host/phase50_a2l_pricing_engine_deploy.sh` is LOCAL_TESTED with Bash syntax/diff-check PASS; it enforces baseline `ba05c7fc...`, live GitHub SHA, clean Host, MySQL identity, empty migration plan, publish-readiness, verified source/.env/MySQL backups and post-merge pricing runtime authority. Exact next: commit/push this runner -> restore/verify dedicated reverse tunnel 22024 -> execute exact runner SHA -> owner-default PLA refresh/real #625 republish.

## 2026-09-19 - ERR-49-173 real #625 Republish failure isolated / media-path hotfix LOCAL_TESTED
Production is currently clean at `release/phase50-a2j-hero-20260915 @ c04539acfc6dd456699079edf206de019bf346e2`. The enlarged Product Hero/SEO/link and complete post-import parity contract are live. The dedicated reverse tunnel remains the only authorized Host path.

Owner retried real Catalog #625 after that deploy. Three official Batch/FTP/Bridge attempts reached the receiver but each transaction rolled back with MySQL `Data too long for column 'image'`. Read-only Catalog evidence now shows `workflow_status=batched, upload_ready=1, server_status=failed`; the failed run did not produce a valid new ACK, which is why Site->Instagram reported one item with no valid public link. The previous Product #39 page remains publicly reachable from the last good revision.

Root cause is bounded and confirmed: default ImageField persisted max length is 100; old content-addressed main path measured 98 characters but Gallery path measured 106 for the real #625 SEO filename. Local hotfix uses compact `p/<desktop-id>/<sha12>/<seo-basename>` paths, preserves the exact SEO basename, validates the real field max length before save, reuses identical bytes and fails closed on hash collision. Focused 18/18 regression plus compile/check/no-drift PASS.

Exact next: commit/push the hotfix + guarded runner -> deploy exact GitHub SHA from current Production `c04539a...` -> fresh MySQL/Product-media backup -> invoke the official Windows `mark_ready_many/publish_many` path for #625 -> require strict parity/public URL/media SHA+basename read-back -> then run Buffer Instagram Post+Story from that newly verified ACK only.

## 2026-09-19 - Phase50.A.2L Hero scale + complete Republish contract LOCAL_TESTED
Status: `LOCAL_TESTED / GITHUB+PRODUCTION NEXT`.

Dedicated reverse tunnel `127.0.0.1:22024 -> Host 22224` is healthy and Production is exact clean `release/phase50-a2j-hero-20260915 @ 16e24292d697e79bc6498d44826e191d6da57e23`. MySQL identity/readiness and empty migration plan were previously verified; no schema change is part of this delta.

Owner screenshot/request adds four acceptance requirements: enlarge the Example-4 Slicebox, display real Product SEO copy on the homepage, make Product Hero media/caption navigate to the Product detail page, and make same-identity Windows Republish update/verify every Desktop-owned Product parameter. Real Catalog/Production evidence isolated Product #625 -> Site #39: receiver revision reached 5 and current image bytes/current active Profiles were present, but ACK success was too shallow, Product media filenames churned with random storage suffixes, and explicit manufacturer was collapsed into brand.

Local fix now: Product-backed Hero is authoritative whenever available; wrapper grows to 1280px with reserved 16:9 responsive sizing and CSS cache key 50.7.0; Product meta title/meta description/focus keyword + Product schema are rendered in the Hero and the full caption plus image link to `slide.target_url`. ERR-49-172 adds transactional post-import parity for title/SEO/price range/media basename+SHA/Profile/Variant/material/brand/manufacturer/color/weight/time/dimensions/pricing inputs; any mismatch rolls back and returns failed ACK. Public Product media uses Product-specific content-addressed directories with exact SEO basename and idempotent same-byte reuse.

Verification: Python compile/check/no-model-drift PASS; focused Republish/Hero/Profile/Admin/Visibility suite 37/37 PASS, including exact SEO filename/idempotence, deliberate parity-failure rollback and distinct manufacturer regression. One unrelated stale Filament storefront-template assertion was excluded after its first failure rather than repeated unchanged. Exact next: final diff/runner syntax -> documentation commit/push -> exact-SHA guarded Host deploy -> browser desktop/mobile Hero/link verification -> fresh Catalog+MySQL/media backup -> controlled #625 republish -> read-back parity/public Product verification.

## 2026-09-16 - PHASE50.A.2J STANDALONE HERO PRODUCTION VERIFIED
Status: `PRODUCTION_VERIFIED / STORE_EMPTY / WINDOWS REPUBLISH READINESS NEXT`.

Production and live GitHub release source were reverified exact at `859b9e77de1c8ecd5c53a9c395382b35579f78b4` on `release/phase50-a2j-hero-20260915`; Host worktree is clean. MySQL is `sfkilvrs_EmiAdmin_3dprinthub`, migration plan count is zero, and Store Product/Variant/ProductImage counts remain `0/0/0`. Exactly four safe source-backed Hero slides are active: assets `119,120,135,136` with sort order `10,20,30,40` and bounded short descriptions.

ERR-49-147 is closed. The failed seed was not schema drift: MySQL/model description max length is 480, but the later Persian Hero runtime could return 498 characters. The failed transaction fully rolled back. Runtime and Seeder are now bounded; focused 29/29 and broad Hero 90/90 tests PASS. Verified rollback evidence is `/home/sfkilvrs/3dprinthub-deploy-backups/20260916-030333-phase50-a2j-description-seed`; both source bundles, MySQL gzip and Hero JSON pass verification/checksum gates.

Production browser acceptance PASS: desktop 1440x900 exposes four A2J slides and no legacy Hero JS; a manual transition created five real preserve-3d cuboids using `p50j-cuboid-v`, advanced the active slide and cleaned the overlay. Mobile 390x844 used fallback with zero cuboids, changed slides without horizontal overflow, and had no page errors or broken Hero images. Store remains HTTP 200 with no Product-detail links. A3/payment changes are absent from this release delta.

Current branch/commit for the Production runtime: `release/phase50-a2j-hero-20260915` / `859b9e77de1c8ecd5c53a9c395382b35579f78b4`. Current exact next step: return to canonical Windows `D:\projects\3DPrintHub`, re-verify its branch/head/Catalog DB/backup/receiver readiness, then launch the exact tested Catalog Center runtime for intentional Product/image republish; do not deploy the broader Windows branch to Production.

## 2026-09-15 - REVERSE TUNNEL RECOVERED / SELF-HEAL CONTRACT VERIFIED
Status: `TUNNEL_HEALTHY / BRIDGE_AUTHENTICATED / WATCHDOG_CRON_PRESENT / DEPLOY THROUGH TUNNEL NEXT`.
Windows loopback `127.0.0.1:22024` is listening again. Authenticated bridge reports `ok=True`, version `1.0.0`, base `/home/sfkilvrs/3dprinthub`. Tunnel-side `crontab -l` proves the one-minute 3DPrintHub watchdog entry is installed with `flock` and the repository bootstrap. Normal Host execution now resumes through the tunnel; no more routine owner-pasted deploy commands.

## 2026-09-15 - PERMANENT REMOTE EXECUTION TOPOLOGY CONFIRMED
Status: `REMOTE_DESKTOP_LOCAL / REVERSE_TUNNEL_HOST / WATCHDOG_REQUIRED`.
Owner reconfirmed the permanent operations rule: all Local development/testing is performed on the verified Windows workstation through Remote Desktop; all Production Host operations are performed through the dedicated 3DPrintHub reverse tunnel (`127.0.0.1:22024` -> Host bridge `127.0.0.1:22224`). Routine deploy commands must not be handed back to the owner while the authorized tunnel is healthy. The cPanel one-minute watchdog plus repository bootstrap is required to auto-recover the tunnel after disconnects. Tunnel was manually recovered by the owner and Windows loopback 22024 is listening again; next is GitHub-first deployment and final Store reset/QA through that tunnel.

## 2026-09-15 - CLIENT HANDOFF BLOCKED ONLY BY HOST EXECUTION TRANSPORT
Status: `GITHUB_READY 1dc3f31 / LOCAL+CI GATES PASS / PRODUCTION 70a74e6 / HOST TRANSPORT BLOCKED`.

Final application + Store Reset + Hero candidate and guarded deploy runner are on GitHub. Production remains intentionally unchanged because the dedicated 3DPrintHub reverse watchdog stopped running and there is currently no second authorized Host command channel. FTPS read-only evidence proves the private state exists but is stale; authorized-key fingerprint parity is correct; cPanel API cannot authenticate with the stored FTP credential; no auto-deploy hook exists. Exact next operation after cPanel recovery is: authenticated identity/readiness -> guarded GitHub deploy -> fresh MySQL/media reset backup -> Store Reset -> Production browser acceptance.

## 2026-09-15 - CLIENT HANDOFF DEPLOY RUNNER LOCAL_TESTED / PUSH NEXT
Status: `GITHUB_CANDIDATE dd1e770 / DEPLOY_RUNNER_LOCAL_TESTED / PRODUCTION STILL 70a74e6`.

Repository handoff candidate is pushed at `dd1e770abd26438021d9728a7ee616c89429e137`. Dedicated `scripts/host/phase50_client_handoff_deploy.sh` now guards exact Production baseline `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7`, live GitHub target equality, ff-only promotion, no migration/dependency/settings delta, source/.env/static rollback backup, collectstatic, Passenger restart, authenticated readiness and Hero/Store verification. Runner bash syntax, diff-check and secret scan PASS. Production is not yet mutated; reverse tunnel 22024 must be restored before execution.

## 2026-09-15 - CLIENT HANDOFF DELIVERY CANDIDATE LOCAL_PASS / PRODUCTION DEPLOY+RESET NEXT
Status: `LOCAL_PASS / GITHUB PROMOTION NEXT / PRODUCTION NOT YET MUTATED`.

Owner delivery scope is now explicit: finish the Windows publishing workflow, replace the visibly stale Home Hero with the full-screen native 3D cuboid/Slicebox implementation, and empty the current Production Store Products before client handoff while preserving source assets, master data, Portfolio, Hero slides and historical commerce records. The Local Store Reset endpoint is fail-closed and now has a repository-owned backup-preparation helper `scripts/host/phase50_store_reset_prepare.py`; reset cannot run unless a fresh real MySQL gzip dump, exact live-count manifest and checksum-identical Product media backup exist under the approved backup root. Manual/unlinked Products, inventory movements, protected relations, count drift or media/hash drift block deletion.

Hero candidate `50.3.0` uses full-bleed desktop media, dark professional stage, glass caption, random horizontal/vertical 3D cuboids, 3/5/7 slice variation, sequential dispersion and mobile/reduced-motion fallback while keeping Django SSR title/description/alt/Product links authoritative. Windows Site→Instagram sequencing also remains in this candidate: Site publish/public URL verification precedes Instagram; live Instagram delivery remains disabled until Professional Account credentials are configured in the OS secret boundary.

Local verification: Store Reset + Hero 8/8 PASS; broader Qt/Publish/Instagram/SiteConnection 57/57 PASS; touched Python compile PASS; Node syntax PASS; Django check PASS with known CKEditor warning only; no model drift; migration plan empty; `git diff --check` PASS. Canonical Local/GitHub baseline before this candidate is `8123b024f1afe3acc0427738391835c195f93529`. Reverse Host loopback `22024` is currently unavailable, so no Production deletion/deploy is claimed yet. Exact next: commit/push this tested candidate, recover/verify authorized Host transport, deploy from GitHub with fresh source/env/static rollback evidence, generate fresh MySQL+media Store Reset backup, run preflight, reset only if eligible, then verify empty Store + preserved Hero/master/source data + live 3D Hero browser behavior.

## 2026-09-14 - ERR-49-144 GitHub/backup/foreground checkpoint
Status: `GITHUB RUNTIME PUSHED / BACKUP VERIFIED / QT APP RUNNING / CI CONTRACT CORRECTION LOCAL_PASS`.

Runtime/docs commit `1a5ba6a4fde2d4668bad5f191b1ac652b18176b4` was pushed and live-remote verified. Before foreground launch, canonical Catalog backup `D:\projects\3dprinthub-backups\err49-144-published-gallery-20260914-192355\catalog-before-err49-144-launch.sqlite3` was created with exact SHA256 parity to the source (`B47105E97E60F3294CEC90027FDCDCCBB5FAB8AB1B7EE50175252798F1BF36EB`), equal size 302288896 bytes, `integrity_check=ok`, 635 Products and 19 Published rows. Qt was launched from the pushed runtime as PID 54440; startup reports 6 routes, 11 actions and 11 cores with empty stderr. Post-launch read-only DB quick check remains ok with 635 Products / 19 Published.

GitHub workflows for `1a5ba6a...`: Single Active AI PASS, Modern Acquisition PASS, Windows Portable PASS; Qt6 Crawl + AI Runtime failed only because `test_phase49_3i42b_core_parity.py` still asserted the superseded three-large-column layout. Runtime behavior was not the failure. The stale test contract was updated to the owner-approved four compact columns and the exact failed CI foundation/parity suite now passes 23/23 locally. Corrective test/docs commit + push is next; Production remains untouched by ERR-49-144.

## 2026-09-14 - ERR-49-144 Published workspace + legacy Product gallery truth LOCAL_TESTED
Status: `LOCAL_TESTED / DOCUMENTED / COMMIT+PUSH NEXT / PRODUCTION NOT TOUCHED BY THIS SLICE`.

Owner foreground QA exposed two Local Qt regressions: already-published Products disappeared from `Sent / Published` as soon as a Local edit set `needs_update=1`, and older Product galleries created cards from every raw source URL even when only a smaller set of real local files existed. The fix keeps an uploaded Product in the Published lifecycle while the existing work queue still carries its republish work. ImageCore now separates source-image evidence from factual locally-displayable files; legacy numbered local files are displayable without weakening the strict publish mapping, and unmapped display-only cards cannot mutate selection/SEO/delete state. Gallery density is restored to four compact columns.

Real canonical Catalog read-only acceptance after the patch: Published count=19; Product #33 source URLs=60 / displayable local files=16; #34=60/25; #63=2/2; #628=2/2; #634=2/2. Modern finalized SEO WebPs for #63/#628/#634 remain exact. Focused + adjacent Crawl/Publish suites are 77/77 PASS. The only intermediate test failure was an obsolete expectation that a dirty uploaded Product leaves Published; the contract was corrected to require presence in both Published and Work Queue. Rollback branch `backup/pre-err49-144-published-gallery-regression-20260914` points to pre-fix `b85f946094ffeb0aea406ebaf6603273a7ef49ed`.

No Django/Catalog migration, canonical Catalog write, media rename/delete, secret change, Host source change or Production DB write occurred. Last verified Production source remains the previously documented `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7`; this Windows-only fix does not claim a Production deployment. Exact next: commit/push this isolated delta, create a fresh checksum-safe Catalog backup, relaunch the pushed Qt runtime and complete owner foreground verification of Published and image galleries.

## 2026-09-14 - ERR-49-142 DIAGNOSTIC HOTFIX LOCAL_TESTED / PRODUCT303 PREVIEW READY
Status: `LOCAL_TESTED / COMMIT+PUSH NEXT / PRODUCT303_PREVIEW_ONLY`. The canonical-profile publish blocker still fails closed, but its corrupted question-mark diagnostic was restored and regression-tested. Focused Catalog publish tests 11/11, compile and diff-check PASS.

A full-Catalog readiness audit was executed on a checksum-safe SQLite copy: 5 non-uploaded approved candidates exist; 4 still need factual operator inputs, while Product #303 is the only AI-fixable-only candidate. A DB+Product-folder preview repaired #303 using keywords already present in its finalized image metadata, then re-finalized Content/Images; preview publish gate became ready with 5 valid WebPs and DB integrity `ok`. Canonical #303 remains unchanged until a fresh backup/write gate.

## 2026-09-14 - SALES EXPANSION: PRODUCT #62 ACCEPTED / 3 PRODUCTS ORDERABLE
Status: `PRODUCT62_ACCEPTED / SALES_ACTIVE / GITHUB_07772ca / PRODUCTION_70a74e6 / PRODUCT84_STALE_PUBLIC_CLEANUP_PENDING`.

Latest application-source checkpoint on live GitHub is `07772ca9247357ff63d2395eea9eed70780c9a68`; all three attached GitHub checks passed. This documentation-only checkpoint may advance the branch HEAD without changing the Production application source. Production is exact clean `70a74e6f21113ae6bc5ed1f679d1e57e4e5a8eb7`, correct MySQL, empty migration plan and receiver readiness true. The ERR-49-138 stale-public source fix is approved on GitHub but is not yet live because the current reverse-command execution safety boundary blocks Host Git mutation; do not bypass that boundary.

Catalog #62 -> Host asset 140 -> Site Product 18 is now accepted. Canonical Profile repair used `CommerceCore.save_profiles()` with verified facts only: fixed 500,000 Toman, 138 g, 180 min, PLA / E-Sun / white, stock snapshot 1 roll. Fresh Catalog rollback backup: `D:\projects\3dprinthub-backups\phase50-profile62-write-20260914-152628`; fresh Production MySQL prepublish backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-152920-product62-prepublish`. Republish passed Batch/FTP/Bridge strict ACK, public media/page, orderable visibility, Variant API and Chromium Cart acceptance. Variant 884 is orderable; legacy Variant 877 is disabled for ordering. No test Cart/Order write was delivered.

Production customer-orderable set is now Product #16 (#628), #17 (#634), and #18 (#62). Product #19 (#84) is still active/indexed but has 0 orderable Variants; its selected black-matte inventory is zero, so it must not be made sellable by substituting white/pink inventory. Exact next: promote the approved stale-public commit through an authorized GitHub-first Host path, republish #84 so non-orderable state commits as inactive/noindex, then audit the next factual candidates (including #43 only if its missing operator facts are complete).

## 2026-09-14 - ERR-49-138 STALE PUBLIC ORDERABILITY LOCAL_TESTED
Status: `LOCAL_TESTED / DEPLOY NEXT`. Production is verified clean at `70a74e6...`; #16/#17 have orderable Variants while #18/#19 have zero. ERR-49-138 makes stale active/noindex state fail closed without transaction rollback and changes importer state to `publish_incomplete` when visibility remains false. 19 E2E/visibility/Variant tests PASS, compile PASS, no migration drift, diff-check PASS, dedicated no-migration runner syntax PASS. Exact next: commit/push -> guarded deploy -> canonical repair #62 -> republish #62 -> stale-safe republish #84 so it leaves public Store until matching stocked black-matte offer exists.

## 2026-09-14 - ERR-49-135 ORDERABLE PUBLISH CONTRACT LOCAL_TESTED

Status: `LOCAL_TESTED / COMMIT+PUSH+DEPLOY NEXT / #628+#634 SALES-READY / #62+#84 REPAIR REQUIRED`.

After the accepted #628/#634 batch, #62 and #84 were image-refinalized and imported as Site Product #18/#19 with public page/media HTTP 200. Real Chromium customer QA then correctly failed: both Products exposed only disabled Variants. Store API evidence shows `orderable=false` because the imported Variants are legacy fallback rows with empty profile_key/size_label and insufficient color stock. Local Catalog evidence proves #62/#84 had empty canonical sales_profiles_json and sales_profile_ledger_json before publish, while healthy #628/#634 carry canonical Profile ledgers.

ERR-49-135 fixes the contract instead of masking data: Desktop publish gate now requires at least one canonical sales Profile before FTP; Store API and final Catalog visibility share one `variant_is_orderable()` authority; visibility additionally requires `orderable_variant=true`. Local verification PASS: Python compile, 35 broader Store tests, 19 Catalog Profile/Publish tests, Django check with known warnings only, no migration drift, empty migration plan, diff-check, and Git-Bash syntax/contract for the dedicated no-migration deploy runner. Rollback branch `backup/pre-err49-135-orderable-publish-contract-20260914` points to `e9e2257...`. Exact next: commit/push -> guarded Production deploy from `6569e5a...` -> checksum backup -> canonical Profile bootstrap for #62/#84 -> mark ready/update -> republish same identities -> strict ACK plus live Cart acceptance. #43 remains blocked on factual operator Material/Color + image metadata and must not be guessed.

## 2026-09-14 - OWNER-LICENSE HOTFIX PRODUCTION_VERIFIED / SALES STARTED

Status: `PRODUCTION_VERIFIED / BOUNDED_MULTI_PRODUCT_ACCEPTANCE_PASS / SALES_STARTED`.

Production is exact clean runtime `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`; the guarded no-migration owner-license hotfix deploy passed with Home/Store/Bridge/readiness HTTP 200 and `ready=true`. A fresh canonical Catalog SQLite backup was created with SQLite backup API at `D:\projects\3dprinthub-backups\phase50-owner-license-retry-20260914-141227`; source and backup both passed integrity, Product/receipt/history counts matched, and the two target rows matched before mutation.

Bounded retry of exactly Product #628 and #634 then passed through the mature Batch 8.5 -> FTP -> Bridge import path: published=2, failed=0, skipped=0. #628 maps to Site Product #16 `/store/product/majestic-hydra-voronoi-art-sculpture/`; #634 maps to Site Product #17 `/store/product/flexi-mini-seal/`. Both ACKs report `visible_on_store=true`, `public_http_ok=true`, active Variant/price/category/image checks true, and all reported Product-owned WebPs return HTTP 200 image/webp. Local state for both is now `workflow_status=uploaded`, `upload_ready=0`, `product_sync_error=''`.

Real Chromium Production QA also PASSed without creating an order: #628 resolved Variant 651 at 360,000 Toman and #634 Variant 775 at 560,000 Toman; both Cart buttons enabled, form targets were canonical `/store/cart/add/<slug>/`, and exact POST payloads carried `variant_id` plus `quantity=1`. Requests were intercepted before server delivery, so no test cart/order write was created. No non-empty-src Product image was broken and no browser page errors occurred. Exact next: factual readiness/media/stage audit of only remaining exportable #43/#62/#84; publish only the subset that passes current gates, with a new pre-publish backup.

## 2026-09-14 - ERR-49-131 Owner-approved license Host parity LOCAL_TESTED

Status: `LOCAL_TESTED / COMMIT+PUSH NEXT / PRODUCTION STILL 44a7be9`.

After Product #63 acceptance unlocked bounded publishing, Products #628 and #634 were sent through the mature FTP/Bridge path but both returned `review_required`; neither was falsely marked uploaded. Repository evidence corrected the initial diagnosis: the canonical 2026-09-01 owner policy intentionally keeps source `commercial_status` as evidence while `source_license_owner_approved=1` is the explicit business approval authority. Windows Stage-5 readiness and `Database.exportable()` already honor this override. Host importer editorial classification, `ImportedPrintAsset.can_convert_to_fixed_product`, and final Store visibility checked only the raw status and therefore disagreed with Desktop.

The Local hotfix introduces one effective-license rule on Host: explicit owner approval OR raw status in allowed/owned/public_domain. It never rewrites source status. Owner-approved `review` can publish; `review` with owner approval disabled remains fail-closed. Verification PASS: touched Python compile, focused 9 Django tests, broader 16 Site regressions, 18 Catalog owner/bulk-publish regressions, Django check with known warnings only, no migration drift, empty migration plan, diff-check, and Git-Bash syntax/contract for `scripts/host/phase50_owner_license_hotfix_deploy.sh`. Rollback branch `backup/pre-err49-131-commercial-license-publish-gate-20260914` is live at exact pre-hotfix `693c7e8...`. Production remains clean `44a7be9...`; exact next: commit/push -> guarded no-migration deploy -> fresh Catalog SQLite backup -> retry exactly #628/#634 -> strict ACK/public page/media/selector/cart verification before widening sales publication.

## 2026-09-14 - Phase50.A.2I + A2G Bridge PRODUCTION_VERIFIED / CONTROLLED PRODUCT GATE PASS

Status: `PRODUCTION_VERIFIED / PRODUCT63_ACCEPTANCE_PASS / BOUNDED_BULK_UNLOCKED`.

Production was promoted GitHub-first from clean `443d1b70ecdf59e26b106d8887d56cb0e61ece8d` to exact approved commit `44a7be91057c60891960fbb9d9b4f53780273c33` with `scripts/host/phase50_a2i_bridge_hero_combined_deploy.sh`. Verified rollback evidence is `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-130234-phase50-a2i-bridge-hero`. MySQL identity is correct, all required Store 0036-0042 + Website 0024 migrations are applied, migration plan stayed empty, publish readiness stayed true with no blockers, source/env/static backup hashes passed, collectstatic copied the three changed Hero assets, Passenger restarted, and final Host worktree is clean.

Public verification PASS: Home/Store/Bridge health/readiness/Product #15/Hero API/A2I CSS/A2I JS/mature Hero engine all HTTP 200. Product #15 exposes exactly two Product-owned gallery WebPs and both return image/webp 200; no private `store/imported-models` URL is exposed. Production browser QA found five Hero slides, exactly seven temporary A2I slices during desktop transition and zero after cleanup, zero slices on 390px mobile and exact 390px document width.

The existing controlled Windows Product #63 ACK was re-read from canonical Catalog SQLite read-only and passed the actual strict runtime predicate: status `created`, server id `138`, Site Product `15`, `visible_on_store=True`, `public_http_ok=True`, Product URL `/store/product/flexi-gecko/`, and `ack_item_confirms_publish(..., require_store_visibility=True)=True`. Local state is `uploaded`, `upload_ready=0`, sync error empty. Production Product browser QA resolved canonical Variant `618`, showed price `2,303,200` Toman, enabled Cart and generated the real POST payload for variant 618 / quantity 1; the request was intercepted before server delivery so no test order/cart DB mutation was created. The only zero-width image was the intentional lightbox `<img>` placeholder with no `src`, not broken Product media.

ERR-49-128/129 record two acceptance-harness-only corrections (receipt schema introspection and Windows console encoding). Exact next engineering gate: bounded multi-product publication may begin with a small factually-ready set; parallel Phase50 finance/payment/admin development may continue. Owner visual review of the live Hero remains useful but is no longer a technical blocker for the controlled Product publication path.
## 2026-09-14 - Phase50.A.2I combined Bridge + Hero deploy runner LOCAL_TESTED

Status: `LOCAL_TESTED / COMMIT+PUSH NEXT / PRODUCTION STILL 443d1b70`.

Actual Local and live GitHub are clean and exact at `b1bbdeec2db2f3876def2fd1c61d17db01e67fb7`; Production was reverified through the authenticated reverse bridge at clean `443d1b70ecdf59e26b106d8887d56cb0e61ece8d`. A dedicated combined no-migration/no-DB-write deploy runner now covers the pending ERR-49-125 Product-owned Bridge media fix plus A2I Slicebox-inspired Hero assets. Unlike the older Bridge-only runner, it intentionally performs collectstatic and verifies source/collected hashes for the A2I CSS/JS.

Local gate PASS: Bash syntax, both Hero JavaScript syntax checks, Python compile, focused Bridge/Hero Django tests 17/17, Django check with known warnings only, no model drift, empty migration plan, reviewed baseline-to-target delta and no migration/requirements/settings delta. Rollback branch `backup/pre-phase50-a2i-combined-deploy-20260914` is now live on GitHub at exact pre-runner SHA `b1bbdee...`. ERR-49-127 records the one corrected PowerShell refspec interpolation failure; no source or Production mutation occurred. Exact next: commit/push runner + docs, verify live GitHub target, execute only the repository-owned combined runner from Production baseline `443d1b70`, then Production browser Hero desktop/mobile plus Product #63/#15 Bridge media, selector/cart and strict-ACK acceptance before bulk publishing.
## 2026-09-13 - Phase50.A.2I Slicebox-inspired 3D Hero LOCAL_TESTED

Status: `LOCAL_TESTED / COMMIT+PUSH NEXT / PRODUCTION STILL 443d1b70`.

Local and live GitHub baseline before A2I are exact at `ae8df27764b4452e2858429f3ee5759b0613e173`. A2I extends the existing managed Django Hero with a dependency-free Slicebox-inspired desktop transition: seven temporary 3D slices/cube faces are built only during transitions while the mature server-rendered title/description/alt/Product-link, timing, arrows, dots, keyboard, swipe and automatic rotation remain authoritative. Widths below 721px, reduced-motion and unsupported CSS 3D fall back to the mature transition engine.

Local verification PASS: changed Python compile, both Hero JavaScript syntax checks, focused Hero/Public-Media suite 30/30, Django check with known warnings only, no model drift, empty migration plan, diff-check, and real Playwright Home QA. Browser evidence: four real slides; desktop transition produced one overlay with exactly seven slices then removed it; 390px mobile produced zero slices and exact 390px document width. No migration, dependency, Product data, pricing, inventory, cart/payment authority or DB write was introduced.

The focused suite also exposed one stale Phase49.2C expectation that still required private imported working-media after ERR-49-125. The test was aligned to the current Product-owned public-media contract; runtime was not reverted. A temporary PowerShell newline-escaping edit defect was caught by source readback before tests and corrected before the passing gate.

Production remains unchanged at last verified `443d1b70ecdf59e26b106d8887d56cb0e61ece8d`. Exact next: create rollback branch at the pre-A2I baseline, commit/push this reviewed delta, then build a dedicated combined no-migration deploy path because A2I requires collectstatic while the earlier Bridge-only runner intentionally forbids it. Production acceptance must include A2I static hashes/Home desktop+mobile and the still-required Product #15/#63 Bridge-public-media, selector, cart and strict-ACK gate before bounded bulk publication.
## 2026-09-13 - A2G Bridge media hotfix deploy runner LOCAL_TESTED

Status: `LOCAL_TESTED / COMMIT+PUSH NEXT / PRODUCTION STILL 443d1b70`.

Production was reverified through the authenticated reverse bridge at exact clean Host HEAD `443d1b70ecdf59e26b106d8887d56cb0e61ece8d`, correct branch/repository and healthy receiver. Local/GitHub remain exact at `7da77d30ed8504200c41c99270533631bfeffa21` before this runner delta. A dedicated no-migration/no-DB-write/no-collectstatic runner `scripts/host/phase50_a2g_bridge_media_hotfix_deploy.sh` now guards that exact Host baseline, live GitHub target, reviewed delta, source/.env backup, ff-only promotion, empty migration plan, Passenger restart, authenticated Bridge health/readiness and Product #15 public Product-owned WebP/Hero verification. Bash syntax, diff-check and command-contract scan PASS. Next: commit/push runner, execute it from the exact GitHub target, then finish Product #63 selector/cart/strict-ACK acceptance.

## 2026-09-13 - A2G one-Product acceptance: Bridge public-media boundary fix LOCAL_TESTED

Status: `GITHUB_UPDATED / PRODUCTION DEPLOY NEXT / BULK STILL BLOCKED`.

Real Product #63 / Site Product #15 is already published with Product-owned gallery WebPs under `store/products/gallery/`; direct public HTTP verification returns 200 image/webp for both files. The remaining 404 was isolated to the unified Bridge serializer, which exposed private ImportedPrintAsset working-media URLs under `store/imported-models/` even though the public Product copies were healthy.

The Local fix preserves ImportedPrintAssetImage row IDs for Desktop selection identity but resolves each returned media URL through the matching ProductImage filename, then Product main image, then a safe HTTP(S) remote fallback. Product and Hero Bridge payloads must never expose imported working-media as public URLs. No model, migration, pricing, inventory or Product data contract changed.

Local fix commit `d830a9af05d768f9b81568a0665a74f59e864a34` is pushed and live GitHub matches exactly. Verification before commit: 31 focused Bridge/Hero/Admin tests PASS; Python compile PASS; Django check PASS with known warnings; `makemigrations --check --dry-run` reports no changes; migration plan empty; `git diff --check` PASS. Rollback branch `backup/pre-err49-125-bridge-public-media-20260913` points to `282d67e43dc5765b6089cf1cdbcb00296798b7ba`. Next: guarded no-migration deploy from GitHub, verify Bridge Product #15 returns only Product-owned 200 WebPs, then finish guided selector/cart/strict-ACK acceptance before bounded bulk.
## 2026-09-13 - Phase50.A.2H Storefront showcase Local gate PASS

Status: `A2H LOCAL_TESTED / GITHUB COMMIT+PUSH NEXT / PRODUCTION STILL d7cf71d`.

Canonical branch remains `agent/phase49-3i18-operator-bulk-ai-rebuild`. A2H started from exact Local/live-GitHub `b7fe0e5d8ea8cf8b7df0ad6b11953b92d8a98c5f`; rollback branch `backup/pre-phase50-a2h-storefront-showcase-polish-20260913` points to that baseline. Last verified Production remains `d7cf71dceca95e191a118336c7004683083278ee` and is not claimed to contain A2H yet.

A2H is presentation-only: professional Hero product staging, clearer Variant-price hierarchy, and a collapsed accessible first-visit theme chooser. ProductVariant/API/cart/price/stock/weight/time authority is unchanged. Local tests PASS: Django check, no migration drift, Node 8/8, guided Playwright desktop/tablet/mobile, JS parse, diff-check, and real Home browser QA at 1440/1024/390. Theme toggle ARIA/click/Escape and Persian text encoding PASS.

Local Home QA exposed stale Local SQLite migrations, not a source defect. Before any Local DB write, `D:\projects\3DPrintHub\db.sqlite3` was checksum-backed up at `D:\projects\3dprinthub-backups\phase50-a2h-local-django-20260913-122930`; source/backup SHA256 both `94C1C59ABDA7215BBD4565BA1FC0D1E57C5E821A7E88E063C77806365C3DB22E`. Existing Website 0024 + Store 0041/0042 were then applied locally and the post-plan is empty. Production DB was untouched.

Known unrelated visual debt: older desktop/tablet Home sections still create document-wide horizontal overflow; A2H Hero title/caption themselves remain in viewport and separate from media. Exact next task: create/test A2H no-migration deploy runner, commit/push, verify actual Host state through reverse tunnel, deploy only from GitHub, verify Production, then publish exactly one controlled real Product.

## 2026-09-13 - Reverse tunnel E2E verified + Phase50.A.2G Production verified

Status: `REVERSE_TUNNEL_E2E_VERIFIED / PHASE50.A.2G PRODUCTION_VERIFIED / ONE CONTROLLED PRODUCT ACCEPTANCE NEXT`.

Canonical branch is `agent/phase49-3i18-operator-bulk-ai-rebuild`. Local, live GitHub and authenticated Production Host identity were verified at `d7cf71dceca95e191a118336c7004683083278ee`; both Windows and Host worktrees were clean. Production identity through the authenticated reverse bridge is `sfkilvrs@nphost4.parsblog.com`, cwd `/home/sfkilvrs/3dprinthub`, with the canonical origin.

The Asal-pattern shared-host transport is now E2E proven: Host `89.39.208.237` opens outbound SSH/443 to Windows public endpoint `37.255.236.184:443`; Windows OpenSSH accepted the dedicated `PrintHubTunnel` ED25519 public key; `127.0.0.1:22024` is listening and forwards to Host loopback bridge `127.0.0.1:22224`. Authenticated bridge health reports version 1.0.0. Bridge PID `2086137` and tunnel PID `2179441` were both alive at verification. Secrets remain outside Git/chat.

Repository read-only Production audit PASSed on exact Host/GitHub `d7cf71d...`: Python 3.12.13, Django 6.0.7, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, clean worktree, no model drift, Store 0036-0042 + Website 0024 applied, migration plan empty, receiver schema/storage writable, 13 active Materials, 5 active PrintQualities and mysqldump available. In-process publish readiness is `ready=True`, `blockers=[]`. Public Home, Store, guided JS and CSS are HTTP 200; authenticated public Bridge health is HTTP 200/status ok; public publish-readiness is HTTP 200/ready true/no blockers; live JS/CSS contain the A2G markers. Known warnings remain CKEditor4 support/security debt and `store.W026` in-memory channel layer.

Tunnel onboarding performed no migration, database write, Product/media mutation, collectstatic or Passenger restart. The Git-only ops/docs promotion had verified rollback bundle evidence at `/home/sfkilvrs/3dprinthub-deploy-backups/20260913-094206-reverse-tunnel-onboarding`. Phase50.A.2G is therefore `PRODUCTION_VERIFIED`, not `ACCEPTED`.

Exact next task: create a fresh checksum backup of the canonical Windows Catalog SQLite, select exactly one factually ready Product with current finalized SEO WebPs and valid Profile/Variants/pricing, publish only through the existing Catalog Center Batch 8.5 -> FTPS -> authenticated Bridge path, then verify strict ACK, Product/Profile/Variant identity, public WebP media/Product page, guided selector/cart and Local Published transition. Only after that one-Product gate PASSes may bounded multi-product publication begin.

## 2026-09-13 - Reverse tunnel transport based on Asal proven pattern

Status: `GITHUB_UPDATED / WINDOWS_SIDE_READY / HOST_SOURCE=a320a0d / HOST E2E ONBOARDING NEXT`.

The Asal repository operations standard was inspected from branch `ops/reverse-tunnel-remote-management-20260912` at commit `7948a7c`. 3DPrintHub now carries the same byte-identical authenticated loopback bridge/operator scripts with its own project profile. Pre-change Local/GitHub head was `a320a0d346e4be573504978b23d197dc08f8bc2c`; rollback branch is `backup/pre-reverse-tunnel-remote-management-20260912`.

Windows transport preparation is complete: OpenSSH service is running; dedicated non-admin `PrintHubTunnel` exists; password auth/TTY/agent forwarding are disabled by Match policy; only remote forwarding to `127.0.0.1:22024` is permitted; dedicated firewall rule `ChatGPT-ReverseTunnel-3DPrintHub` allows TCP/22 only from declared Host source `89.39.208.237/32` to LAN target `192.168.0.23`; public endpoint remains `37.255.236.184:443/tcp`. Port 22024 is correctly not listening until the Host reverse connection exists.

Shared-host design: Host runs repository `reverse_host_bridge.py` only on `127.0.0.1:22224` using the verified Production Python and a 64-hex token outside Git. Host then opens outbound SSH/443 to the Windows tunnel account with `-R 127.0.0.1:22024:127.0.0.1:22224`. The bridge is transport only and does not bypass GitHub-first deploy, backup, migration, rollback or Production verification rules.

Local operator script parity with Asal: three SHA256 hashes match exactly; Python compile PASS; Git Bash syntax PASS; Windows PowerShell parser PASS. No DB, migration, application dependency, Product data or Production runtime mutation was performed by this operations preparation.

GitHub operations implementation is committed/pushed at `180fe16c0e296156ef38ffc00a042c329318ff7c`. Exact next: ff-only merge the approved operations/docs target from verified Host source `a320a0d...` -> bootstrap protected Host token/key + loopback bridge -> install only the generated public key into Windows authorized_keys -> establish outbound reverse SSH -> require authenticated health + whoami/hostname/pwd/branch/HEAD/worktree identity proof before any remote Host action. If TCP/443 fails, inspect current MikroTik/PBR return path for `89.39.208.237/32`; do not copy Asal's old Host route blindly.
## 2026-09-12 - Phase50.A.2G publish-ready media + order wizard LOCAL TESTED

Status: `GITHUB_UPDATED / CANONICAL WINDOWS GATE PASS / QT LAUNCHED / HOST DEPLOY NEXT`. Production remains on verified A2F SHA `7d0b3df03c3657106ebaf86d5f9123ba262495a5`.

The Local delta hardens Windows Product publication so Ready/Batch requires current finalized SEO WebP media with complete metadata, current signature, valid WebP payload and matching SHA256. Batch 8.5 sends the exact finalized filename/bytes. The real Django importer refreshes an existing explicit media mapping only when bytes differ, skips identical FileField saves to preserve idempotence, and propagates manifest desktop_product_id before canonical Profile sync.

The customer configurator adds professional four-step progress/guidance, keyboard/touch behavior and desktop/tablet/mobile responsive treatment while preserving native-select fallback and server-authoritative ProductVariant pricing/stock/facts.

Verification: Catalog publish/media 10/10 PASS; Django import+Filament/Profile 16/16 PASS; Node 8/8 PASS; Playwright responsive suite PASS; Python compile PASS; Django check PASS with known warning; migration drift none; diff check PASS. A2G Host runner bash syntax, no-migrate contract and exact baseline-to-target allowlist PASS. No Production mutation.

Exact next: no-migration A2G deploy from `7d0b3df...` to tested runtime `e76e555...` -> Production verification -> one controlled real Product Windows-to-Production acceptance before bulk.

## 2026-09-12 — Phase50.A.2F PRODUCTION VERIFIED

Status: `PRODUCTION_VERIFIED`.

Production deployment completed successfully from recovered baseline `e12fdaf281f7e08013e54c7cf936f8275127ab2b` to exact GitHub commit `7d0b3df03c3657106ebaf86d5f9123ba262495a5` using `scripts/host/phase50_a2f_storefront_production_deploy.sh`.

Verified Host evidence: MySQL `sfkilvrs_EmiAdmin_3dprinthub`; required Store 0036–0042 + Website 0024 migrations present; migration plan empty before and after promotion; publish-readiness ready=true with no blockers; verified source/.env/static backup at `/home/sfkilvrs/3dprinthub-deploy-backups/20260912-182234-phase50-a2f-storefront`; ff-only Git promotion; collectstatic; Passenger restart; Home/Store/Bridge health/readiness/new JS/new CSS all HTTP 200; final Host worktree clean.

Guided customer ordering is now live on Production: size → color → compatible material → print quality → canonical ProductVariant → server-authoritative price/stock/weight/time → cart. Native Variant select remains fallback.

Next exact acceptance: one controlled Product publish from Windows Catalog Center to the now-ready receiver, verify Product/Profile/Variant/images/public Store/strict ACK, then enable bounded multi-product publish. In parallel continue Phase50 finance/payment/admin work after this Product-publish acceptance.
## 2026-09-12 ? ERR-49-116 cPanel shell-exit behavior identified

The A2F failure did not indicate a network drop. Directly enabling `set -Eeuo pipefail` in the parent cPanel interactive shell caused the shell itself to exit when the guarded child deploy returned nonzero. Future Host bootstrap blocks isolate strict mode in a subshell so fail-closed deployment errors leave the operator Terminal connected. ERR-49-115 allowlist fix is pushed; Production remains on the unchanged recovered baseline pending safe retry.

## 2026-09-12 ? A2F first Production attempt stopped safely at reviewed-delta guard

Status: `PRODUCTION UNCHANGED / ERR-49-115 FIX LOCAL-TESTED / COMMIT+PUSH NEXT`.

The first cPanel A2F attempt reached the exact target-delta inspection and stopped with `unexpected_target_delta:PROJECT_CONTEXT.md`. This is a deploy-runner allowlist omission, not a terminal/network disconnect. The stop occurred before source promotion and before any database action; recovered Production baseline remains `e12fdaf281f7e08013e54c7cf936f8275127ab2b`. The fix is narrowly scoped to accepting root `PROJECT_CONTEXT.md` while preserving fail-closed behavior for every other unexpected target path.

## 2026-09-12 — Production recovery live-verified + Phase50.A.2F deploy gate ready

Status: `PRODUCTION 3I.53G VERIFIED COMPLETE / LOCAL+GITHUB 2F PASS / NO-MIGRATION DEPLOY RUNNER LOCAL-TESTED / COMMIT+PUSH NEXT`.

Repository: `farazha2203/3dprinthub`; branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`. Local and live GitHub were reverified clean at `38458ceee351add5db4bb4e84c5f1980e86bd5b5`; the canonical Windows gate then passed on that exact SHA with 139 + 34 + 68 tests, Playwright Chromium smoke, Qt/Legacy verify and a checksum-identical Catalog SQLite backup.

Production was re-audited from the live system rather than trusting the stale 2026-09-02 documentation. Explicit FTPS to the cPanel account succeeded over TLS. Production Git metadata shows branch `agent/phase49-3i18-operator-bulk-ai-rebuild` at `e12fdaf281f7e08013e54c7cf936f8275127ab2b`. The Host copy of corrected Store migration 0039 and `phase49_3i53_partial_0039_resume.sh` is byte-identical to Repository source. A 53G current-partial backup exists at `/home/sfkilvrs/3dprinthub-deploy-backups/20260910-131314-phase49-3i53g-partial`, and Passenger restart evidence is dated 2026-09-10 13:13:48.

The authenticated live Bridge proves recovery completion: health HTTP 200/status ok; publish-readiness HTTP 200 with `ready=true`, `blockers=[]`, MySQL vendor, 13 active Materials and 5 active PrintQualities. Store migrations 0036–0042 and Website 0024 are all reported applied, and all required receiver tables/columns are present. Therefore the old “partial 0039 recovery still pending” sections below are historical and must not be used as the current execution state.

Phase50.A.2F introduces no migration or dependency. Repository runner `scripts/host/phase50_a2f_storefront_production_deploy.sh` now guards exact Production baseline `e12fdaf...`, clean worktree, live GitHub target/FETCH_HEAD, empty migration plan and ready receiver; creates verified source/environment/static backups; permits only the reviewed 2F/docs/test/deploy-runner delta; performs ff-only deploy, collectstatic, Passenger restart, collected-static hash verification and public/Bridge/static HTTP verification. It contains no `manage.py migrate` command.

Exact next: review diff → rerun focused Storefront + deploy-runner syntax/contract gates → commit/push → verify remote SHA → execute the no-migration runner from cPanel shell only after its clean-host guard passes → Production browser/Product configurator verification → update docs with deployed SHA and backup path.

## 2026-09-12 — Phase50.A.2F guided Storefront configurator Local PASS

Status: `LOCAL DIRTY DELTA INSPECTED / GUIDED CONFIGURATOR AUTOMATED GATES PASS / COMMIT+PUSH NEXT / PRODUCTION 3I.53G RECOVERY STILL BLOCKING GENERIC DEPLOY`.

Repository: `farazha2203/3dprinthub`
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`
Verified pre-commit Local/remote HEAD: `e12fdaf281f7e08013e54c7cf936f8275127ab2b`.

The recovered Local worktree contained an intentional unfinished Storefront configurator delta rather than disposable changes. It progressively enhances the canonical Variant selector into size → color → compatible material → print quality, preserves the native selector as fallback, resolves only real orderable ProductVariants, and delegates final cart/price handoff to the mature Store listener.

Verification on the actual Windows checkout: Node guided state 8/8 PASS; focused Django Profile/Filament tests 15/15 PASS; isolated Playwright browser regression PASS on desktop/mobile/cart/fallback/stock/ambiguity/>100 Variant batching; Django check PASS with the known CKEditor warning; migration drift = none. No Local Django migration was applied by this work.

Parallel Windows Catalog Center remains at the repository 49.3I.52G contract until the canonical clean-head Local gate is rerun after this Storefront delta is committed. Production must not receive a generic pull: the last documented Host state is the 3I.53G partial MySQL 0039 recovery boundary and must be freshly read-only verified before any Host mutation.

Exact next: commit/push this tested 2F delta → verify remote SHA → run clean-head Windows Local gate → read-only Host reality audit → only then choose the guarded 3I.53G recovery/deploy path.
## 2026-09-02 — Phase49.3I.53G MySQL 0039 partial-migration recovery ready

Status: `PRODUCTION SOURCE=5f6c13ab / DB PARTIALLY MIGRATED / RECOVERY IMPLEMENTED + REAL MYSQL PROBE PASS / HOST RECOVERY NEXT`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Production source HEAD from owner evidence: `5f6c13ab879558cb66db3e316e0522c5e5783ae0`.  
Exact tested recovery code: `66e940e6e659f86e3783d78d091b3ff00acbf5aa`.  
Pre-fix rollback branch: `backup/pre-phase49-3i53g-mysql-partial-0039-recovery-20260902` → `5f6c13ab879558cb66db3e316e0522c5e5783ae0`.

### Production evidence from owner
Phase49.3I.53F successfully:
- reverified the original pre-migration rollback set;
- fast-forwarded source to `5f6c13ab...`;
- proved Django can boot before httpx;
- installed and verified `httpx==0.28.1`;
- verified DB was still pre-migration;
- created and verified fresh pre-migration MySQL backup:
  `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-212529-phase49-3i53-resume/database-before-3i53.sql.gz`;
- required the exact seven-migration plan.

Migration execution then produced:
- `website.0024_phase49_3i51_material_catalog_description` → OK;
- `store.0037_phase50_professional_commerce_policy` → OK;
- `store.0038_phase50_profile_matrix` → OK;
- `store.0039_phase50_filament_offer_pricing` → STOPPED with MySQL 1060 duplicate column `support_weight_grams`.

Because the failure occurred inside 0039:
- 0039 is not recorded as applied;
- 0040–0042 are not applied;
- collectstatic was not run;
- Passenger was not restarted;
- final public/Bridge readiness verification did not run.

### Root cause
Repository history proves `ProductVariant.support_weight_grams` was already created by `store.0033_phase49_3f_pricing_intelligence`. Migration 0039 incorrectly attempted a second `AddField` for the same database column.

This corrects the incomplete historical wording in ERR-50-016: 0039 was the intended later metadata contract, but it was not the original database-column creator; 0033 had already created the physical ProductVariant column.

On MySQL, DDL operations inside a migration are not reliably rolled back as one transaction. The 0039 operations preceding the duplicate-column failure may therefore remain physically present even though 0039 is not recorded. Recovery must inspect the exact schema before continuing.

### Recovery implementation
`store/migrations/0039_phase50_filament_offer_pricing.py` now:
- uses `AddFieldIfMissing` for the genuinely new 0039 columns so a persisted prefix from a failed MySQL run is safely recognized;
- changes ProductVariant `support_weight_grams` to `AlterField`, preserving state/metadata without trying to create the already-existing 0033 column again;
- keeps StoreOrderItem support/brand/manufacturer fields as idempotent adds.

Dedicated Host runner:
`scripts/host/phase49_3i53_partial_0039_resume.sh`.

Before any new DB mutation it:
1. requires current Host source exactly `5f6c13ab...` and clean worktree;
2. re-verifies both valid pre-migration backups;
3. verifies migration recorder is exactly the observed partial state;
4. introspects the 0039 schema shape and stops if it differs from the observed failure boundary;
5. creates a third fresh MySQL backup of the CURRENT PARTIAL state;
6. verifies live GitHub target + fast-forward ancestry + corrected 0039 contract;
7. ff-only applies source fix;
8. requires exact remaining plan 0039–0042;
9. migrates, verifies receiver readiness, collectstatic, Passenger restart, public Store and authenticated Bridge/readiness HTTP.

### Verification
- migration/recovery implementation commit: `bec98fc5a5e40ed534364cc3eb1047759c2a3cdc`;
- Variant/Profile CI `33664796042` PASS on the same migration implementation;
- final Product Admin workflow `33666085743` PASS:
  - main Product Admin job PASS;
  - 56 focused/site tests PASS;
  - SQLite migration through Store 0042 PASS;
  - real MySQL focused `AddFieldIfMissing` probe PASS:
    - `MYSQL_ADDFIELD_EXISTING_COLUMN_SKIP=PASS`;
    - `MYSQL_ADDFIELD_MISSING_COLUMN_ADD=PASS`;
    - `MYSQL_ADDFIELD_PROBE=PASS`;
    - `PHASE49_3I53G_REAL_MYSQL_ADDFIELD_PROBE=PASS`;
- final Single Active AI `33666085841` PASS.

### CI investigation notes
Two broad from-zero MySQL attempts crossed unrelated historical schema incompatibilities before reaching 0039:
- third-party `sb_admin_audit.0001` indexed TEXT/BLOB;
- old `store.0009` key length > MySQL 3072 bytes.
Those are not the current Production state and were not used as evidence for 0039. The test strategy was narrowed to a real MySQL probe of the exact custom AddField operation.
The first focused probe also had two harness-only issues (numeric migration module import syntax, then script-root import path); both conditions were changed and the final real MySQL probe passed.

### Exact next task
Do NOT rerun the 53F resume command. Run the 53G partial-0039 recovery runner from the current Host source `5f6c13ab...`. If its read-only schema forensics does not exactly match the expected failure boundary, it will stop before mutation and the output must be reviewed. If it passes, it creates a fresh partial-state DB backup before applying the corrected 0039–0042 chain.

## 2026-09-02 — Phase49.3I.53F Production source is promoted; DB migration paused on missing Host dependency

Status: `SOURCE DEPLOYED TO b372 / DB MIGRATIONS NOT RUN / COLLECTSTATIC NOT RUN / PASSENGER NOT RESTARTED / RECOVERY FIX CI PASS / RESUME NEXT`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Current Production source HEAD from owner evidence: `b372586ab60234ec3faf3ce0624e07766db6ecce`.  
Production DB remains pre-migration: Store 0036 + Website 0023 applied; Store 0037–0042 + Website 0024 still pending.  
Verified pre-migration rollback backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20260902-211013-phase49-3i53`.

### Owner deploy evidence
The third deploy attempt successfully:
- verified clean Host baseline `198fa8e...`;
- fetched target `b372586a...`;
- verified exact seven-file migration delta;
- verified MySQL/database baseline;
- created source bundle;
- created a real gzip MySQL backup;
- passed `gzip -t`;
- passed SHA256 checks for source bundle, database, .env and pending import tar;
- printed `PREDEPLOY_BACKUP_VERIFIED=YES`;
- fast-forwarded Production source to `b372586a...`.

It then stopped immediately at the first post-merge Django check with:
`ModuleNotFoundError: No module named 'httpx'`.

Therefore:
- source promotion HAS happened;
- database migrations have NOT happened;
- collectstatic has NOT happened;
- Passenger restart has NOT happened.

### Root cause
`requirements.txt` gained the exact new Production dependency `httpx==0.28.1`, but the original deploy runner did not reconcile target Python dependencies before executing target Django code. In addition, Site AI modules eagerly imported desktop provider transport during Django startup, so a missing optional AI transport dependency could block the entire Site startup path.

### Recovery implemented
- `ai.model_policy` now keeps provider transport lazy;
- `ai.product_content` now imports `AIContentService` only when an operator explicitly runs AI Generate;
- mature `ai.model_policy.AIProviderClient` patch seam is preserved through a lazy compatibility constructor;
- new regression proves `django.setup()` succeeds while `httpx` is deliberately unavailable;
- main deploy runner now installs/verifies exact target `httpx==0.28.1` after verified rollback backup and before target source execution;
- new `scripts/host/phase49_3i53_postmerge_resume.sh` safely resumes from the already-promoted `b372586a...` source state;
- resume runner re-verifies the existing valid rollback backup, fast-forwards only to the current GitHub target, proves boot safety before installing httpx, installs exact dependency + `pip check`, verifies DB is still pre-migration, creates a fresh pre-migration MySQL backup, requires the exact seven-migration plan, then migrates/collects static/restarts/verifies public + Bridge readiness.

### Verification
- first 53F Product Admin run `33663092964` failed because a mature test patched `ai.model_policy.AIProviderClient`, a compatibility symbol removed by the first lazy-import refactor;
- the failed condition was changed: the patch seam is restored as a lazy constructor, without restoring eager transport import;
- final Product Admin / Host recovery CI `33663316332` PASS;
- final Single Active AI `33663316324` PASS;
- recovery code checkpoint `ccd1b98997a8dd0c8389ccbe2b6c78b83dd7f176`.

### Safety / rollback
- verified source bundle still represents predeploy `198fa8e...`;
- verified MySQL dump from 21:10 remains valid pre-migration rollback evidence;
- GitHub rollback branch `rollback/phase49-3i53-predeploy-host-198fa8e-20260902` remains available;
- current-source rollback branch `rollback/phase49-3i53-postmerge-b372-before-deps-20260902` records the exact source state at which deployment paused;
- no automatic reverse migration is required because no new migration has run yet.

### Exact next task
Run the repository post-merge resume runner from current Host HEAD `b372586a...`. Do not rerun the old deploy runner, because its required starting baseline is no longer true. The resume must reach: rollback reverified → Django boot-safe without httpx → exact httpx install → fresh MySQL backup verified → exact migration plan → migrate → receiver readiness → collectstatic → Passenger restart → public/Bridge verification.

## 2026-09-02 — Phase49.3I.53E extracted backup helper project-root binding

Status: `GITHUB_UPDATED / BACKUP HELPER FIX CI PASS / PRODUCTION STILL AT VERIFIED BASELINE / DEPLOY RETRY NEXT`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Verified Host baseline remains `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.  
Current fix checkpoint: `2016b84ee1b053e792ceb44ede516b3d7a2dea7e`.

### Owner deploy attempt evidence
The corrected gzip helper was extracted from GitHub into the timestamped backup directory and executed from there. It failed before backup verification with:
`ModuleNotFoundError: No module named 'config'`.

The runner had not printed `PREDEPLOY_BACKUP_VERIFIED=YES`, therefore it had not ff-merged source, run migrations, collectstatic, or restarted Passenger. Production remains at the verified baseline.

### Root cause
Python sets `sys.path[0]` to the directory containing the executed script. Because the helper is intentionally copied into `/home/sfkilvrs/3dprinthub-deploy-backups/<timestamp>/`, the Production project root was not importable as `config` even though the shell working directory was the correct repository.

### Fix
- helper now requires `PHASE49_PROJECT_ROOT`;
- verifies `manage.py` and `config/__init__.py`;
- inserts the verified project root at `sys.path[0]` before importing Django;
- deploy runner passes `PHASE49_PROJECT_ROOT="$ROOT"` explicitly;
- self-test now covers project-root resolution/sys.path binding in addition to gzip round-trip.

### Verification
- Product Admin / deploy-helper CI `33661199115` PASS;
- Single Active AI `33661199159` PASS;
- `config/__init__.py` verified present at the approved target.

### Backup safety
The failed `20260902-204716-phase49-3i53` directory is evidence only; its MySQL backup did not complete and must not be used as restore evidence. The retry must create a new timestamped backup root and must reach `DATABASE_BACKUP_GZIP=VALID` and `PREDEPLOY_BACKUP_VERIFIED=YES` before source promotion.

### Exact next task
Retry the repository deploy runner from Host baseline `198fa8e...` against the current live GitHub target. Do not repeat the previous target/runner unchanged. Stop on any new error and preserve full output.

## 2026-09-02 — Phase49.3I.53D MySQL backup gzip boundary fixed before Production promotion

Status: `GITHUB_UPDATED / BACKUP FIX CI PASS / PRODUCTION STILL AT VERIFIED BASELINE / DEPLOY RETRY NEXT`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Verified Host baseline remains `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.  
Current backup/deploy fix checkpoint: `3b6254bf7700bb26b4af63d21e31e56e7700877c`.

### Owner deploy attempt evidence
The first 3I.53C Production runner correctly passed repository/branch/HEAD/live-target/fast-forward/migration-delta/MySQL-state/Django checks and created the source bundle. It then created:
`/home/sfkilvrs/3dprinthub-deploy-backups/20260902-203857-phase49-3i53/database-before-3i53.sql.gz`
with size 17,469,650 bytes, but `gzip -t` reported `not in gzip format`.

The runner stopped immediately at this backup-verification boundary. It did **not** print `PREDEPLOY_BACKUP_VERIFIED=YES`, did **not** ff-merge source, did **not** migrate, did **not** collectstatic and did **not** restart Passenger. Production therefore remains at the verified baseline.

### Root cause and fix
Passing a Python `gzip.GzipFile` object directly as `subprocess.run(..., stdout=target)` is unsafe: subprocess uses the underlying file descriptor and writes raw mysqldump bytes directly to the file, bypassing Python gzip encoding. The file had a `.gz` suffix without an actual gzip stream.

The deploy runner now extracts a repository-owned helper `scripts/host/phase49_3i53_mysql_backup.py` from the exact fetched target. The helper:
- starts mysqldump with `stdout=PIPE`;
- streams stdout through Python's gzip encoder with `shutil.copyfileobj`;
- redirects stderr to a private temporary file so pipe buffering cannot deadlock;
- fails closed on mysqldump error;
- verifies gzip magic and mysqldump payload signature before returning success;
- the shell runner still performs full `gzip -t` and SHA256 verification before source promotion.

### Verification
- intermediate self-test run `33659570675` failed because the synthetic 2MB fixture was embedded directly in one command-line argument and exceeded Linux argv size; this was a test-fixture error, not the Production backup algorithm;
- the failed condition was changed: the child now generates the fixture internally with a bounded command line;
- final Product Admin/backup-contract CI `33659707983` PASS;
- final Single Active AI `33659707957` PASS;
- helper self-test now proves gzip round-trip and mysqldump header validation.

### Backup safety
The failed 20260902-203857 backup directory is retained as evidence and its `database-before-3i53.sql.gz` must **not** be used as a MySQL restore artifact because it is not gzip. A retry creates a fresh timestamped backup root and must reach `PREDEPLOY_BACKUP_VERIFIED=YES` before any merge/migration.

### Exact next task
Re-run the current repository deploy runner from the live GitHub target while Host HEAD is still `198fa8e...` and worktree is clean. Do not reuse the old failed backup directory. Stop on any new failure; if successful, require final authenticated receiver readiness and then publish exactly one Product end-to-end before bulk publishing.

## 2026-09-02 — Phase49.3I.53C Production receiver deploy prepared after clean Host audit

Status: `GITHUB_UPDATED / HOST READ-ONLY AUDIT PASS / BACKUP+DEPLOY RUNNER CI PASS / PRODUCTION DEPLOY NEXT`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Deploy-runner code checkpoint: `5c5f087ae26e78c106984cf3c92e9b322537f203`.  
Verified current Host baseline: `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.  
Rollback GitHub branch: `rollback/phase49-3i53-predeploy-host-198fa8e-20260902` → `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.

### Host audit accepted
Owner audit completed with:
- tracked Production worktree/index CLEAN after preserving old `ls-output.txt` outside the repo;
- Host HEAD `198fa8e...` is an ancestor of the approved GitHub branch;
- Production Python `3.12.13`, Django `6.0.7`;
- MySQL vendor and exact DB `sfkilvrs_EmiAdmin_3dprinthub`;
- `manage.py check` with only known warnings;
- `makemigrations --check --dry-run`: no model drift;
- actual Production migration state: Store `0036` applied, Website `0023` applied;
- pending receiver chain: Store `0037..0042` plus Website `0024`;
- active Materials: 13; active PrintQualities: 5;
- effective writable paths: Static `/home/sfkilvrs/public_html/static`, Media `/home/sfkilvrs/3dprinthub/media`, Private Media `/home/sfkilvrs/3dprinthub/private_media`, pending imports `/home/sfkilvrs/3dprinthub/imports/desktop_catalog/pending`;
- Bridge token configured (length 64, value not printed);
- disk: 531G available / 37% used; inode usage 15%;
- `mysqldump 8.0.45` available.

The old-source `migrate --plan` reported no operations because that checked-out baseline contains only migrations through Store 0036/Website 0023. The deployment runner therefore validates the exact migration-file delta again after fetching the approved target and validates the exact Django MigrationExecutor plan after ff-only source promotion.

### Deploy runner
Repository runner: `scripts/host/phase49_3i53_production_deploy.sh`.

It fails closed unless:
- current Host HEAD is exactly `198fa8e...`;
- worktree is clean;
- live GitHub SHA equals the supplied target;
- target is a fast-forward descendant;
- migration-file delta is exactly Store 0037–0042 + Website 0024;
- baseline DB migration recorder is unchanged.

Before source promotion it creates and verifies:
- Git bundle source backup;
- private `.env` backup when present;
- pending-import tar backup when present;
- gzip MySQL dump using the effective Django DB credentials without printing the password;
- SHA256 manifest checks.

After backup verification it performs:
ff-only merge → Django check/model-drift gate → exact MigrationExecutor-plan gate → `migrate --noinput` → in-process publish-readiness check → `collectstatic --noinput` → Passenger restart → Django check → authenticated public Bridge health/readiness + home/store HTTP verification.

No automatic destructive rollback is attempted on a migration/runtime failure; the verified Git bundle/MySQL dump and rollback branch are preserved for diagnosis/controlled restore.

### Verification
- deploy-runner syntax/contract + Product Admin CI `33658713537` PASS;
- Single Active AI `33658713594` PASS.

### Known warnings
- CKEditor4 unsupported/security-debt warning remains known and is not new to this deploy;
- in-memory realtime channel-layer warning remains known; Redis is a separate architecture task;
- MySQL conditional unique-constraint warnings are known platform limitations.

### Exact next task
Execute the repository deploy runner from the live GitHub target. Do not manually run migrations or edit Production source. Preserve the full output. If it reaches `PHASE49_3I53C_PRODUCTION_DEPLOY=PASS`, then run one controlled Catalog Center Product publish and verify Product page + images + strict ACK before widening to bulk publish.

## 2026-09-02 — Phase49.3I.53B Host baseline correction before receiver audit

Status: `GITHUB_UPDATED / SITE CI PASS / AUDIT RUNNER FIX PASS / HOST FORENSICS PARTIAL / PRODUCTION NOT CHANGED BY THIS PHASE`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Current code checkpoint: `d0984e1f9e01d959c028d2714c4814b6556acd84`.  
Rollback: `backup/pre-phase49-3i53b-host-audit-baseline-fix-20260902` → `eb03396a926a0b99d22a880c17c8a39d55e684d4`.

### New Host evidence
Owner read-only Host output proved:
- root `/home/sfkilvrs/3dprinthub`;
- origin `https://github.com/farazha2203/3dprinthub.git`;
- branch `agent/phase49-3i18-operator-bulk-ai-rebuild`;
- actual Host HEAD `198fa8e41ea4f4d87eb287ba69c91076acc78d62`;
- tracked worktree unchanged and index unchanged;
- one untracked file `ls-output.txt`, 1,153,478 bytes / 20,891 lines, SHA256 `8e01c07fcdf242fdc9be7de5a3a9b86cd7f0244e37ace629bc22d10ac1bee738`, mtime 2026-08-27;
- system `python3` command is unavailable in the login shell.

GitHub ancestry verification proved `198fa8e...` is 23 commits ahead of the previously documented `c283864...` and remains an ancestor of the current target branch. Therefore the old documented Production HEAD was stale and must not be used for reset/rollback.

### Fix
The repository audit runner no longer hardcodes `c283864...`. It now requires the operator-verified current Production HEAD as its second argument and still requires the live GitHub target as its first argument. The runner continues to use the documented Production venv Python `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python`, not `python3`.

### Verification
- Phase50 Product Admin / audit contract run `33656829478` PASS;
- Single Active AI `33656829551` PASS;
- shell syntax and explicit two-argument baseline contract PASS.

### Exact next task
Use Production venv Python to inspect only metadata/secret markers of `ls-output.txt` without printing its contents. If safe, move the file reversibly to a Host evidence directory outside the repo and verify its SHA256 unchanged. Then run the updated repository-owned read-only audit with:
1. live GitHub target resolved by `git ls-remote`;
2. verified Host baseline `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.
Do not migrate/deploy until that audit output is reviewed.

## 2026-09-02 — Phase49.3I.53 Site publish receiver readiness + Host audit gate

Status: `GITHUB_UPDATED / SITE CI PASS / WINDOWS QT PASS / PORTABLE PASS / HOST READ-ONLY AUDIT NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact final code checkpoint: `62ce5c3393a888cc1a027e4ca6bbb88f189bc845`  
Pre-phase rollback: `backup/pre-phase49-3i53-site-publish-readiness-20260902` → `088379adb6e17d589c3e18a1a296a39ef7cf6aba`.  
Last verified Production application: `c283864290f9c989a9fcdf24ee8eef519560e917`.

### Requested delta
With Windows Product/Crawl recovery usable enough for the moment, move the active work to Site/Host so Catalog Center can publish Products safely to the real website.

### Implemented
- authenticated Bridge endpoint `/api/catalog-bridge/v1/publish-readiness/`;
- receiver readiness checks the live Django migration recorder, required schema columns, Bridge-token presence, pending import storage, media storage and active Material/PrintQuality prerequisites;
- Desktop bulk publish calls receiver readiness before revision guard, package build or FTP; blocked Host state cannot receive a batch;
- Settings Bridge test now reports Bridge health separately from receiver publish readiness;
- pre-deploy compatibility: if an older Site has Bridge health but no readiness endpoint yet, Settings reports receiver blocked instead of treating Bridge itself as disconnected;
- mature publish path after readiness remains unchanged: Ready Product → Batch v8.5 → FTP → authenticated Bridge import → canonical Product/Profile/Variant → public Store/media verification → ACK;
- no second Product database and no bypass around publish visibility/commerce gates;
- repository-owned Production read-only audit added at `scripts/host/phase49_3i53_production_readonly_audit.sh`;
- audit verifies exact root/repository/current HEAD/live GitHub target, clean worktree, Python/Django, MySQL vendor/name, Django check, migration drift/plan, effective storage paths, Bridge-token configured state without printing the secret, active Material/PrintQuality counts, schema evidence, disk/inodes and mysqldump availability;
- audit explicitly performs no fetch/merge/migrate/collectstatic/restart.

### Database truth
No new migration was introduced by 3I.53. Production is still last-verified only through Store `0035`; the receiver needs the already-reviewed chain `store.0036..0042` plus `website.0024` before readiness can become true. These migrations include additive fields/tables plus existing controlled data migrations in 0037/0041/0042, so a fresh verified MySQL backup remains mandatory before apply.

### Verification
- Site/Product Admin `33652584032` PASS, including new receiver endpoint tests and full migration apply in isolated CI;
- Variant/Profile Matrix `33652583964` PASS;
- audit-script syntax/contract + Site suite `33652996666` PASS;
- final Single Active AI `33653229219` PASS;
- final Qt/full parity `33653229142` PASS;
- final Windows Portable `33653229400` PASS;
- Portable regression: 235 tests PASS;
- artifact `9855771656`;
- EXE SHA256 `a6bebd3c10a56aac1c65a58d5ffb1029382e98c7b0782a4b034a315e60c2f1ed`.

### Error resolved
ERR-49-104: the first 3I.53 Qt run correctly exposed that the historical Bridge-only fixture mocked Bridge health but not the newly added readiness request, causing a real 404. Runtime was hardened so old Site health remains distinguishable from missing readiness, and the fixture now mocks both intentional calls. Final Qt/Portable gates PASS.

### Safety
- Production source: untouched;
- Production MySQL: untouched;
- migrations on Host: not run;
- media/import storage: not modified;
- no secret printed or committed;
- no deploy will start until fresh Host read-only evidence is reviewed.

### Exact next task
Run the repository-owned read-only Host audit against the exact live GitHub target. Review actual Production HEAD, branch, worktree, MySQL DB, `showmigrations`, `migrate --plan`, storage, prerequisites, disk and mysqldump. Only after that evidence is clean: create fresh source/environment/MySQL backups, verify checksums/non-empty dump, then perform an ff-only GitHub deploy and only the audited migration chain.

## 2026-09-02 — Phase49.3I.52G adaptive acquisition recovery

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SINGLE ACTIVE AI PASS / WINDOWS PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested runtime: `bf1fafdb38233a23e13a5715ffac72f772412005`  
Rollback: `backup/pre-phase49-3i52g-adaptive-acquisition-observability-20260902` → `aa5ae5c9ff859b6fcd7630ef11b29254b7e2bcf3`.  
Catalog Center: `8.9.10` / build `2026.09.02.1`; Qt marker: `Phase49.3I.52G`.

Owner QA showed MakerWorld identities were discovered into Crawl but full Product recovery could still fail with no image. 52G now separates discovery from Product success, writes redacted per-method acquisition JSONL, validates meaningful Product data and real local-image evidence, tries distinct mature acquisition methods in order, promotes the successful method for later Products, and stops the selected batch after one Product exhausts all real methods instead of cascading failures.

Implemented methods: rich extractor, network capture, classic exact browser, public HTTP, attached Chrome; mature resilient image fallback is reused when page data exists but image acquisition leaves no local file. Invalid Product URL/source also triggers the circuit breaker. Existing operator Persian content, pricing, approval, publish state and mature Source Refresh behavior remain protected.

Verification:
- Qt/Crawl runtime CI `33644903042` PASS;
- dedicated Crawl/recovery suite 27 PASS;
- Single Active AI `33644902970` PASS;
- Windows Portable `33644902962` PASS;
- Portable regression 235 PASS;
- artifact `9852476786`;
- EXE SHA256 `f3e0bce9e5d3b40317b5fd37cff8a5fc6ff1d5a2cef6f5b1bf84dc6f6699c310`;
- EXE self-verify/browser smoke/hash gate PASS.

Errors fixed during implementation: ERR-49-102 restored accidentally removed Preview/refetch helpers; ERR-49-103 restored mature `qt46-legacy-*` identity and Source Refresh history after regression caught drift.

Safety: no Django/Catalog migration, no destructive media operation, no Host source change, no Production deploy, Production MySQL untouched.

Next: clean Local ff-only sync, canonical checksum-backed Local gate, then bounded foreground recovery of 2–5 previously failed MakerWorld rows and inspection of `logs\acquisition` only if a live failure remains.

## 2026-09-02 — Phase49.3I.52F bulk recovery for incomplete Crawl Products

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SINGLE ACTIVE AI PASS / WINDOWS PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested runtime: `cf73f841418aac2eec1b78e0dbd682ceb2d3fef5`  
Rollback: `backup/pre-phase49-3i52f-bulk-recover-incomplete-20260902` → `f35bd3e409c4293a756ddfe2fc9d4f7dcb968445`.  
Catalog Center: `8.9.10` / build `2026.09.02.1`; Qt shell marker: `Phase49.3I.52F`.

### Owner request
The permanent Crawl inventory must be actionable even when a row has no usable title, description or image. The operator must be able to select many rows (for example 100), choose a target image count such as 5 or 10, and run one recovery operation. Existing local/database evidence should be reused first; incomplete records should be re-read from the original Product URL without opening each Product manually.

### Mature behavior reviewed
The previous Tk application already had `bulk_refetch_selected()`: selected Products were re-read from their source, downloaded images were refreshed, and `merge_refetch()` preserved human/operator edits. 3I.52F extends that mature safety contract into Qt Crawl inventory instead of inventing a parallel recovery path.

### Implemented
- permanent Crawl inventory has `انتخاب ناقص‌ها`;
- loaded rows lacking a Product, meaningful title/description, or local image are selected in one action;
- permanent inventory has a dedicated image target selector: 5 / 10 / 20;
- permanent inventory has `بازیابی دیتا + عکس`;
- controls are split into selection row + data-action row to avoid the crowded toolbar;
- `بازیابی` status action was renamed `بازگردانی به صف` so it is not confused with Product data recovery;
- recovery reuses existing local files without network when Product data is already complete and local image count meets the requested target;
- incomplete existing Products are force-refetched through the safe source recovery merge, preserving operator Persian content, final price, approval and publish state;
- orphan Crawl identities whose ledger says already collected but whose Product row is missing can be explicitly recovered from the original Product URL;
- rejected/blocked Product safety remains enforced: blocked Products are not silently revived by source recovery;
- Product URL slug is used as a readable fallback title before full receive; owner example `2953550-japandi-small-key-tray` displays `japandi small key tray` instead of an opaque id-only card;
- recovery progress reports queue id, item index/total and child image/data progress;
- no model/STL file download is triggered by this action; scope is Product data + images.

### Verification
- `33637452385` — Qt full parity PASS;
- dedicated 3I.52 visual/recovery suite: 19 tests PASS;
- explicit PASS: URL-slug identity before full receive;
- explicit PASS: incomplete-row selection;
- explicit PASS: complete local Product skips network;
- explicit PASS: incomplete existing Product uses forced safe source refetch with selected 10-image target;
- explicit PASS: orphan terminal ledger can be explicitly recovered;
- `33637452588` — Single Active AI PASS;
- `33637452243` — Windows Portable PASS;
- Portable release regression: 227 tests PASS;
- artifact id `9849484898`;
- EXE SHA256 `f0150359fd36c7ead84599ccd0b799797ed48e85e4c6eac1d191abc3f0315a64`;
- EXE self-verify and browser smoke PASS.

### Errors resolved during implementation
- ERR-49-100: first portable regression exposed a missing `QMessageBox` import in the new test fixture; import was added before rerun.
- ERR-49-101: next regression proved the mocked `run_single` lifetime ended before the captured Worker executed; fixture scope was corrected before final rerun.
- neither failed condition was rerun unchanged.

### Safety
- no Django migration;
- no Catalog migration;
- no destructive media operation;
- no direct Production/Host change;
- Production MySQL untouched;
- explicit source recovery remains robots-aware and sequential, not an aggressive parallel crawler.

### Exact next task
1. owner closes the currently running Catalog Center;
2. clean ff-only Local sync to the live GitHub branch;
3. run canonical Local gate with dynamic live HEAD and relaunch;
4. sidebar must report `Phase49.3I.52F`;
5. in permanent Crawl inventory, filter/load the target rows and click `انتخاب ناقص‌ها`;
6. choose 5 or 10 images, click `بازیابی دیتا + عکس`;
7. verify external id `2953550` becomes a readable Product with source title/description and requested images without manually opening its URL;
8. verify a Product already complete with enough local images is reported as local reuse rather than downloaded again;
9. Production remains blocked until owner Local acceptance.

## 2026-09-02 — Phase49.3I.52E Crawl preview recovery + mature refetch-folder image parity

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SINGLE ACTIVE AI PASS / WINDOWS PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested runtime: `016e84ab98d2e5577633833cbc87cb96824dbbf0`  
Rollback: `backup/pre-phase49-3i52e-preview-legacy-variants-20260902` → `ef82abe775f88f6326c345b4e17c797471acbc27`.  
Catalog Center: `8.9.10` / build `2026.09.02.1`; Qt shell marker: `Phase49.3I.52E`.

### Owner QA evidence and clarified behavior
The owner screenshots show two different image states inside permanent Crawl inventory:
- rows such as external ids `2786975` and `2533481` already expose 5 local images;
- many recent rows are still `new` and show no Preview;
- several old/failed rows also have no visible image even though mature refetch flows may have written files to sibling refetch folders.

A `new` Crawl row is only discovered identity until full Product receive runs. It can still show a lightweight listing Preview, but that Preview depends on the listing DOM exposing a usable public image URL. Full local image count must only be claimed when real files exist.

### Additional root causes verified from mature source
The retained Tk runtime uses additional historical Product image folders:
- `<external_id>_refresh_latest`;
- `<external_id>_refetch_<timestamp>`;
- `<external_id>_bulk_refetch_<timestamp>`.

3I.52D only covered the exact `<external_id>` folder, so unlinked Crawl rows could still miss images stored in those mature sibling folders.

MakerWorld listing thumbnails can also be lazy-loaded through `srcset`, `picture/source srcset`, `data-src`, `data-original`, `data-lazy-src`, or CSS background-image. The Preview parser previously relied mainly on currentSrc/src/data-src and could therefore persist an empty candidate thumbnail even though the card was visibly imaged in the browser.

### Implemented
- read-only identity image lookup now includes exact Product folder plus mature `_refresh_latest`, `_refetch_*`, and `_bulk_refetch_*` siblings;
- newest refetch variants are evaluated first after exact/local_dir authority;
- no media file is moved, renamed, deleted or rewritten;
- queue selected-row Product lookup is source-code case-insensitive too;
- listing Preview extraction now preserves multiple lazy-image attributes and chooses a real HTTP image rather than stopping on data/blob placeholders;
- `srcset` selects the largest/right-most HTTP candidate;
- picture source and CSS background-image are supported;
- duplicate searches safely upsert the candidate Preview, so rerunning the same Search can backfill Preview images without duplicating Crawl identities;
- Qt shell marker is `Phase49.3I.52E`.

### Verification
- `33632062812` — Qt full parity PASS;
- dedicated 3I.52C/52D/52E suite: 15 tests PASS;
- explicit PASS: mature refetch variant folders without Product linkage;
- explicit PASS: lazy/srcset thumbnail recovery;
- explicit PASS: current `Phase49.3I.52E` shell marker;
- `33632062877` — Single Active AI PASS;
- `33632062880` — Windows Portable PASS;
- Portable release regression: 223 tests PASS;
- artifact id `9847317893`;
- EXE SHA256 `f9bcfc0770a38b0c8eabc9f2deab7c05b2c4d8b577fd25eb540ea9b65f7dc970`;
- EXE self-verify and browser smoke PASS.

### Error handled during implementation
A temporary edit to the raw JavaScript Preview string omitted its closing triple quote. The condition was corrected immediately before CI, not rerun unchanged. Final compile/full parity/portable all PASS. Recorded as ERR-49-099.

### Safety
- no Django migration;
- no Catalog migration;
- no DB repair required for display;
- no destructive media operation;
- Host/Production source and Production MySQL untouched.

### Exact next task
1. owner closes current `Phase49.3I.52C` app;
2. clean ff-only Local sync to current GitHub branch;
3. run canonical Local gate and relaunch; sidebar must report `Phase49.3I.52E`;
4. reopen permanent Crawl inventory and verify old refetch-backed rows now show their local thumbnail/count;
5. rerun the same bounded MakerWorld Search once so previously empty recent candidate Preview rows are backfilled from the improved lazy-image parser;
6. verify recent `new` rows show Preview when listing exposes one, while only actually downloaded rows show `N عکس دارد`;
7. if any exact external id still has no image after those two checks, inspect its DB identity + all matching on-disk folders read-only before any further code change.

## 2026-09-02 — Phase49.3I.52D Legacy downloaded-image path parity + Crawl numeric layout repair

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SINGLE ACTIVE AI PASS / WINDOWS PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested runtime checkpoint: `a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`  
Rollback: `backup/pre-phase49-3i52d-legacy-image-path-layout-20260902` → `28b51d2f95b272d3bf6311fb02f55a7a4fa808e4`.  
Catalog Center: `8.9.10` / build `2026.09.02.1`.

### Owner QA evidence
The owner screenshot of `Add Products / Crawl → Inventory` showed many MakerWorld rows with `Preview تصویر ندارد` even though older Catalog Center downloads already existed locally. The two numeric receive controls also rendered with RTL spin arrows/text colliding.

### Verified mature storage contract
The retained mature Tk runtime uses:
- persistent DB/data root: `D:\projects\3dprinthub-catalog-manager`;
- Product download directory: `D:\projects\3dprinthub-catalog-manager\collected\<source_code>\<external_id>\`;
- original images: `...\images\`;
- finalized SEO images when present: `...\seo_images\`.

The old installed application/source target `D:\projects\3dprinthub_catalog_center` is not the canonical active SQLite data root. It is retained only as a read-only compatibility fallback.

### Root cause
Qt Crawl inventory only asked the Product image resolver when a `discovered_urls` row had already resolved to a Product id. Old/stale Crawl rows without that linkage fell straight to the newer `discovery_previews` cache. Therefore a mature `collected/<source>/<external_id>/images` folder could contain real downloaded files while the card still reported no Preview. An additional compatibility gap made Product matching source-code case-sensitive.

The numeric QSpinBox controls inherited the application-wide RTL direction and generic padding, which put the Windows arrow subcontrol and digits into the same visual area.

### Implemented
- ImageCore now resolves the mature downloaded-image folder directly from the active Catalog SQLite parent + `collected/<source>/<external_id>`;
- it scans `seo_images` first and `images` second, read-only, with deduplication;
- the retained old `D:\projects\3dprinthub_catalog_center\collected` tree is accepted only as a secondary read-only fallback when it physically exists;
- Product local_dir remains first authority when available;
- Crawl inventory and current-search cards can now display/count real local downloaded images even before Product-id linkage is repaired;
- card text uses the requested `N عکس دارد` contract whenever real local files exist;
- single-item live review can display those local files even for an unlinked Crawl candidate;
- bounded Crawl→Product resolution is now case-insensitive for source_code, preserving old `MakerWorld` vs current `makerworld` rows;
- Product/business data is not rewritten by image-path discovery;
- `requested` and `image_limit` spinboxes are explicitly LTR, centered, width-bounded and padded away from Windows arrow buttons;
- Crawl control grid now has explicit horizontal/vertical spacing and balanced editable columns.

### Verification
Exact tested runtime: `a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`.
- `33628825851` — Phase49.3I.42C3 Qt6 Crawl + AI Runtime CI — PASS;
- dedicated 3I.52C/52D suite: 13 tests PASS, including:
  - mature collected folder visible without Product linkage;
  - legacy Product source-code case mismatch resolves;
  - numeric spinboxes are LTR/non-cramped;
- `33628825772` — Single Active AI — PASS;
- `33628825715` — Windows Portable — PASS;
- Portable release regression gate: 221 tests PASS;
- artifact id: `9846044486`;
- EXE SHA256: `c08aa1e9d12926203cb59c580aab6c606c2b0e259ad83df37aa3b3abec86c22a`;
- EXE self-verify and browser smoke PASS.

### Database / media / Production safety
- no Django migration;
- no Catalog migration;
- no Product/Crawl row rewrite is required to show legacy images;
- no local downloaded file is moved/deleted/renamed by this repair;
- compatibility discovery is read-only;
- Host and Production source are untouched;
- Production MySQL is untouched.

### Exact next task
1. owner closes the running Qt app;
2. clean ff-only Local sync to the live GitHub branch;
3. run the canonical Local gate and relaunch Qt;
4. verify the same Crawl Inventory rows now show the actual downloaded thumbnail and `N عکس دارد`;
5. verify a single candidate opens the local image strip;
6. verify `100` and `5` numeric controls no longer overlap their arrow buttons;
7. if a specific row still has no image, capture its external id and the UI will be checked against its exact `collected/<source>/<external_id>` folder and DB identity without destructive repair.

## 2026-09-02 — Phase49.3I.52C Crawl visual review + multi-select + safe Product recovery

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SINGLE ACTIVE AI PASS / WINDOWS PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Final tested runtime checkpoint: `f43c7aa464948832ba349543f94c94498490ab25`  
Pre-phase rollback: `backup/pre-phase49-3i52c-crawl-review-recovery-20260902` → `dfc883cc6ac68c49c589c0d5a6007d50a9a4719c`.  
Catalog Center: `8.9.10` / build `2026.09.02.1`.

### What changed
- current Crawl Search results are now a visual icon/card gallery, scoped to the active Search/Listing URL;
- each new Search clears the previous live-result cards before starting;
- Preview-first discovery shows Product title/thumbnail before full receive;
- stable discovery Preview cache is reused by Qt and persistent Crawl inventory;
- cards visibly report `Preview: 1 عکس`, `N عکس دارد` or the explicit no-preview state;
- rich receive emits per-Product image progress such as `عکس 3/5` and `عکس 5/5`;
- selected collected Product has a dedicated live image strip showing actual local images, total image count and locally displayable file count;
- dense receive/bulk controls were shortened to task labels (`شروع دریافت`, `موجودی Crawl`, `لینک پیش‌فرض`, `دریافت Product`, `افزودن انتخابی`, `حذف انتخابی`) while full explanations remain in tooltips;
- current Search and persistent Crawl gallery/table use explicit Qt MultiSelection with select-all/clear and selected-count feedback;
- selected candidates can be bulk-added/rejected; successful selected transfer returns Product ids and navigates to Products;
- already-collected identities stay mapped to their existing Product;
- persistent Crawl inventory is enriched with candidate title/thumbnail/status evidence;
- Product image/source stage exposes `دریافت داده و عکس بیشتر از لینک محصول`;
- safe recovery refreshes source-owned/source-derived data and images while preserving operator Persian title/description, final price, final-price flag, sale approval and publish decision;
- Crawl bulk actions are task-grouped with shorter operator labels rather than a dense row of long actions;
- the Qt sidebar/About phase marker no longer reports stale `Phase49.3I.48`; it reports `Phase49.3I.52C` so the owner can immediately verify the running shell is current.

### Verification
- `33625988684` — Phase49.3I.42C3 Qt6 Crawl + AI Runtime CI — PASS on final runtime `f43c7aa...`;
- dedicated 3I.52C regression covers visual Preview, image count, Search clearing/scoping, Qt MultiSelection, per-image progress, Product routing and safe source recovery;
- `33625988674` — Single Active AI — PASS;
- initial Portable `33624135587` failed because the new Qt regression imported PySide6 while that job installed only non-Qt requirements; recorded as ERR-49-097 and not rerun unchanged;
- CI dependency boundary was fixed at `b43880a763d00bfda52dc29c4bf080cb428b1230`; final visual/runtime shell checkpoint is `f43c7aa464948832ba349543f94c94498490ab25`;
- `33625988663` — Windows Portable — PASS;
- Portable release regression gate: 218 tests PASS;
- artifact `3DPrintHub-CatalogCenter-v8.9.10`, artifact id `9844889166`;
- EXE SHA256 `cd54431bd29bad76990c17eb818671e3f32c4d53a244cdc07132f5d93a532f4b`;
- EXE self-verify and browser smoke PASS.

### Database / media / Production
- no new Django migration in 3I.52C;
- no destructive Catalog schema/data operation;
- Preview cache is additive below the persistent Catalog data root;
- canonical Local Catalog SQLite remains `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3`;
- no Host source change;
- no Production MySQL write or migration;
- last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`;
- existing 3I.51 Site migration candidates remain pending until a later verified Host audit; nothing in 3I.52C claims they are applied.

### Documentation updated
- active Phase49.3I.52 document;
- CURRENT_STATE;
- ROADMAP;
- CHANGELOG;
- REQUESTS as REQ-49-089;
- ERRORS as ERR-49-097;
- PATHS;
- master roadmap and PROJECT_CONTEXT.

### Exact next task
1. close Catalog Center;
2. on Windows verify `D:\projects\3DPrintHub`, origin, active branch and clean worktree;
3. ff-only pull the latest `agent/phase49-3i18-operator-bulk-ai-rebuild`;
4. run root `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` version `49.3I.52.2` with the exact live GitHub head and `-LaunchApp`;
5. foreground QA one bounded MakerWorld Search: prior cards clear, Preview title/image appears, each Product shows 3/5→5/5 progress and final image count;
6. select multiple candidates, add them, verify automatic navigation to Products and visible Product identity;
7. verify persistent Crawl inventory remains visual/multi-selectable;
8. in Product image/source stage run `دریافت داده و عکس بیشتر از لینک محصول` and verify source images/data refresh while operator Persian content/final price/publish state remain unchanged;
9. only after owner Local acceptance may the normal Host read-only audit/backups begin; Production deploy remains blocked.

## 2026-09-02 — Phase49.3I.52 Site authoring + Shared Host AI + Bidirectional Product sync

Status: `GITHUB_UPDATED / WINDOWS QT CI PASS / SITE ADMIN-BRIDGE CI PASS / PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested source checkpoint: `6d19bed7659b9ca4cd54ff1ffd1323ec423bea6a`  
Site/Admin runtime checkpoint: `d6450ca2d9016bbdb75b37b7a31d20d8c2b6d111`  
3I.52B rollback: `backup/pre-phase49-3i52b-bidirectional-site-sync-20260902` → `48290db404739f07e322a700b6baa71d6b801871`.

Implemented:
- Django Admin is now a first-class fallback Product authoring surface when Catalog Center is unavailable, while reusing the canonical Product, ProductCatalogProfile and ProductVariant authority;
- manual Site Products receive the same canonical ProductCatalogProfile and existing pricing/Profile/Variant engine; no parallel commerce database was created;
- Host Product AI reuses the mature Structured/semantic-validated Catalog provider stack through root `ai/`, with Preview-before-Apply and an explicit content/SEO-only safety boundary;
- Host AI secrets are environment-only; Windows may keep using the mature OS Credential Store boundary;
- automatic Product-model policy rejects variable OpenRouter routers, probes exact Structured models for real Persian output, prefers verified free models and only then a bounded low-cost fallback;
- Bridge Product payload now includes source identity, category slug, pricing strategy, pricing inputs and technical summary, plus bounded offset pagination;
- Products page now has `↻ دریافت تغییرات سایت` and pulls newer Site revisions into Windows through the authenticated Bridge;
- clean Local Products accept a newer Site revision; Local Products with unpublished edits are never overwritten automatically and instead receive an explicit revision conflict;
- Site-only Products become non-publishable Local mirrors (`reference_only=1`) until linked to a real acquisition/source identity;
- republish now verifies the current Site Product revision before Batch packaging; mismatch or revision-check failure stops closed instead of overwriting newer Site Admin work;
- existing Batch 8.5 → FTP → Bridge → Store/public HTTP verification remains unchanged after the revision gate.

Verification:
- `33619876564` — final Phase49.3I.42C3 Qt6 full parity on `6d19bed...` — PASS, including dedicated 3I.52B Site→Windows pull, conflict protection and publish revision guard plus all mature acquisition/Filament/Profile/Stage/launcher regressions;
- `33619876411` — Windows Portable on `6d19bed...` — PASS;
- `33619876317` — Single Active AI on `6d19bed...` — PASS;
- `33619558467` — Product Admin/Bridge/migration CI on runtime-equivalent `d6450ca...` — PASS, including new 3I.52B Bridge serialization/pagination/pricing round-trip tests;
- `33619558562` — Phase50 Variant2/Profile Matrix on `d6450ca...` — PASS;
- delta `d6450ca... → 6d19bed...` is only the isolated Windows 3I.52B test fixture, so Site/Admin runtime source did not change after the passing Admin/Bridge gate.

Errors resolved:
- initial 3I.52B Qt test exposed missing `utc_now` import in the new Site→Local apply helper;
- the next run proved the runtime fix and isolated the remaining failure to tests invoking the real Bridge settings boundary without a CI token;
- the test fixture was corrected to provide an isolated Bridge settings object while the network Product list remained mocked;
- final Qt full parity then passed. Recorded as ERR-49-096.

Database / Production safety:
- 3I.52/3I.52B add no new Django migration and no destructive Catalog migration;
- existing 3I.51 additive migration candidates remain `website.0024` and `store.0042`;
- pricing fields used by this sync already belong to the existing Store migration chain, including `store.0033`;
- Production MySQL has NOT been changed;
- Host/Production source has NOT been changed;
- last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`;
- last verified Production Store migration evidence remains only through `store.0035`; no later migration is assumed.

Local acceptance:
- canonical runner: `RUN_PHASE49_3I42C_LOCAL_GATE.ps1`;
- runner version: `49.3I.52.1`;
- Windows PowerShell 5.1 ASCII/parser guard remains mandatory;
- the gate checksum-backs up `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3` before foreground QA.

Exact next task:
1. close Catalog Center;
2. verify Local repo/origin/branch/clean worktree and live GitHub head;
3. ff-only pull the final documentation head;
4. run the canonical 3I.52 Local gate with the exact final GitHub head and `-LaunchApp`;
5. foreground-QA Site Product pull, newer-clean revision acceptance, dirty-Local conflict protection and Site-only non-publishable mirror behavior together with the existing 3I.51 Product/Crawl/Profile/Filament checks;
6. only after owner Local acceptance start the read-only Host/MySQL/migration/disk/backup audit;
7. create and verify fresh source/environment/MySQL backups before any deploy or migration;
8. Production deploy remains blocked until those gates pass.

## 2026-09-02 — Phase49.3I.51 Windows + Site finalization

Status: `GITHUB_UPDATED / WINDOWS CI PASS / SITE CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Approved source checkpoint: `8f01ea264dea2771cf1eb2f592be794d0dc95bbf`  
Exact Windows/Qt checkpoint: `25981269c2859ba107aad1feaa04b711b5761ae5`  
Rollback: `backup/pre-phase49-3i51-windows-site-finalization-20260902` → `191e8ef83f9a804805dda4cdd3df66b8224264d6`.

Implemented:
- Product image review is larger while multi-image selection/bulk operations remain intact;
- Product editor keeps the fixed source-page open action;
- pasted MakerWorld Search/Product URLs auto-select MakerWorld instead of inheriting a stale GrabCAD selection;
- Crawl exposes live Discovery/Receive progress and persistent review data;
- missing source production facts create one explicit `پیش‌فرض` Profile using owner defaults 100 g model + 50 g support + 60 min;
- fallback Profile includes all active PLA/PETG-family Filaments and excludes unrelated materials;
- Filament workspace is split into Filaments / Materials / Brands / Colors;
- Brand/Material/Color are managed registries; rename propagates to assigned Filaments and collision is rejected before mutation;
- optional Filament/Brand/Material descriptions and Material reference price/kg are preserved;
- Filament description survives Qt table normalization/edit;
- Qt exposes selected/full Filament Site Sync over the existing authenticated Bridge; FTP is not required for this Bridge-only operation;
- full Site reconciliation includes inactive Local Filaments so stale active Site offers can be deactivated;
- Site Django models/Admin persist FilamentBrand and optional descriptions; Material Admin keeps price/kg plus print/supervision rates visible;
- existing selling-price authority remains sale price per roll ÷ roll weight.

Verification:
- `33611776817` — Qt6 full parity on `25981269...` — PASS, including dedicated 3I.51 finalization regression and mature acquisition/Filament/Profile/Stage/launcher/source guards;
- `33611776806` — Windows Portable on `25981269...` — PASS; artifact `3DPrintHub-CatalogCenter-v8.9.10`, artifact id `9839347209`;
- `33611776891` — Single Active AI/no-migration safety on `25981269...` — PASS;
- `33611936196` — Product Admin/Bridge/migration CI on final source `8f01ea26...` — PASS, including `website.0024` and `store.0042` on isolated CI SQLite and the 3I.51 Admin/Bridge regressions;
- `33611936216` — Single Active AI/no-migration safety on final source `8f01ea26...` — PASS;
- compare `25981269... → 8f01ea26...` changes only `website/admin.py` and `store/test_phase49_3i51_filament_registry_admin.py`; Windows runtime source did not change after the passing Qt checkpoint.

Known implementation failures were resolved and are recorded as ERR-49-093..095. No failed command was repeated under the same known-bad condition.

Database/Production safety:
- Catalog SQLite change is additive only: `available_filament_offers.description`;
- registry metadata remains in existing Catalog settings;
- new Django migrations are additive candidates `website.0024_phase49_3i51_material_catalog_description` and `store.0042_phase49_3i51_filament_registry_descriptions`;
- Production MySQL has NOT been migrated;
- Host/Production source has NOT been changed;
- last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`;
- last verified Production migration evidence remains only through `store.0035`; no later migration is assumed;
- secrets remain in the existing secure Local/environment boundary.

Local acceptance:
- canonical runner: `RUN_PHASE49_3I42C_LOCAL_GATE.ps1`;
- runner version: `49.3I.51.1`;
- runner remains ASCII-only for Windows PowerShell 5.1;
- it must checksum-back up `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3` before foreground QA.

Exact next task:
1. close Catalog Center;
2. verify Local repository/origin/branch/clean worktree and live GitHub head;
3. ff-only pull the final documentation head;
4. run the canonical 3I.51 Local gate with `-ExpectedHead <final-doc-head> -LaunchApp`;
5. foreground-QA Product images/source link, MakerWorld Search-Link Source detection/live results, default Profile, Filament registries, descriptions and selected/full Site Sync controls without intentionally publishing a Product;
6. only after owner Local acceptance start the read-only Host/MySQL/migration/disk/backup audit;
7. Production deploy/migrations remain blocked until that audit and fresh verified backups are complete.

## 2026-09-02 — Phase49.3I.49 guarded multi-product site publish + full Slider/Admin sync

Status: `GITHUB_UPDATED / WINDOWS CI PASS / ADMIN CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`.

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact Windows/Local-gate source checkpoint: `f9f89643de883ff549a9c0089235e43f061c5d4d`  
Admin/Bridge checkpoint: `16cf7cfaf6be3e8594435e3489cb0615624fcb00`  
Rollback: `backup/pre-phase49-3i49-site-bulk-publish-admin-control-20260901` → `1f8910b6c8c7c601cfd50689d8c48af492f7c453`.

Requested delta:
- Products supports explicit multi-select `آماده انتشار` and guarded multi-product site publish;
- only factually complete Products can enter the publish queue;
- publish reuses the mature `Batch 8.5 → FTP → Bridge Import → Store/public HTTP verification` path;
- only a strict successful ACK/public verification moves Local state to `workflow_status=uploaded`, clears `upload_ready`, and therefore moves the Product into `ارسال / منتشرشده`;
- failures remain visible as failures and are never presented as Published;
- the complete existing Slider presentation contract now round-trips Desktop ↔ Bridge ↔ ProductCatalogProfile ↔ HomepageHeroSlide;
- Django Admin exposes the same site-relevant Product/Profile/Slider controls in task order instead of creating a duplicate settings store.

Site-relevant Slider round-trip now covers:
`presentation_mode`, object fit, focal position, image scale, X/Y position, background mode/color/blur, Desktop/Mobile max width/height, Persian Slider title/description/Alt/button/focus keyword, transition effect/duration, display duration, sort order, active state and optimistic sync revision.

Admin information architecture follows the repository professional-commerce design rules derived from the owner design references: task-first grouping, progressive disclosure for diagnostics, one explicit publish action, and responsive/motion controls separated from content/SEO.

Verification:
- `33596830380` — exact-head `qt6-full-parity-windows` on `f9f896...` — PASS, including the dedicated `Qt6 3I.49 bulk site publish parity` regression, mature acquisition/Filament/Profile/Stage regressions, offscreen Qt launch, legacy launcher and final source guards;
- `33596830268` — exact-head Single Active AI / no-migration safety — PASS;
- `33596562467` — Product Admin Workspace CI on `16cf7c...` — PASS: compile, Django check, `makemigrations --check --dry-run`, CI migration apply and Admin regressions including 3I.49;
- compare `16cf7c... → f9f896...`: only `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` changed, so no Admin/Bridge source changed after the successful Admin run.

Local gate:
- `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` now includes 3I.46 paging, 3I.47 workspace/image/bulk-AI, 3I.48 owner/Filament/Slider and 3I.49 bulk-publish regressions;
- success marker: `PHASE49_3I49_LOCAL_GATE=PASS`;
- existing checksum-verified backup of `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3` remains mandatory before Local QA.

Safety:
- Django migration added = NO;
- Catalog destructive schema change = NO;
- Production MySQL changed = NO;
- Production source changed = NO;
- Host touched = NO;
- secret storage changed = NO;
- FTP password and Bridge token remain in the existing secure Local/environment boundary and are not copied into Django Admin;
- last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`;
- last verified Production migration evidence remains only `store.0034` and `store.0035`.

Exact next task:
1. owner closes Catalog Center;
2. verify Local repo/origin/branch/clean worktree and live GitHub head;
3. ff-only pull the final documentation head;
4. run the canonical Local gate with `-LaunchApp`;
5. verify ready-state visibility and multi-select behavior on disposable Products;
6. do NOT click the real site-publish action until the owner intentionally chooses a disposable Product and the current Production receiver/deploy state has been verified;
7. after Local acceptance, start the normal read-only Host/migration/backup/deploy chain from the approved GitHub commit.

# CURRENT PROJECT STATE

## Continuation checkpoint — 2026-09-01 / ERR-49-088 PS5.1 Local gate repair + professional commerce design standard

Status: `SOURCE TESTED ON WINDOWS CI / OWNER LOCAL 3I.47 RERUN NEXT / PRODUCTION NOT TOUCHED`

Repository: `farazha2203/3dprinthub`  
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`  
Exact tested source checkpoint: `36a710953276aae99fa668f477ad5569f8dc23ba`  
Owner Local runner: `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` version `49.3I.47.2`  
Rollback: `backup/pre-err49-088-ps51-runner-ascii-20260901`

Owner evidence:
- the earlier 3I.46 Local gate completed successfully and produced checksum-identical Catalog SQLite source/backup SHA256 `041CAE222B2784F8CC36B266341A33220B16194E16F29397440F001DBD89E988`;
- backup: `D:\projects\3dprinthub-backups\phase49-3i42c-20260901-145303\catalog-before-qt42c-qa.sqlite3`;
- the first 3I.47 attempt stopped before tests because Windows PowerShell 5.1 could not parse one newly introduced non-ASCII QA string;
- this was a runner encoding regression, not a Product/Crawl/AI/database failure.

ERR-49-088 resolution:
- runner is ASCII-only again;
- CI now raw-byte checks the runner and parses it under Windows PowerShell 5.1 before the existing `pwsh` parser/stdin gate;
- exact source checkpoint `36a710...`:
  - `33511403943` Qt6 Full Parity Windows — PASS;
  - `33511403901` Single Active AI — PASS;
  - 3I.47 Product lifecycle / local thumbnail / bulk AI / all-image SEO / Acquisition workspace / Profile-Pricing regressions PASS.

Professional commerce design sources:
- the uploaded `webdesign1.zip` binary itself was not exposed as a readable archive mount in this execution environment, so no ZIP-extraction claim is made;
- constituent owner File Library books were read directly, including Practical UI 2nd Edition, Lean UX, UI/UX Web Design Simply Explained, 100 Things Every Designer Needs to Know About People, Designing Brand Identity, 3D Web Development with Three.js and Next, and NextJS Cookbook;
- source-grounded rules are registered in `docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`;
- this does NOT authorize a Next.js/React rewrite. Current Django architecture remains authoritative.

Design direction now canonical:
- information architecture and customer task flow before decoration;
- one reusable design system across Storefront/Admin/Catalog Center;
- disciplined Persian typography scale and readable dense-operator typography;
- progressive disclosure/tabs instead of control walls and nested scroll traps;
- restrained specialist/industrial trust presentation rather than decorative neon;
- Product pages prioritize identity, media, technical fit, price/quote state, production facts and one primary CTA;
- no color-only status communication;
- optional 3D is lazy/progressive and may never block LCP, core content or purchase controls;
- SEO metadata/structured data must match visible server-rendered content.

Non-blocking warnings observed in the older Local gate:
- Qt offscreen `QFontDatabase` reports no PySide6 bundled font directory; this is not the parser failure and is queued for the typography/packaging audit;
- `QSortFilterProxyModel.invalidateFilter()` deprecation is technical debt;
- Pillow `Image.getdata()` deprecation is known technical debt;
- pip upgrade notice is informational.

Database/Host/Production:
- Django migration changed = NO;
- Production MySQL changed = NO;
- Host/Production source changed = NO;
- Catalog destructive migration = NO;
- Production remains on last verified application commit `c283864290f9c989a9fcdf24ee8eef519560e917`;
- only `store.0034` and `store.0035` remain last verified applied Production migrations; later migration state is not assumed.

Exact next task:
1. owner closes Catalog Center;
2. verify correct Local repo/branch/clean worktree and live remote head;
3. ff-only pull the final documentation head;
4. run `RUN_PHASE49_3I42C_LOCAL_GATE.ps1 -ExpectedHead <final-doc-head> -LaunchApp`;
5. confirm output reports runner `49.3I.47.2`;
6. perform foreground 3I.47 QA on Product lifecycle tabs, old/local thumbnails, sequential multi-select AI, all-image SEO numbering/metadata, Acquisition gallery/details workspaces and Profile/Pricing tabs;
7. if QA passes, continue typography/font packaging + 42D visual/accessibility polish under `docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`;
8. Production remains blocked until explicit owner Local acceptance.


Updated: 2026-09-01

## Current active checkpoint — Phase49.3I.47

Status: `IMPLEMENTED + WINDOWS CI PASS + ADMIN CI PASS + STOREFRONT CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`

Repository: `farazha2203/3dprinthub`
Branch: `agent/phase49-3i18-operator-bulk-ai-rebuild`
Code checkpoint: `9984e3bb9ab5ff293ad275ecbe86dba3a96db4b1`
Documentation checkpoint before this file update: `b9c64874dcb4b6290f743af1b0550f6f82add845`
Rollback: `backup/pre-phase49-3i47-owner-workspace-20260901` → `ecfd9260c168140757781bb672eb57c77bcc4ee3`
Canonical phase document: `docs/phases/PHASE49_3I47_QT_WORKSPACE_IMAGE_BULK_AI_SITE_IA.md`

## What is implemented

### Products
- Product Gallery remains bounded/lazy from Phase49.3I.46.
- Four lifecycle workspaces are exposed: active, sent/published, archived, rejected/deleted.
- Product cards expose title, description excerpt and image count.
- legacy/local Product image fallback resolves older Products that have local image files but no modern URL mapping.
- multi-select Products can run `AI تکمیل همه موارد` sequentially through the one shared AICore and shared single-Product postprocessing path.

### Product images / SEO
- all selected Product images are finalized under one semantic SEO identity;
- every image receives the same intended alt/title/caption/keywords metadata set;
- physical SEO WebP files use deterministic unique sequence suffixes such as `-01`, `-02`, `-03`;
- dedicated regression verifies all physical files exist and metadata is consistent across the image set.

### Add Product / Crawl
- Operations is split into three focused workspace tabs instead of one tall control wall;
- persistent inventory is immediately usable;
- inventory has Windows-like gallery/image and details/table views;
- cards/rows can show local thumbnail, title, description excerpt and image count;
- bounded 100-row Crawl paging from Phase49.3I.46 remains authoritative.

### Profile / Pricing
Three full-height tabs are now used:
1. `پروفایل و روش قیمت`
2. `وزن و زمان تولید`
3. `فیلامنت، رنگ و قیمت قطعی`

Production and Filament/price tables have enough minimum height to avoid the previous clipped nested-scroll presentation.

### Django Admin / Website management
- shared responsive accessible tabbed change-form architecture;
- Product Sales / Source / SEO workspaces;
- Store pricing settings grouped by task;
- material/color pricing split into focused tabs;
- site settings and quote workspaces organized into tabs.

### Storefront
- Product information is organized into progressive accessible tabs;
- existing Variant/Profile/pricing business authority is preserved.

## Verification

Qt/Desktop code checkpoint `9984e3bb9ab5ff293ad275ecbe86dba3a96db4b1`:
- `qt6-full-parity-windows` — run `33506242569` — PASS;
- `phase49-3i17` — run `33506242669` — PASS.

Admin checkpoint `ef215ba09044cd421302f9057bf3c1565b99ef1e`:
- `product-admin-workspace` — run `33505851712` — PASS;
- `phase49-3i17` — run `33505851749` — PASS.

Storefront checkpoint `f4beec484f060063d00de4a5753a135a020cfea1`:
- `phase50-variant2-gallery` — run `33506122579` — PASS;
- `phase49-3i17` — run `33506122534` — PASS.

Dedicated regression:
`catalog_center/tests/test_phase49_3i47_qt_workspace_image_bulk_ai.py`

It locks multi-image SEO numbering/metadata, local image fallback, Operations tabs and Windows-like views, Profile/Pricing tabs, sequential Bulk AI, and Product lifecycle tabs.

## Error corrected in this checkpoint

`ERR-49-087` conceptual root cause: Phase49.3I.46 correctly solved bounded database paging but retained monolithic presentation and incomplete multi-image/legacy-UI parity. The correction is Phase49.3I.47. Detailed implementation/verification is recorded in the canonical phase document above.

Prevention rule: large list/workflow surfaces must combine bounded database access with task-oriented tabbed information architecture, legacy-data fallbacks and many-item regressions; lazy SQL alone is not sufficient UX parity.

## webdesign1.zip

The owner supplied `webdesign1.zip` for typography/layout/effects/SEO study. The attachment name was received, but the declared mounted path was not readable in this Chat runtime and the file was not present in the active sandbox. No claim is made that the archive was read. The current 3I.47 work uses the project’s already-registered UI/UX engineering references plus owner QA. Re-ingest the ZIP when it becomes readable before attributing further design decisions to those books.

## Database / Host / Production safety

- Django migration changed = NO.
- Production MySQL changed = NO.
- Catalog destructive migration = NO.
- Host source changed = NO.
- Production deploy = NO.
- default launcher cutover = NO.
- secrets changed = NO.

Last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`.
Last verified Production DB evidence still confirms only `store.0034` and `store.0035`; do not assume later migrations are applied without a fresh read-only Host audit.

## Exact next task

1. Owner closes Catalog Center.
2. On `D:\projects\3DPrintHub`, verify correct repository, active branch, clean worktree and live GitHub head.
3. Pull only by ff-only to the final documentation head.
4. Run repository-owned `RUN_PHASE49_3I42C_LOCAL_GATE.ps1 -ExpectedHead <final-head> -LaunchApp`; the runner is version `49.3I.47.2` and creates a checksum-verified Catalog SQLite backup before QA.
5. Foreground QA on real Catalog data:
   - four Product lifecycle tabs;
   - old/local Product thumbnails + title/description/image count;
   - sequential multi-select full AI on disposable Products;
   - one Product with at least three images → all SEO files numbered and metadata consistent;
   - Add Product/Crawl three workspaces + gallery/details views;
   - Profile/Pricing three full-height tabs and all rows visible.
6. If any contract fails, patch only that failed contract with a focused regression.
7. Production remains blocked until explicit owner Local acceptance.

Historical checkpoints remain available in Git history and their dedicated `docs/phases/` documents.

## 2026-09-14 - LOCAL FILAMENT DEFAULTS / MANUAL REPUBLISH READY
Status: `LOCAL_DATA_UPDATED / TESTED / QT_LAUNCHED / NO PRODUCTION PUBLISH`.

Owner-requested Local Catalog defaults are applied to `D:\projects\3dprinthub-catalog-manager\catalog.sqlite3`. Fresh rollback backup: `D:\projects\3dprinthub-backups\phase50-filament-defaults-20260914-175618`. Source/backup/preview integrity and logical pre-write guards passed.

All 66 active Filament rows now have 1000 g roll weight, stock_roll_count=1, nonzero purchase/sale price and nonzero print/supervision rates. Owner overrides: PLA 3.5m/4.5m, PETG 4.5m/5.5m, HT-PLA-GF 4.5m/5.5m, PLA-CF 8.5m/9.5m Toman purchase/sale; print rates 150k/150k/150k/200k and supervision 50k. Specialist materials reuse existing project Material reference prices, with 150k/50k service fallback where the reference service fields were empty.

Every one of 635 Local Products now has a canonical Sales Profile; 636 Profiles total. Every Profile contains all 64 unique selectable Filament identities (66 inventory rows include two duplicate identities that the mature Core intentionally deduplicates). Twelve Commerce locks were opened through StageCore so dimensions can be edited. Nineteen previously uploaded Products are marked `needs_update=1` for same-identity republish.

Verification: Filament/Profile focused suites 34/34 PASS; Qt verify-only PASS; Catalog integrity `ok`; zero invalid/zero-price active Filament rows; zero Products without Profile. Catalog Center v8.9.10 Qt6 relaunched and responsive. No Product was published and Production DB/source was not changed by this Local policy update.

## 2026-09-23 - Phase50.A2R video/media selective release LOCAL_TESTED

Direct router audit proves actual Production is clean at `e03bdd2b718fae3ce030df789c8b9db958d8d8ed`, branch label `release/phase50-a2j-hero-20260915`, Python 3.12.13, Store migrations through 0042 applied, filesystem 39% blocks / 15% inodes. The remote branch with the exact current Production commit is `wip/phase50-a2x-server-parity-20260921`; the older `release/phase50-a2j-hero-20260915` remote head is stale and must not be used as the release base.

Windows A2R is GitHub-updated through `03808add798da6629c73d4c9bdba71b322a52a14`. A new clean selective Server worktree `D:\projects\3DPrintHub-a2r-video-release-20260923` branches from exact Production SHA and carries only the Server receiver/template/test delta plus release documentation and guarded deploy runner. Local release gate: 12/12 focused+related Store tests PASS; Django check PASS with known Google/CKEditor warnings; migration drift none; compile/diff-check PASS; runner Git-Bash syntax PASS.

The first isolated-worktree test attempt reproduced existing `ERR-49-192` because no private `.env` is present; no test ran. The documented fix was applied: CI-only test secret/debug/allowed-hosts/test Bridge token and temporary media roots, with no Production secret copied. The rerun passed.

Production mutation at this checkpoint: NO. Exact next task: commit/push `release/phase50-a2r-video-social-20260923`, verify Local=Remote, then execute only `scripts/host/phase50_a2r_video_media_deploy.sh <exact-sha>` through the dedicated 3DPrintHub project router. After deployment, verify public runtime and then republish Product #536 same identity to introduce its canonical motion media.

## 2026-10-08 — Phase50.A2T Google Search publication PRODUCTION VERIFIED

Status: `PRODUCTION_DEPLOYED / GOOGLE CRAWL ENABLED / SEARCH CONSOLE EXTERNAL GATE`.

Verified release lineage:
- Production pre-release HEAD: `2b48a593ace2e9a3703fa0f52b4c3c13b2751cf9`.
- GitHub release branch: `release/phase50-a2t-google-indexing-20261008`.
- deployed exact Source: `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50`.
- Host worktree: clean; deployment was ff-only from verified GitHub `FETCH_HEAD` through the dedicated 3DPrintHub reverse tunnel.
- no migration; Production MySQL remains `sfkilvrs_EmiAdmin_3dprinthub`.

Completed:
- current `robots.txt`, root sitemap, Product image sitemap, canonical/noindex handling and Product/ProductGroup variant schema hardened;
- Home added to root sitemap; retired Ready Models sitemap remains excluded;
- filter/search/sort Store URLs are `noindex,follow` with clean canonical;
- direct `?variant=<code>` URLs preselect the matching real Variant;
- zero-price merchant Offers, unknown-as-free shipping, unverified return policy and obsolete SearchAction claims are excluded;
- global SEO kill switch is honored by public templates.

Local/release verification:
- focused Google/schema: `22/22 PASS`;
- current related release suite: `55/55 PASS`;
- Python compile, Django check, no migration drift and diff-check: PASS.
- one broader mobile-Hero assertion expecting static `v=50.8.0` was reproduced on untouched Production baseline `2b48a593...`, where current Hero is already `v=50.10.0`; it is stale baseline debt, not an A2T regression.

Rollback evidence:
- pre-deploy: `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-112619-phase50-a2t-google-indexing`;
- pre-index-toggle: `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-112838-pre-google-indexing-toggle`;
- both include verified source/environment evidence and valid checksum-verified MySQL gzip backups.

Production after enable:
- `SEOSettings.allow_search_indexing=True`;
- `/robots.txt` HTTP 200, public crawl allowed, private/transactional disallows present, both sitemap URLs advertised;
- root sitemap: valid XML, 89 URLs, private leak count 0;
- image sitemap: valid XML, 47 Product URLs / 96 image URLs;
- Home and Store: HTTP 200, `index,follow`;
- filtered Store sample: `noindex,follow` + clean Store canonical;
- Product sample: HTTP 200, `index,follow`, self-canonical, valid ProductGroup JSON-LD, direct variant URLs, no zero-price Offer/unverified return policy/obsolete SearchAction;
- direct variant sample URL: HTTP 200 and correct server-side Variant preselection.

Current external blocker: Search Console property access has not yet been connected/verified. The project setting for `google-site-verification` is empty, so no Search Console ownership or sitemap submission is claimed. Exact next step is Search Console property verification/access → submit root sitemap → URL Inspection on Home/Store/Product/direct variant → record coverage/enhancement results.

Canonical phase: `docs/phases/PHASE50_A2T_GOOGLE_POST_READINESS.md`.


## 2026-10-08 — A2T Search Console ownership preflight BLOCKED_EXTERNAL

Phase50.A2T runtime remains Production-verified. Local release/docs HEAD is `1974f064e0cfa15fb000f927f729d6e8c5edcd12`; Production runtime remains clean at `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50`. The newer GitHub commit is documentation-only, so no Production source update is required.

Search Console ownership was checked read-only before any Google-side mutation. Current public evidence has no Search Console HTML meta token, both authoritative apex TXT answers contain only SPF and no `google-site-verification`, and the verified document root has no `google*.html` ownership file. Connected-mail search also found no Search Console notification for this domain, but email absence is only supporting evidence.

Status: `PRODUCTION_VERIFIED / CRAWL_ENABLED / SEARCH_CONSOLE_ACCESS_REQUIRED`.

No sitemap submission, URL Inspection, request-indexing, DNS change, source change or Production DB change was performed in this continuation. Exact next task is authenticated Search Console property access/ownership; after that, submit `/sitemap.xml`, inspect Home/Store/Product/direct-variant, and record Google indexing/enhancement evidence.


## 2026-10-08 — A2T external auth path reverified / still BLOCKED_EXTERNAL

Continuation reconstructed state instead of retrying Google-side actions. Local release branch remains clean and GitHub-equal at `b880e4312757dab193e5cb3b993cebb10ec15971`; the dedicated 3DPrintHub reverse tunnel is healthy and Production remains clean at runtime `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50`.

Production has Google OAuth client credentials only for the existing Django-allauth login integration. Repository settings confirm its scopes are exactly `profile` and `email`; this does not authorize Search Console APIs. No Search Console-specific credential/session was found. The remaining A2T gate is therefore real, not a crash/timeout artifact.

Exact next safe action remains authenticated Search Console access/property ownership. Because that predecessor gate is unfinished, continuation must not auto-start a successor Phase50 slice. Production/source/DB mutation in this continuation: NO.

## 2026-10-08 — REQ-50-039 Product snippet follow-up (local checkpoint)
Owner provided Search Console Product snippets warnings for six specific products and requested repair.
Verified canonical Local repo D:\\projects\\3DPrintHub at branch wip/phase50-a2l-owner-qa-20260917 / 04eaaad804722bd54a80a96434c3ae7c39a33122, with unrelated pre-existing WIP preserved. Work performed in isolated clean worktree D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008 at branch fix/phase50-product-snippet-20261008 based on release/GitHub 8aab18b2b7cd9d2f00fa118a2813b1c48ec7ed50.
Dedicated 3DPrintHub tunnel /health PASS; actual Production clean branch release/phase50-a2j-hero-20260915 at 2b85a9c0d5d4a79219182bc9b986a5a81e70ed50. All six public ProductGroup pages HTTP 200 with positive variant IRR Offers, but root AggregateOffer incorrectly summarized variants.
Changed local shared store JSON-LD and added precise Google-regression tests. All 41 selected tests PASS, compile/Django/no migration drift/diff-check PASS. Zero Product, DB, Local canonical Catalog, Host, Media, settings or Search Console mutation in this checkpoint.
Status: LOCAL_TESTED / DEPLOYMENT_PENDING. Next: validate new guarded no-migration deployment script, commit/push exact candidate on current GitHub release branch, verify Host identity/bundle/DB rollback, deploy only GitHub SHA through dedicated tunnel, verify all six Product snippets live, then update closeout docs. Search Console re-crawl/Validate Fix remains externally controlled.

## 2026-10-08 — Product snippets deployment preflight failures recovered
The exact release code `6a33acf6d06a31d117452f2a8a36b98440d68d32` is Local/GitHub-equal; canonical WIP is preserved and 41/41 local tests PASS. Host remained clean at `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50` while initial Git fetch failed on account quota and runner rejected three historical documentation-only changes.
Real Host quota 2040/2000 MB was reduced to 1961/2000 via deleting only 82.2MB regenerable pip cache. Exact GitHub fetch then passed; runner allowlist was corrected after read-only evidence proved the three extra diff paths are inert documentation-only additions. No Production source promotion or DB/schema/media change has yet happened at this checkpoint. Next: commit/push corrected runner, verify current Host baseline and quota, execute guarded fresh-backup deploy via dedicated tunnel, verify all six live Product rich-result structures.

## 2026-10-08 — REQ-50-039 Product snippets PRODUCTION_VERIFIED (final)
- Owner request: correct six Google Search Console Product snippets errors. Status: `PRODUCTION_VERIFIED` for site source and public Product schema; `GOOGLE_RECrawl_PENDING` for external Search Console validation.
- Correct release branch: `release/phase50-a2t-google-indexing-20261008`. Local isolated development worktree branch: `fix/phase50-product-snippet-20261008`, clean. Canonical Windows working tree `D:\projects\3DPrintHub` on `wip/phase50-a2l-owner-qa-20260917` retains pre-existing intentional WIP without reset/stash.
- Approved published GitHub/runtime SHA: `8e9f395b93f6a31802b951a71fcabbc8171985af`. Production source/HEAD: same exact SHA; Host branch label remains `release/phase50-a2j-hero-20260915`, Production worktree clean.
- Previous code commit `6a33acf6d06a31d117452f2a8a36b98440d68d32` implemented actual shared SEO fix; follow-up `8e9f395b...` corrected the release runner allowlist for three reviewed prior release docs.
- Verified Local tests: focused 12/12 and broader 41/41 PASS, Python compile, Django check with known warnings only, no Django migration drift, Bash/embedded-Python runner syntax and exact baseline delta allowlist PASS.
- Host dedicated tunnel `127.0.0.1:22024` authenticated and healthy. GitHub exact target fetch after safe quota recovery PASS; Production preflight exact MySQL identity and empty migration plan PASS; source bundle and compressed MySQL rollback checksums PASS at `/home/sfkilvrs/3dprinthub-deploy-backups/20261008-203110-product-snippet` (16MB at verification). Source fast-forward from GitHub, collectstatic and Passenger restart PASS; guarded deploy terminal: `PRODUCT_SNIPPET_DEPLOY=PASS`.
- Real Production acceptance: six reported Product URLs HTTP 200, ProductGroup with no invalid parent AggregateOffer and 48/64 positive-priced IRR Variant Product/Offer nodes; Host runner six-item smoke and independent Windows public check `INDEPENDENT_PUBLIC_PASS=6/6`. No Product prices, business data, media or DB migrations modified by this fix.
- Error/recovery evidence: ERR-50-043 cPanel quota 2040/2000MB blocked initial fetch; purged ONLY 82.2MB disposable pip cache, bringing last measured account report to 1961/2000MB (98%); ERR-50-044 first guarded deploy rejected three pre-existing documentation-only files, corrected by audited delta and GitHub release. Important: cPanel account headroom still dangerously tight, request plan increase or separately approved backup retention cleanup; never delete Product media/user backup blindly.
- Pending: owner/authenticated Google Search Console: run Rich Results/URL Inspection live test and `Validate Fix` for Product snippets, let Google recrawl. Do not claim Google validation complete before fresh Google evidence.
- Exact next task: authenticated Search Console issue validation after production fix; separately address cPanel quota with preserved rollback and retention strategy. Documentation closure is GitHub-only; no need to redeploy for docs-only commit.


## 2026-10-09 — Owner Product default pricing / Google parity (REQ-50-040)
Development root: isolated clean-start Worktree D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008, branch fix/phase50-product-snippet-20261008, inherited HEAD 01d2aa9940be7210ae128ac1a77f7d7d40fdbf8c. Original canonical Windows WIP remains untouched and dirty on wip/phase50-a2l-owner-qa-20260917 @ 04eaaad804722bd54a80a96434c3ae7c39a33122.
Requested: first valid filament/material -> first sales/print profile -> first real color determines default product price for client and Google.
Implemented locally: stable Variant ordering and orderability default; explicit ?variant preserved; one live price_breakdown per real Variant for Product page native selector, default price banner and Google ProductGroup nested Offer (IRR=Toman x10). Existing source catalog, checkout DB, media and Google Auth unchanged. No migration.
Current verified Host preflight: dedicated 3DPrintHub reverse-tunnel healthy; Production branch release/phase50-a2j-hero-20260915, HEAD 8e9f395b93f6a31802b951a71fcabbc8171985af and clean. cPanel StatsBar diskusage=1977/2000 MB, 99%, only ~23 MB headroom; treat safe backup and subsequent Git transfer as BLOCKED until enough headroom is verified without deleting protected files.
Known historical errors: ERR-50-042 Google Product variants/aggregateOffer, ERR-50-043 cPanel quota, ERR-50-044 guarded deploy allowlist; new ERR-50-045 default price divergence. Test env is verified D:\\projects\\3DPrintHub\\.venv\\Scripts\\python.exe (Django 6.0.7), local SECURE_SSL_REDIRECT=0; system Python must not be used.
Last tests: focused 16/16 PASS; broader 41/41 PASS with the approved SSL test-env flag before final per-request price memoization. Final regression/compile/check pending in this checkpoint.
Production: unchanged as of last read-only preflight; Google Product snippets prior fix deployed, this owner default-price follow-up not deployed.
Remaining: run final broader regression and migration check; publish only the isolated tested commit to GitHub; verify Host quota and a protected source/MySQL rollback before any guarded exact-GitHub deploy; independent six-URL public price+schema verification; then owner Search Console Validate Fix.
Next exact task: final local full regression and diff audit, commit/push, verify GitHub SHA, then fail-closed Host quota/rollback preflight. No blind cache purge or protected backup deletion.

Final REQ-50-040 Local gate: 41/41 Django regressions PASS after one-per-request pricing memoization, material/profile/color sorting and first Google Offer alignment, with SECURE_SSL_REDIRECT=0 for local tests; py_compile/compileall PASS, Django check PASS with three pre-existing warnings, migration dry-run=NONE, git diff --check PASS and new guarded runner bash -n PASS. The prior 301 test errors were caused solely by production HTTPS redirect on the local Django test client and resolved by a verified test-only environment variable, not by changing Source behavior. Fresh read-only Production account quota 1977/2000 MB and previous validated rollback 16.3 MB; new runner refuses before Git fetch if free <22 MB and again before backup if free <19 MB. Protected backups/data untouched.

Deployment attempt history for REQ-50-040: approved GitHub SHA 39797443dce82f131d194c53ce5532ee7c50620c was fetched to Host Git object storage but new deploy script stopped fail-closed at CPANEL_QUOTA_UNVERIFIED due an embedded Python regex escape bug (ERR-50-046). No protected backups created and no Source merge/Passenger restart. Read-only Host recheck: HEAD still 8e9f395b..., clean, quota 1977/2000 MB. Runner quota/HTML parsing locally corrected; new commit/test/push required before any retry.
ERR-50-046 corrected-runner proof: added standalone offline self-test scripts/host/test_phase50_default_offer_runner.py which extracts/compiles all three embedded Python heredocs, mocks actual cPanel StatsBar YAML _count/_max, proves 23MB available threshold-22 accepted, threshold-24 rejected and malformed quota rejected, and checks the server-side default Offer smoke captures. Self-test PASS, Bash -n PASS, git diff --check PASS. Exact new GitHub commit and protected Host rollout still pending.

## 2026-10-09 — REQ-50-040 final Production closure (AUTHORITATIVE)
Status: PRODUCTION_VERIFIED for owner default product price / Google Product offers; external Google Search Console Validate Fix still pending owner authenticated action.
Development Worktree: D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008; branch fix/phase50-product-snippet-20261008. Final approved runtime code commit: 2b567c9485ec5b2950d2c2644eb8d19ab425fdea; pushed to origin release/phase50-a2t-google-indexing-20261008.
Production: branch release/phase50-a2j-hero-20260915; verified HEAD 2b567c9485ec5b2950d2c2644eb8d19ab425fdea; clean. New source obtained from GitHub (not hand edited on Host), exact fast-forward, collectstatic, Passenger restart and public smoke PASS.
Local tests: 41/41 PASS including Product JSON-LD, default selection, pricing, profile matrix, filament orderability, checkout snapshot and UX; Python compile, Django check (pre-existing warnings only), zero migration drift, diff check, Bash syntax and offline quota parser selftest PASS. First guarded rollout attempt ERR-50-046 failed safely before any code mutation; parser corrected/tested and next exact SHA deployment succeeded.
Rollback: fresh integrity-checked source bundle and MySQL gzip backup at /home/sfkilvrs/3dprinthub-deploy-backups/20261009-001540-google-default-offer; checksum source and DB PASS, gzip PASS on independent post-deploy check. No customer data/backup deleted.
Public Production verification: six previously flagged Product URLs HTTP 200, ProductGroup + valid positive nested hasVariant Offer, first native selected Variant price equals first Google Offer price x10 for IRR. Six checked: #152=2,418,500 Toman (48 variants), #301=1,570,500 (64), #670=830,000 (64), #967=1,691,500 (48), #971=1,770,000 (64), #973=430,000 (64). PUBLIC_PRODUCT_SNIPPET_SMOKE=PASS; DEFAULT_OFFER_DEPLOY=PASS; Host clean. Host disk quota StatsBar after deploy 1977/2000 MB (99%), severe continuing risk; do not delete protected backups. Other known warnings CKEditor and in-memory realtime channel remain unrelated.
Remaining: Google Search Console re-crawl/Validate Fix (external owner authenticated property), periodic verification Product rich result status, authorized cPanel quota upgrade/retention planning. No more code change necessary for this request. Exact next task: Google Rich Results Test one of six URL Live, Search Console Product snippets > Validate Fix; verify Google acceptance. Future deploy must re-verify Host HEAD, quota and rollback instead of reusing this runner blindly.

Post-release documentation closeout is committed/pushed separately on the GitHub release branch. The additional commit is documentation-only and is NOT deployed as runtime; authoritative deployed Production code remains 2b567c9485ec5b2950d2c2644eb8d19ab425fdea. Distinguish GitHub documentation tip from deployed Host SHA in all future state comparisons.

## 2026-10-09 — REQ-50-041 Home slider invalid Product microdata, LIVE Google evidence
Owner's Search Console screenshot+full tested source for `https://3dprinthub.ir/` at 2026-10-09 00:25:25 shows six critical Product items, all from homepage Slicebox product teaser `li itemscope itemtype=https://schema.org/Product` without Offer. The earlier Store Product detail Offer fix REQ-50-040 is still valid but irrelevant to incomplete homepage Product microdata. See ERR-50-047.
Correct project: `farazha2203/3dprinthub`. Clean-start isolated local Worktree `D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008` on `fix/phase50-product-snippet-20261008` at `ecfe5025501e9c5aebaddc7fbc39115a0aa503c5` matching GitHub release branch before changes. Canonical Windows WIP untouched.
Patch: `templates/website/partials/hero.html` no longer advertises homepage promos as Product rich result microdata, still renders images/title/meta/alt/canonical links and Slicebox HTML controls; `website/test_phase50_a2k_tympanus_slicebox.py` updated with zero-microdata and six-linked-slide SSR regressions. No pricing/variants/media/slider membership/JS/CSS/DB/auth mutations. Standalone GitHub-first guarded deploy runner uses a fresh scoped one-HTML-file + protected env + full MySQL backup per ERR-49-213, with official cPanel quota gate before any Git/data mutation.
Local related Hero/Store tests: 39/39 PASS; bash -n and offline embedded quota parser tests PASS; final broader check/migration/diff gates pending. Latest read-only Host: official 3DPrintHub reverse tunnel healthy; Production branch `release/phase50-a2j-hero-20260915`, HEAD `2b567c9485ec5b2950d2c2644eb8d19ab425fdea`, clean; cPanel quota 1994/2000 MB (6 MB headroom), insufficient for a safe new full source bundle, so scoped rollback only if extra space is verified. Fresh full DB backup required; none yet created for this request.
Known errors ERR-50-042/043/044/045/046 and ERR-49-213 reviewed; new ERR-50-047. Production remains on old microdata, NOT YET FIXED.
Exact next: final local tests/compile/Django/no-migration/diff, commit/push release lineage, verify official cPanel quota and possibly dispose ONLY proven regenerable pip cache under project rule to achieve protected scoped backup headroom; run dedicated guarded exact-SHA GitHub release only once preconditions pass; re-fetch live Home and all six Store pages. Only after public PASS should owner perform Search Console Live Test/Validate Fix.

Local REQ-50-041 final pre-release gate: related 53/53 Django tests PASS including native six-slide rendered Slicebox Hero, existing Hero behavior/studio/media and actual Store ProductGroup schema tests; Python compile PASS; standalone embedded-Bash-Python runner selftest PASS; Git Bash -n PASS; Django check PASS with three existing warnings; makemigrations --check --dry-run 'No changes detected'; git diff --check PASS. No DB/data/source media changes. Quota 1994/2000 MB; source-only minimal + full DB rollback deployment requires extra disposable headroom. Next: commit/push exact GitHub, verify cPanel quota, only safe disposable pip cache cleanup if needed, guarded deploy, six homepage/Store public smoke, docs closeout.

REQ-50-041 deployment-space preflight: cPanel StatsBar reported 1994/2000 MB (6 MB free). Read-only pip cache inspection confirmed no files under 804 empty HTTP-cache directories (3.2 MB directory allocations). These strictly empty regenerable cache directories were removed; no customer data, logs, source, or protected rollback touched. cPanel StatsBar did not yet refresh its count (still 1994). Prior verified FULL MySQL gzip is 3,755,624 bytes, protected environment 1,215 bytes and source Hero template is small. Guarded scoped-backup runner adjusted to reject <6 MB before Git fetch and <5 MB before creating fresh single-file/env/full DB backup; gzip is streamed (never raw uncompressed dump) and whole source baseline remains in Host Git+prior verified full bundle. Under this changed condition, offline simulated 1994/2000 passes 6MB but rejects 7MB; malformed StatsBar still fails closed. New runner selftest PASS, Bash -n/diff hygiene PASS. Old runner from initial release NOT reexecuted. Full Production success still pending.

## 2026-10-09 — REQ-50-041 Production correction VERIFIED, homepage rich-result bug closed
Project: 3DPrintHub, GitHub `farazha2203/3dprinthub`. Isolated Windows worktree `D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008`; development branch `fix/phase50-product-snippet-20261008`. Verified tested runtime exact SHA `c4cf19504081b8ccc9ed9cbeed392d44745a24ba`, promoted GitHub-first to Host branch `release/phase50-a2j-hero-20260915`; independent Host read-back confirms HEAD equal, clean. No Windows Catalog Publisher WIP disturbed.
Corrected actual root cause of owner's Oct-9 Google Search Console homepage inspection: six Slicebox promotional cards were incorrectly marked Product rich-result microdata without Offer; all homepage itemscope/itemtype/itemprop Product attributes removed. Visible six slide images, titles, texts, alt tags, canonical Store product links, Slicebox CSS/JS/cuboids/nav/dots remain intact. Real ProductGroup per-Variant priced Offers remain on individual Store pages, with first orderable material/profile/color semantics from REQ-50-040 untouched.
Local: 53/53 PASS relevant Django Hero/Media/Studio/Slicebox/Store SEO/profile/checkout; compile PASS, Django check (known warnings), migration dry-run no changes, Bash syntax PASS, quota parser selftest PASS, git diff check PASS.
Production: guarded authenticated reverse tunnel → GitHub exact SHA fetch/ff-only; official cPanel account quota 1994/2000 MB; use scoped rollback per ERR-49-213; fresh `/home/sfkilvrs/3dprinthub-deploy-backups/20261009-003801-home-hero-microdata` includes exact prior Hero HTML and protected `.env`, FULL streamed MySQL gzip 3,755,621 bytes; independent Source and Database SHA256 PASS, gzip PASS. No protected backups/data deleted. Only 804 verified-empty regenerable pip cache HTTP directories removed; cPanel StatsBar still reports 1994/2000 MB.
ERR-50-048: immediate runner public check saw old homepage Product microdata during restart propagation and exited fail-closed **after** source/backup promotion; the source itself was already on exact new SHA. No blind rerun. Later read-only public acceptance from live https://3dprinthub.ir/ succeeded: Home Hero zero schema.org/Product scopes and itemprop, Slicebox navigation present, six promoted Product URLs present, and six linked Store ProductGroup JSON-LD pages preserved; `HOMEPAGE_PRODUCT_MICRODATA_REMOVED=PASS`, `SIX_STORE_PRODUCTGROUP_PRESERVED=PASS`.
Status: PRODUCTION_VERIFIED for this technical fix, NOT SEARCH_CONSOLE_ACCEPTED. External next action: owner Search Console URL Inspection for **https://3dprinthub.ir/** > Test Live URL, confirm no invalid Product snippets; Google might show no Product items on homepage, which is correct. Then Product snippets Validate Fix. Host quota ~100% urgent risk; request cPanel quota increase rather than deleting protected backups. Separate docs-only closeout commit will advance GitHub release docs while Production runtime stays c4cf1950.

## 2026-10-09 — Phase50.A2U SEO audit / safe Local closeout
Owner accepted previous homepage Google fix and requested continuation of outstanding phases plus comprehensive SEO strength verification. Exact current source of truth: private GitHub farazha2203/3dprinthub; isolated clean-start Windows release worktree D:\\projects\\.worktrees\\3dprinthub\\product-snippet-20261008, branch fix/phase50-product-snippet-20261008, inherited verified release HEAD 232bea9efaaa6abd5418e048db01c45de2ae3249. Canonical D:\\projects\\3DPrintHub contains intentional dirty Windows Publisher WIP and was not modified. Production still clean on c4cf19504081b8ccc9ed9cbeed392d44745a24ba; no new deployment performed.
Technical public crawl at 2026-10-09: 89/89 sitemap URLs HTTP 200; 47 products, 33 categories, 9 others; robots and both sitemap endpoints HTTP 200; no missing titles/canonicals/H1/img alt, product Group/Offer checks PASS. Found 25 empty category meta descriptions, 8 identical category descriptions (one duplicate cluster), 42 missing OG image metadata, Home missing Twitter card, and 26 of 33 categories with no displayed products but still index,follow and in sitemap. Local median HTTP response 660 ms, NOT a Google/Core Web Vitals score. See docs/phases/PHASE50_A2U_SEO_CATEGORY_INDEXABILITY_AUDIT.md.
LOCAL_TESTED changes only: unique truthful fallback Category meta+OG descriptions, preserve existing editor-authored meta; auto noindex (HTTP 200 navigable) and sitemap exclusion for categories with zero active indexable products, including direct child visibility; dynamic re-inclusion once real product exists. No DB migrations, Product business data/price, Host env/media or social changes. New read-only 3-worker public sitemap audit script stored in scripts/seo/.
Verification: focused 29/29, broader 62/62 Local Django tests PASS; Python py_compile, Django check (known warnings), no migration drift and diff hygiene PASS. Prior related errors reviewed (ERR-50-038/039/040/041/043/048 and ERR-49-213). Real Host quota (official cPanel StatsBar) now 1996/2000 MB (~99.8%, just 4 MB). Fresh full MySQL gzip backup plus Git transfer cannot be safely guaranteed. No Host source promotion, backup deletion or new DB write authorized in this slice.
Phase status LOCAL_TESTED; exact next: commit/push to approved GitHub release only after verifying remote still equals inherited release; await verified quota expansion / separately approved retention-aware recovery before fresh protected full DB backup, exact-SHA Host deploy and re-crawl. Expected sitemap reduction 89→63 if content unchanged, NOT yet observed in Production. After stable live confirmation, proceed independent Phase50.A2R video/Instagram acceptance, preserving receipts and owner authorization; Search Console GSC metrics unavailable.

## 2026-10-09 — Phase50.A2U final GitHub checkpoint (not Production)
A2U tested implementation is committed/pushed exactly at `6751ab85350683e080bfd54b19cb7d4224d72d55` to GitHub branch `release/phase50-a2t-google-indexing-20261008` from clean isolated local worktree `fix/phase50-product-snippet-20261008`. Final broad related regression 62/62 PASS after removing the undeclared lxml test dependency; standalone public auditor uses the independently verified local requests/lxml runtime. Touched Python compile, framework check, no migration drift and diff-check all PASS. Source files updated: Store category list, sitemap and category view, regression suite and bounded public SEO audit. Current Production source remains clean at `c4cf19504081b8ccc9ed9cbeed392d44745a24ba`, not advanced to A2U. CPanel quota fresh read-only `1996/2000 MB` (4 MB free); **no Host fetch/deploy attempted** because a fresh full MySQL rollback plus transfer and runtime safety margin cannot be guaranteed. Neither Product DB nor backup nor external Search Console were modified. Phase = GITHUB_UPDATED / PRODUCTION_BLOCKED_QUOTA. Next exact task: raise verified cPanel quota or obtain separately authorized, retention-aware safe freeing; then fresh rollback, exact approved GitHub SHA Host deploy, independent live 63-URL eligibility audit, Search Console approval. Phase50.A2R real video/Instagram Product #536 acceptance remains separate and unverified.

## 2026-10-09 — Owner-approved Host quota recovery / Phase50.A2U rollout preflight
Owner explicitly approved deleting old backups and redundant images in place of increasing cPanel quota. Read AGENTS, CURRENT_STATE, ROADMAP, PATHS, ERRORS, HOST_CONSTRAINTS, 00_PROJECT_MASTER_ROADMAP_FA, PROJECT_CONTEXT and active Phase50.A2U; correct GitHub Local worktree remains clean on f10c30a98abc9ae30956d5be79e279ecf32ac967, Host read-only still clean at c4cf19504081b8ccc9ed9cbeed392d44745a24ba, official dedicated 3DPrintHub reverse tunnel healthy.
Performed only reviewed backup cleanup: de-duplicate four SHA-identical historical media archives using verified hard links to fifth retained master (all original paths and SHA manifest validations pass, no active image/media touched), backup physical size 501,992 to 319,036 KiB. Permanently removed 2 >30-day-old trashed Phase48 backup folders 20260815-121022 and 20260815-121125, retained latest Aug15 and protected Oct9 rollback, Trash 107,532 to 74,108 KiB. Distinct DB history and Product media preserved. ERR-50-050 documents mismarked raw MySQL .sql.gz and stale StatsBar count; deprecated cPanel disk cache API unavailable to normal UID; do not retry. Host cPanel still shows cached 1996/2000, but verified fsynced temporary real 24MiB reservation and cleanup succeeded; current source untouched.
New official GitHub-first guarded local Host runner `scripts/host/phase50_a2u_seo_category_deploy.sh` gates exact Production baseline, approved GitHub release SHA, no migration drift, MySQL vendor/name, 48MiB real filesystem quota reserve before fetch + 32MiB after, fresh protected source+env+full MySQL rollback with checksum and gzip integrity, ff-only merge, collectstatic and Passenger restart. Offline regression script `scripts/host/test_phase50_a2u_deploy_runner.py` compiles embedded Python/mocks stale quota and proves contracts; PASS, Git Bash -n PASS, diff check PASS. Local existing A2U 62/62 tests PASS. GitHub push/deployment/Public SEO re-crawl still pending at this checkpoint. Next exact: final Local gates → commit/push scripts/docs only to verified release branch → Host guarded SHA deploy (NO rerun on error before read-only state reconstruction) → full public 63-URL expected SEO smoke → docs final.
## 2026-10-10 — Phase50.A2V Isfahan SEO release in progress

Owner explicitly requested release/deploy and SEO completion. Work is isolated at `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`, branch `release/phase50-a2v-isfahan-seo-20261010`, from the read-only verified Production baseline `0277018726cf02e565ba83eb724cfbf8acc523fb`. SEO changes include a Persian Isfahan 3D-printing landing, truthful local Service/City schema, sitemap/internal link, per-page OG/Twitter metadata, and Persian category fallbacks. Local related regressions 39/39 and deploy-runner contract tests 4/4 pass; no migrations. GitHub push and Host/Production promotion are pending until exact-SHA deploy gates pass. Google Search Console submission/indexing is not yet verified. Iran Post live integration remains unimplemented because official API/tariff/credential evidence is absent. Canonical dirty WIP is preserved. Exact next: finish docs/review, commit/push, verify SHA, guarded Host deploy with fresh rollback, then public smoke.
## 2026-10-10 — A2V Production verification update

Runtime SHA `dc229de53db652ffe76464431c7271e5fbc25fae` is pushed on `release/phase50-a2v-isfahan-seo-20261010` and live on Host branch `release/phase50-a2j-hero-20260915`; Host worktree clean. Verified backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-113529-phase50-a2v-isfahan-seo`; cPanel StatsBar 1789/2000 MB and real 48/32 MiB reserve PASS. Source, `.env`, MySQL gzip and rollback script checksums pass; gzip valid; no migrations. Host public endpoints Home, Isfahan landing, robots and sitemap all HTTP 200. Independent workstation crawl: 64/64 sitemap URLs HTTP 200, unique title/description/canonical, indexable robots, Isfahan City+Service schema and Home discovery link PASS. Host-side full crawl encountered an HTTPS read timeout; independent public rerun passed. Google search currently returned no result; authenticated Search Console submission/indexing remains pending and is not guaranteed. Iran Post carrier API/tariff/credentials remain unverified and were not implemented. Current phase: A2V PRODUCTION_VERIFIED (runtime only); exact next: owner Search Console sitemap submission/URL inspection, then separate Iran Post contract/tariff gate. The release-branch documentation-only closure may advance GitHub tip beyond the deployed runtime SHA; do not mistake docs-only SHA for Host code.

## 2026-10-10 — Phase50.A2W Service SEO Local checkpoint
Owner requested broad Persian discovery for custom 3D printing, part restoration, idea-to-CAD, prototypes, jigs/fixtures and maquettes, especially Isfahan. Work is isolated at `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`, branch `release/phase50-a2w-service-seo-20261010`, based on GitHub docs tip `80e2672612fd0d8ea7b816fafd4731579fc18416`; canonical `D:\projects\3DPrintHub` dirty WIP remains untouched. A2W updates seven existing service pages, adds two service landings, factual prefilled links to the existing request form, sitemap/internal links and the verified Instagram `sameAs`. It does not mutate products/orders, DB/migrations, credentials, Instagram publishing, Host or Google Search Console.

Verification: 22 focused tests PASS; Django system check PASS with pre-existing optional Google OAuth/CKEditor warnings; migration check reports no changes; touched Python compile and diff-check PASS. A wider attempted run had one unrelated stale Product schema test expecting `AggregateOffer`; Product schema function is unchanged in the A2W diff, and ERR-50-051 records the mismatch. Commit `15d7c64980ff9a3cb0e78ffb4c09591613fcc340` was pushed, but its first guarded Host attempt stopped before backup/merge at a missing allowlist entry; ERR-50-052 records the exact failure. Host is verified unchanged at `dc229de53db652ffe76464431c7271e5fbc25fae` and clean. Owner screenshots show the root sitemap submissions as Success and homepage as indexed; they do not prove every service URL is indexed. Instagram Insights screenshot remains in processing state. Exact next: retest/push the allowlist correction, verify successor SHA, then rerun all fresh guarded A2W Host gates.

## 2026-10-10 — A2W Production verification / latest state
The corrected A2W release is PRODUCTION_VERIFIED on exact runtime SHA `5a1a6ea08abf6400661fbeb80dec03446500e158` (GitHub branch `release/phase50-a2w-service-seo-20261010`; Host branch remains `release/phase50-a2j-hero-20260915`). Host is clean. Dedicated router deploy passed the official StatsBar 1795/2000MB check, actual 48MiB and 32MiB reserves, MySQL identity and empty migration plan, checksum-verified source/env/full-MySQL rollback, ff-only promotion, checks, collectstatic and Passenger restart. Rollback path: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-120836-phase50-a2w-service-seo`; DB gzip and source/env/rollback checksums reverified after promotion.

Production smoke: both new service pages, `/sitemap.xml` and `/robots.txt` HTTP 200; each new page is present in sitemap and has unique Persian title/description, canonical, index/follow, Service JSON-LD and actual request-form link. Full sitemap public crawl 66/66 passed with unique title/description/canonical and no noindex sitemap entries; Home metadata/internal Isfahan link and Isfahan City+Service schema pass. No migration/DB write or Instagram post occurred. Google Search Console screenshots provided by owner show sitemap submissions Success and homepage indexed; owner should inspect/request indexing for the two new URLs, as sitemap inclusion does not guarantee indexing/rank. Instagram Insights screenshot was still processing. Next exact task: Search Console URL Inspection for both service URLs, then collect page index/performance data after Google re-crawl. Iran Google Business Profile is unsupported; do not promise a right-side business panel. Canonical dirty WIP remains untouched.

## 2026-10-10 — Home Hero raw template note hotfix
Owner reported that the homepage visibly prints `{# A home-page Hero ... #}` and duplicates it as images/slides change. Live HTTP inspection confirmed status 200 and six exact occurrences, each inside the six-slide Hero list; the production source line was a developer note placed inside the per-slide loop. Removed only that nonfunctional note and added a six-slide SSR regression. Product Hero links/images and schema boundaries remain unchanged; no product media, gallery, screenshot, DB, or image-selection code was touched. Local Hero regression 8/8, runner contract 4/4, Django check, no-migration check, Bash syntax and diff hygiene passed. Exact runtime SHA `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8` is on GitHub branch `release/phase50-a2w-service-seo-20261010` and Host branch `release/phase50-a2j-hero-20260915`; Host clean. Fresh quota 1801/2000 MB and real 48/32 MiB reserves passed. Full source/.env/MySQL/rollback checksums and DB gzip passed at `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-130050-phase50-a2w-home-hero-comment`; no migration or DB write. Independent live GET returned HTTP 200, zero note occurrences, six slides and six images. Status PRODUCTION_VERIFIED. Canonical dirty WIP preserved.
## 2026-10-10 — A2Y Persian service verticals Local checkpoint

Current isolated worktree: `D:\projects\.worktrees\3dprinthub\isfahan-seo-release-20261010`; branch `release/phase50-a2w-service-seo-20261010`; base SHA `1341502661deb154bdeefef49ff71d55fe2e5521`. Canonical `D:\projects\3DPrintHub` remains dirty user WIP and was not touched.

Added five service landing routes alongside the A2X studio-props route: custom figures, rare car parts, rare motorcycle parts, rare appliance parts and architectural maquettes. Each has Persian metadata/article sections, factual limitations, a request-form prefill and relevant catalog matching. Home, Isfahan services and sitemap link all six. Search synonyms include saved hashtags/technical notes; no Product data/tag assignment was changed. Equipment specifications are not to be disclosed on public pages. No Instagram publishing, credential access, database/migration, Search Console, Host or Production change.

Instagram project evidence corrected: app supports Buffer default Feed/Story and Direct Meta Graph API Feed/Carousel; secure credentials are resolved via Windows Credential Store. Phase A2S records real Buffer connection PASS. Current token was not revalidated and no Instagram API call/post was made here; Direct Meta account/app permissions remain separately unverified.

Verification: related Store/A2V/A2U/Hero tests 33/33 PASS; touched Python compile PASS; Django check PASS with existing optional Google OAuth and CKEditor warnings; `makemigrations --check --dry-run` reports no changes; `git diff --check` PASS. Production remains unchanged; latest documented runtime SHA is `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`. No commit/push/deploy yet. Exact next: final diff/allowlist review and release authorization; then exact-SHA GitHub/Host gates, public SEO smoke and owner Search Console inspection.
## 2026-10-13 — Social links footer-only correction / PRODUCTION_VERIFIED
Runtime SHA `90011a529c74875faeebdefd583781645939cddb` on the A2W release branch. Contact cards on Home remain; Instagram/WhatsApp shortcuts were removed from desktop and mobile headers; the single shared footer remains across page shells. Local HomePageTests 10/10, runner contract 7/7, Django checks, and live public smoke passed. Public HTML confirms only Home contact + footer links, with no header shortcuts; Instagram Organization schema remains. Host worktree clean.
## 2026-11-07 — Order #1 admin attachment 500 / LOCAL_TESTED
Production read-only investigation reproduced the 500: `OrderAttachment.extension` referenced `Path` without importing it while the admin rendered order attachments. The narrow import fix and two focused tests are implemented in isolated worktree `D:\projects\3DPrintHub-order-hotfix-prod-20261107` on `fix/phase50-order-admin-attachment-path-prod-20261107`, based on GitHub A2W release descendant `a082b66677fabcb0997cc9e3b34e9a5872de3ce3`. Tests 2/2, Django check, no-migration check, compile, deploy-runner syntax and diff hygiene pass; existing Django warnings remain. No Production data/source changed yet. Host baseline is `76f12e22c3ba62913ad0701abac986c9a7bbfb50` (Host branch label A2J, commit ancestry A2W); use only the new guarded runner and A2W GitHub branch. Next: commit/push this scoped fix, deploy from GitHub with source/env backup and no DB/media writes, render order #1 admin gallery read-only, verify URL, then document exact production evidence. Canonical Windows dirty WIP is untouched.

## 2026-11-09 — Service Order Admin Finance (LOCAL_TESTED; NOT DEPLOYED)
Isolated candidate branch `fix/website-order-finance-20261109` at `D:\projects\3DPrintHub-order-finance-20261109`, based on `d1f4ecc9`. Added order-level manual payment recording, quote discount/financial overview, pending and confirmed receipt handling, audit ledger via existing `Payment.mark_paid`, duplicate and overpayment protection, and admin price-edit controls after paid receipts. Tests: 14/14 passed (dedicated new finance tests + existing online payment suite); Django checks passed with known legacy warnings, no new migrations, `git diff --check` passed. Production stayed unchanged at observed Host SHA `29495708ac58c13fe600d998c7c23c0fcc4d8b80`. **Blocker:** historical totals currently depend on changing live material prices; add quote price snapshots and a verified adjustment policy before deployment. Next: review pricing invariants, add snapshot migration and backward-compatible roll-forward, integrate current Production ancestry and execute guarded deploy with full MySQL backup/rollback and UI verification. Do not update real order #1 before acceptance.

## 2026-11-09 — SERVICE ORDER FINANCE PRICE SNAPSHOT / LOCAL_TESTED
Isolated worktree `D:\projects\3DPrintHub-order-finance-20261109` on `fix/website-order-finance-20261109`: immutable monetary snapshot created on Quote `sent`/`accepted`, stored in additive Website migration `0025` (NO legacy backfill); admin receipt summary, manual payment ledger and overpayment/ref duplication protections; paid Payment/Quote financial inputs guarded and false `paid` order status blocked. READ-ONLY Production inventory on exact clean Host `29495708ac58c13fe600d998c7c23c0fcc4d8b80`: 1 Order, 1 draft Quote, 0 Website Payments (2026-11-09, must recheck before release). Local focused + website tests 65/65 PASS; Django check known warnings only. GitHub release ancestry currently ahead of previous candidate: host has five additional commits; candidate must integrate Host HEAD before release. Production source/schema/order/ledger remain UNCHANGED. Next: integrate the precise Host baseline, rerun full local tests/check/migration preflight, commit/push verified SHA, prepare scoped verified backup (source+env+full MySQL) and migration-safe guarded deploy; only then verify order #1 admin on the live host. Financial refund/credit-note workflow remains out of scope.

## 2026-11-07 — Order #1 protected image previews / PRODUCTION_VERIFIED
The initial admin 500 fix is live at `d1f4ecc9d5f69997df8ef6ddfc053c35cc40e04f`; order #1 now opens. All four reference photos and its STEP attachment exist; public `/media/` intentionally excludes `orders/`. Protected owner/staff image endpoints now serve the order gallery, inline previews and current-file links. Runtime code SHA `a8796c465e8139ee89e0f109350211e70bab1611` was promoted from A2W with verified source/.env backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261107-155548-phase50-order-admin-media-preview`; runner PASS, MySQL identity PASS, migration plan 0, all uploads present, Host clean. Local focused tests 6/6 pass. Authenticated browser verification after refresh: all four photos decode at 720x1280; 20 protected references; zero `/media/orders/` image/link references. No order, customer, database, or uploaded-file data changed; canonical checkout WIP remains untouched. Documentation-only closeout at `fecdb12439f1679f2c8d2f1d6146b1ab5d9692c8` stopped before backup/merge due to a shell `pipefail` false-negative. Runner was changed to use `git grep` on the exact baseline; retry the closeout from Host runtime `a8796c465e8139ee89e0f109350211e70bab1611`.

## 2026-11-09 — Financial Quote Snapshot / Production-lineage integration gate
Production SHA `29495708ac58c13fe600d998c7c23c0fcc4d8b80` was merged non-destructively into finance candidate via merge commit `b60203b0`. Four append-only documentation conflicts were resolved by retaining BOTH histories. Post-merge tests 69/69 PASS (finance, payments, website, secured order image preview). Django migration `website.0025_quote_pricing_snapshot` is additive and nullable, no backfill. New guarded runner `scripts/host/phase50_order_finance_snapshot_deploy.sh` has Git Bash syntax PASS, and enforces exact Host baseline+GitHub SHA+change allowlist; fail-closed production finance-count gate; full source/.env/MySQL checksum-backed rollback; exact single-migration plan; production admin draft/read-only smoke; public HTTP and clean-worktree checks. All production data remains unchanged; release is PENDING until guarded runner completes.

## 2026-11-09 — FINANCE HOST MIGRATION APPLIED, DRAFT-ADMIN SMOKE BLOCKED / HOTFIX PENDING
Production source reached `0368448385d7e49ba8200c2695b349772c51f323`, and additive `website.0025_quote_pricing_snapshot` migration applied successfully. Fresh full source/env/MySQL backup and checksums PASS at `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-175502-order-finance-pricing-snapshot`. The guarded deploy stopped before Passenger restart/public smoke because Django on Host rejected an argumentless `format_html` in draft quote summary. Existing finance records unchanged (1 draft Quote, 0 Payments, 0 Ledger). Local patch and six new admin regressions PASS; SHA-pinned no-migration hotfix runner prepared with fresh rollback requirement. **Do not report PRODUCTION_VERIFIED until follow-up runner verifies the live draft panel and public site at the exact new SHA.**

## 2026-11-09 — Production finance hotfix VERIFIED; Quote time-basis LOCAL_TESTED
Financial order admin and immutable Quote pricing are PRODUCTION_VERIFIED at source `3b6a74a7659a82f8dae440795afc90ee20c25d99`. The MySQL schema contains `website.0025_quote_pricing_snapshot`; full checksum-verified backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-182334-finance-draft-html-hotfix`; order #1 Django Admin GET rendered HTTP 200 in-process and showed the finance summary. No real payments were created; live order #1 remains a draft, qty=4, 200 print minutes, 20 g per piece, price=805000 Toman under the existing per-piece calculation. Local follow-up candidate `D:\projects\3DPrintHub-quote-time-basis-20261109`, branch `fix/website-quote-time-basis-20261109`, introduces explicit per-piece vs total-batch time, keeping default per-piece. The same draft would cost 325000 Toman ONLY IF the operator intentionally selects batch mode and saves it. New migration `website.0026_quote_print_time_scope` is additive; 80/80 local focused+website regressions PASS. Candidate has NOT yet been released; promotion must follow the SHA-pinned guarded runner with fresh source/.env/MySQL backup and read-only before/after invariants. Next: verify Bash runner, Django/no-drift, push exact SHA, guarded release and actual admin GET + public smoke; never silently alter order #1 basis or financial record.

## 2026-11-09 — Website Order finance and Quote time basis / PRODUCTION_VERIFIED
**Live Production runtime:** `df1be38355da6f3fa16ce5f480e5da81b5ae239a` on Host `release/phase50-a2j-hero-20260915`, clean worktree and no outstanding migrations. Guarded runner `scripts/host/phase50_quote_time_basis_deploy.sh` passed exact Host SHA/DB preflight, read-only Order #1 totals/zero-payments, SHA and source-delta allowlist, full verified `source-before.tar.gz`, `.env`, MySQL dump and checksums, ff-only, exact Website `0026_quote_print_time_scope` migration, Django checks, zero drift, actual Admin GET=200, batch what-if NO SAVE, Home/Store HTTP 200. New verified backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-184700-quote-time-basis`. Independent Host in-process Customer Quote GET=200 verifies draft-pending panel renders and final price table is hidden, with same per_piece total=805000, zero receipts/ledger and empty migration plan. Local regression: 80/80 PASS, Bash syntax PASS. **Actual Order #1 still quantity=4, weight=20g, 200-minute entered duration, per_piece default, subtotal/total 805000 Toman, no discount or receipt; its real financial data was NOT changed.** Optional batch calculation yields 325000 Toman only in memory; owner/operator must determine slicer time meaning before selecting `batch` on the live draft and accepting a quote. Current nearest open work: review discounts/refunds and formal credit-note flow with auditable approvals, plus preexisting CKEditor 4 security and in-memory realtime warnings. Documentation-only successor commit (if any) may be ahead of runtime SHA and should not be confused with deployed code.

## 2026-11-10 — Service order Catalog/finance/delivery integration / LOCAL_TESTED
Current **production** remains `df1be38355da6f3fa16ce5f480e5da81b5ae239a`, one draft Order #1 (805000 Toman, per_piece; zero payment/ledger) with previously verified 0026 time-basis migration. New clean isolated candidate `D:\projects\3DPrintHub-order-cycle-20261110` / `fix/website-service-order-cycle-20261110` started at clean documented `f4cceba2`, avoiding the unrelated dirty canonical Windows root. Source now ties Quote to the same active priced `store.MaterialColorOption` (material / brand / color) and PrintQuality, and reproduces Catalog Center's per-gram, print-hourly, supervision-hourly, preheat and assembly charges, including an explicit signed rounding adjustment needed to match Desktop rounded totals. Legacy no-Offer quote formula and confirmed immutable snapshots stay unchanged. Staff can record multiple cash/POS/bank receipts with finance approval; customer can submit partial bank transfer receipt and optional server-verified online gateway remains unchanged. A new `ServiceOrderDelivery` uses live Store shipping options and logs post/courier/pickup as dispatched or delivered only after accepted and fully settled invoice. One additive migration planned: website.0027, NO history rewrite. Local 22/22 focused tests pass including fractional Desktop parity, duplicate cash, stock checks; previous broad suite 95/95 passed before the latest rounding patch; complete regression still pending. DO NOT claim deployed until SHA-pinned guarded release validates exact host baseline, fresh source/.env/full-DB backup, single migration, zero ledger mutations and live Admin GET/public smoke.

## 2026-11-10 — Service-order full-cycle candidate LOCAL_TESTED / PUBLISH PENDING
**Production remains** clean on runtime `df1be38355da6f3fa16ce5f480e5da81b5ae239a` (Host migration 0025 and 0026 only), verified again via dedicated reverse management tunnel. New isolated branch `fix/website-service-order-cycle-20261110` now passes **97/97** broad local regression tests, including exact Desktop Offer decimal rounding, price-freeze, stock availability, admin POS/cash/bank partial receipts with unique cash POST key and gateway Verify isolation, customer partial card-transfer receipts and post/courier/pickup delivery restricted to fully settled accepted Quotes. Additive Website migration `0027_service_order_payment_delivery_catalog_offer` is schema-check clean. Bash guarded runner `scripts/host/phase50_service_order_cycle_deploy.sh` is syntax validated; after commit/push must verify target SHA, fresh source/env/MySQL backup, single migration, actual Order #1 price/ledger invariants, live read-only admin and public smoke. Do not report Production until those gates PASS. Remaining scope: finished Store ProductVariant reservation/price paths remain distinct from service Quote/filament Offer; customer-facing returns, refunds, credit notes still need separate implementation.

## 2026-11-10 — Website service invoice correction / refund ledger — LOCAL DEVELOPMENT
Baseline production remains exact SHA `b5687b8120ee8ec3cfe7ad68aa04a8c531cf1c95`, clean at last production verification, Website.0027 applied. New clean isolated source branch `fix/website-service-credit-refund-20261110` at `D:\projects\3DPrintHub-refunds-20261110` implements approved unique immutable credit notes, separate refund requests and external payout attestations, signed debit financial ledger, adjusted collectible due and net paid, admin actions, customer receipt history and finance reconciliation. No credit note or refund may modify the original Quote snapshot or historic paid Payment. No bank/pos/refund API call is made by the workflow. New Website migration 0028 is additive, not applied to production yet. Final comprehensive **129/129 tests PASS** after customer label compatibility and stale test-object correction, with legacy Website quote/payment and Store reconciliation suites; deployment from exact SHA remains pending. Use guarded release script with verified full backup and live read-only smoke; preserve actual Order #1 805000 and 0 money records. Do not claim deployed until exact source SHA, new migration, backup, and production checks PASS.

## 2026-11-10 — Store ProductVariant return and inventory refund workflow (LOCAL QA)
Live production at start of phase: clean SHA `e9a088cfe7fc3ebcdcde49e70e31b8f59709478e`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, Website.0028 and Store.0042 applied with zero pending migrations; actual 3,798 ProductVariants, one StoreOrder, one StorePayment, zero Store ReturnRequest or InventoryMovement; existing Website Order #1 draft 805000 Toman with no financial movements. Isolated candidate `D:\projects\3DPrintHub-store-rma-20261110` / `fix/store-variant-rma-20261110` implements one additive Store.0043: ReturnRequest quantity, immutable StoreReturnInspection tied to exact original variant and sale movement, StoreReturnRefund requested/completed/cancelled, immutable StoreReturnRefundLedger debit (external payout proof required). Customer ReturnRequestForm now requires a real order item and quantity, enforces remaining sold units under a StoreOrder lock, no double stock return; admin status dropdown disabled and replaced by review/inspect/request/confirm forms and original StoreOrder links; unauthorized buyer cannot impersonate staff. StorePayment admin no longer permits raw gateway payment approval or editing original receipts; StoreOrder shipping transitions require genuine paid status. Affiliate commission is reversed only with full physical return AND full financial payout, not for a partial RMA. Store finance reconciliation audits returned stock and cash with separate totals. No actual live order/payment/stock changed as part of local QA. Focused RMA+phase6+recon 42/42 PASS; broader test subset pending. Three pre-existing baseline Store test failures are independently reproduced on original e9a source: duplicate seeded shipping code test, old price breakdown expects 70k vs 60k, and an overbroad rendered HTML "Username" assertion. Do not treat those three as new RMA regressions; do not silently change pricing to make old tests green. Guarded one-shot deployment requires verified full source/env/MySQL backup, exact Store.0043, independent read-only Host finance and Admin GET checks. Production not yet changed for this phase.

## 2026-11-10 — Store ready-goods SKU returns and verified refund ledger / PRODUCTION_VERIFIED
**Host exact SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a` is CLEAN**, Store.0043 safely applied with only intended additive ReturnRequest.quantity/StoreReturnInspection/StoreReturnRefund/StoreReturnRefundLedger schema; zero pending migrations. Current ready-goods StoreOrder already used ProductVariant SKU pricing snapshots and reservation/sale movement, and now return requests are quantity-scoped to those sold items. Staff controls: review/approve/reject, physically receive/inspect, restock ONLY proven healthy units from previously recorded sales on the exact original Variant, propose refund against verified StorePayment, then independently attest actual external refund with unique proof to create an immutable debit. No automatic bank transfer, no fake paid flags, no old invoice rewrite. Buyer order page displays RMA status, quantity, stock disposition and refund proof. Partial RMA cannot reverse entire affiliate commission. Checkout/shipping status manual forgery guarded; StorePayment admin can no longer manually mark gateway successful or alter receipt original fields. Full source/env/MySQL backup with verified SHA256 and gzip: `/home/sfkilvrs/3dprinthub-deploy-backups/20261110-144004-store-variant-rma`. Store row fingerprints match before/after, preserving the actual 1 StoreOrder `payment_review` / `awaiting_review` / 945450 Toman, 1 StorePayment, 0 Store ReturnRequests, 0 InventoryMovements, 3798 Variants and no new refund rows. Previous Website Order #1 remains draft 805000 with zero service money. Live finance reconciliation `ok=True` no failures; admin RMA and public Home/Store/Admin Login GET 200. QA: focused42/42, final 176/176 relevant regression PASS; three unrelated pre-existing tests independently fail on earlier e9a code and remain tracked. GitHub later docs-only closeout may be ahead of actual Host runtime SHA; do not conflate. Subsequent scope: actual payout provider API, dual financial approval, warranty/replacement shipping labels and verified partial affiliate commission adjustments.

## 2026-12-07 — Phase50 A2S order admin media thumbnails
- Current scoped candidate worktree: `C:\Users\Emad-PC\.codex\worktrees\phase50-a2s-order-admin-thumbnails\3DPrintHub`, branch `codex/phase50-a2s-order-admin-thumbnails-release`, current source SHA `d0f83b634be4356e81abe73f5b238db7e870e3ab`. The isolated feature lineage starts at reviewed base `4d6a344d04bf073f4a47ac2cc4bc9b6b5c6bd496`, whose runtime parent is verified Production SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`.
- Bounds order admin image previews to 120x120 responsive thumbnails and caps the summary gallery at 480px with scrolling. Secure preview/download route contracts remain intact.
- A staff role with `change_order` but no `view_order` was getting 404 from protected preview endpoints even though Django Admin allowed order editing. The shared order-file authorization now accepts either permission for staff; customer ownership remains unchanged. Regression suite 9/9 PASS (five media-preview access cases plus four thumbnail cases); Django check PASS with known Google-membership/CKEditor4 warnings; diff hygiene PASS. No DB/media/Production mutations.
- Draft PR #68 is open and GitHub reports mergeable; obsolete PRs #66 and #67 are closed unmerged. Latest commit adds the least-privilege order file preview fix; Production is unchanged.
- Fresh cPanel read: 1,998.25 MB / 2,000 MB used, maximum-allotment warning; deployment-backups 545.81 MB; `.trash` 72.37 MB; MySQL 43.84/43.84 MB. Full rollback backup and deployment remain blocked by capacity.
- Two old backup folders are pending action-time deletion confirmation: `20260923-225920-a2z-625-prepublish` and `20260924-113619-a2z-phase1-accepted`. Neither was deleted. Next: restore sufficient quota, reverify Host baseline, then guarded deploy and Production smoke.
## 2026-12-07 — Phase50 A2S order media + watchdog continuation / IN_PROGRESS

Current Production was rechecked read-only through the dedicated 3DPrintHub router: Host `sfkilvrs@nphost4.parsblog.com`, root `/home/sfkilvrs/3dprinthub`, clean branch `release/phase50-a2j-hero-20260915`, exact SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`, MySQL `sfkilvrs_EmiAdmin_3dprinthub`, pending migrations `0`, Order #1 has four reference photos and one attachment and all files exist. The cPanel one-minute watchdog cron entry exists, but its log timestamp remained `2026-11-29 16:09:12 +0330`; the detached bridge/SSH launch commands did not close inherited fd 3, which can retain the cron `flock`. Local bootstrap now closes fd 3; its regression is 3/3 PASS. This root cause is strongly indicated by the code path and log staleness; post-deploy watchdog advancement is still required to prove recovery.

The order-admin thumbnail/permission fix remains in draft PR #68; Production source has not changed. The guarded runner is pinned to the exact Host identity and baseline above. Local targeted regressions pass 9/9; runner contract 5/5; watchdog contract 3/3; Django system check passes with known Google-membership and CKEditor4 warnings; migration drift check, Python compile, both Bash syntax checks, and `git diff --check` pass. The new full rollback requires a source archive (Host baseline archive estimate 17,106,116 bytes), `.env`, and a full MySQL dump (recent valid dump about 4.1 MB). After the owner's requested removal of two old backups, the last cPanel quota read was 1,934.36/2,000 MB used, about 65.64 MB free; verify quota and reserve immediately before backup creation. Retained rollback `20261110-144004-store-variant-rma` remains intact. No database, uploaded media, customer/order, or secret values were changed.

Canonical `D:\projects\3DPrintHub` dirty WIP remains untouched. Active isolated worktree: `C:\Users\Emad-PC\.codex\worktrees\phase50-a2s-order-admin-thumbnails\3DPrintHub`, branch `codex/phase50-a2s-order-admin-thumbnails-release`, starting SHA `09dfe4ac274ff564bbc79204ef6d773a9001ffc5`. Exact next task: finish fail-closed runner/docs, verify GitHub PR target and checks, then proceed only through the dedicated router with verified full rollback and read-only post-deploy checks.


## 2026-12-07 — Phase50.A.2U order journey wizard
- Status: `LOCAL_TESTED`; Production is unchanged.
- Exact production baseline used for the isolated release worktree: `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4`, branch `release/phase50-a2j-hero-20260915`; Host database is MySQL with migrations through `website.0028_service_credit_refund_ledger`.
- Root cause of order #1 not showing a wizard: the live Host revision has no order-journey implementation or migration; the prior local prototype was not part of this deployed revision.
- Implemented in isolated branch `codex/order-journey-inline`: seven numbered, editable/audited stages; inline progress in the existing Django Order change form; customer-owned order timeline and owner-scoped response/address actions; migration `website.0029_phase50_a2u_order_journey` conservatively seeds existing orders (accepted quote proves only quote approval; only explicit `done` closes all stages).
- Extra-payment actions are blocked until a ledger-backed adjustment/allocation flow exists; journey edits cannot alter frozen quote totals or historical payment capacity.
- Final local verification after corrections: website plus focused journey suites 41/41 PASS, migration drift check reports no changes, Django check PASS with known Google OAuth/CKEditor4 warnings, `git diff --check` PASS.
- No Host write, backup, migration, commit or deployment has been performed. Remaining work: finish diff review, commit/push this exact branch, then satisfy Host tunnel, fresh backup/quota and rollback gates before any deployment; Production verification remains required.
- Exact next task: complete scoped source/doc audit and GitHub-first delivery; recheck Host rollback quota before considering deployment.


## Phase50.A2U deployment checkpoint (2026-12-07)

The seven-stage order journey implementation is locally tested (42/42 website tests). A dedicated Host runner now verifies the exact Production baseline, GitHub target lineage, allowlisted file delta, fresh cPanel headroom, source/env/MySQL backup checksums, and the sole pending migration. Production remains unchanged; do not run the runner until the PR is merged and a fresh cPanel quota value is supplied. The previous A2S backup is not a rollback for current source/DB because its source archive is from 0ae8d while current Host is a547a.

## Phase50.A2U order journey - Production verification (2026-12-07)
- Status: `PRODUCTION_VERIFIED` for the admin order wizard rollout. GitHub Production branch `release/phase50-a2u-order-journey-base-20261207`, deployed SHA `c65aef33a2903c6f555a5a00cbe8684fc9130ce5`.
- Production Host: `nphost4.parsblog.com`, account `sfkilvrs`, application `/home/sfkilvrs/3dprinthub`; deployment used the dedicated 3DPrintHub project route.
- Rollback package preserved at `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-182416-phase50-a2u-order-journey`; source, environment and MySQL checksums plus gzip/archive integrity verified.
- MySQL migration `website.0029_phase50_a2u_order_journey` is applied; post-deploy migration plan is empty and `makemigrations --check --dry-run` reports no changes. Order #1 has seven ordered journey stages.
- Passenger restart completed. Live `/admin/website/order/1/change/` visibly shows the wizard: stages 1-2 completed, stage 3 current, stages 4-7 remaining, with the admin edit/progress link.
- Verification: website/focused journey tests 42/42 PASS (local), deploy runner contract PASS, Django check PASS with existing CKEditor4 and in-memory realtime warnings, live admin page verified after reload.
- Known limitation: extra-payment journey actions remain disabled pending ledger-backed allocation. Customer order timeline was not separately browser-verified in this release step.
- Exact next task: separately verify the customer-owned order timeline/actions without changing payment, address, or delivery data.


## 2026-12-07 — Phase50.A2U delivered-order progress correction (IN_PROGRESS)
- Live read-only audit at Host SHA `c65aef33a2903c6f555a5a00cbe8684fc9130ce5` confirmed Order #1 is `paid` with authoritative `ServiceOrderDelivery.status=delivered` at `2026-11-14 18:17:01.772537+00:00`, while journey stages 3–7 were incorrectly in progress/pending.
- Root cause: initial conservative legacy mapping only considered accepted Quote / `Order.status=done`; it ignored the separate service-delivery record.
- Local fix: delivered records map to all seven completed stages; migration `website.0030_reconcile_delivered_order_journey` reconciles all non-cancelled delivered orders, records an audit event, and sets the final timestamp only from `delivered_at`. No fabricated timestamps or payment/order mutations.
- Verification: 43/43 website + journey tests, focused deployment-runner contract, Python compile, Bash syntax, Django checks, migration drift and `git diff --check` pass. Existing Google OAuth, CKEditor4 and realtime warnings remain.
- Production is still at `c65aef...`; correction deploy is pending GitHub release and guarded Host runner. The existing current rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-182416-phase50-a2u-order-journey` checksum and archive checks pass. cPanel StatsBar is stale at 2020/2000 MB; a post-cleanup 64 MiB allocated+fsynced+removed probe passed.
- Exact next task: publish the scoped 0030 correction, run `scripts/host/phase50_a2u_delivery_reconcile_deploy.sh`, then verify Order #1’s admin wizard shows all seven complete and step 7 timestamp equals the delivery record.


### Quota gate refresh — 2026-12-07
cPanel StatsBar refreshed after cleanup and now reports 1948/2000 MB (about 52 MB remaining), replacing the earlier stale 2020 MB count. The 64 MiB canary used before refresh is historical evidence only. Deployment runner is narrowed to a fresh 48 MiB allocate+fsync probe after Git fetch, followed by a checksummed rollback capped at 28 MiB. Production still remains at `c65aef...`; no migration has run.


## 2026-12-07 — Phase50.A2U delivered-order wizard correction / PRODUCTION_VERIFIED
Production runtime is `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15` from GitHub release `release/phase50-a2u-order-journey-base-20261207`; migration `website.0030_reconcile_delivered_order_journey` is applied. Order #1’s authoritative delivered record (`2026-11-14 18:17:01.772537+00:00`) now renders all seven journey stages as completed in the authenticated live admin change page after reload. The admin wizard is present inline with its edit/progression link. No order, quote, payment, address, customer or media data was changed by the reconciliation beyond the journey stage/audit records.

Evidence: 43 relevant website tests passed; deploy-runner safety contract, Python compile, Django checks, migration drift, Bash syntax and diff hygiene passed. Existing optional Google OAuth, CKEditor4, in-memory realtime and Host MySQL conditional-unique warnings remain. Guarded GitHub-first deployment passed its 48 MiB fresh quota probe, source/environment/full-MySQL checksummed rollback and gzip integrity checks, exact MySQL identity/migration plan, ff-only promotion and Passenger restart. Rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-185959-phase50-a2u-delivery-reconcile` (total 21,290,128 bytes, within 28 MiB cap).

Current Host runtime SHA was verified by the successful deploy runner; live browser verified the Admin form and all seven states. Customer-facing wizard visibility has not yet been verified. Extra-payment actions remain blocked pending ledger-backed allocation. Exact next work: separate customer-owned Order #1 timeline review without submitting forms or changing customer/order data; then continue only the next owner-authorized phase.
## 2026-12-14 — Store checkout ZarinPal implementation in progress
- Worktree: `C:\Users\Emad-PC\.codex\worktrees\zarinpal-store-20261214\3DPrintHub`, branch `codex/phase50-store-zarinpal-20261214`, current HEAD `327eb4096c5f44d4d5cca3d1e5d5dd35f0f380c2` on base `ffacd85efb97a056d5065207e02b9afaf02b0c25`. Draft [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) is open; GitHub reports mergeable, no CI runs reported; merge/deploy pending.
- Added StorePayment callback token migration `store.0044`, gated online checkout choice, start/callback endpoints, server-side ZarinPal verification, idempotent fulfillment finalization, provider payload redaction, and paid-order invoice link. Bank transfer remains available. Site settings now show a safe gateway-readiness status without displaying merchant secrets; StorePayment Admin labels ambiguous requests for operator attention.
- Verification: 28 tests across the existing quote gateway/provider and Store gateway suites passed; payment Admin and SiteSetting GET smoke tests passed; migration check reported no model drift; Django check passes with existing CKEditor and in-memory realtime warnings.
- Production unchanged. Merchant credentials have not been read or edited; no real charge, refund, merge, or deployment occurred. The three payment Admin URLs shown as HTTP 500 in owner screenshots did not reproduce on the local release-base route smoke test. cPanel Errors was read on 2026-12-14 and contained restart markers only, with no correlated traceback; root cause remains unknown. Disk Usage still shows rounded 1.93/1.95 GB (99.05%) and warns figures may lag; estimated ~31.8 MB was recovered but the exact post-compaction quota remains unverified. Do not deploy until the exact quota reserve gate passes.
- Active phase: payment/store rollout and Admin quality remain `IN_PROGRESS`, not accepted. The reconciliation/customer recovery and receipt-status patch is now in the local candidate; see the following entry for its test evidence. Exact next task: final hygiene gates, then commit/push and update PR #82; continue browser QA and Host evidence/quota recovery before any deployment planning.

## 2026-12-14 — StorePayment 500 reverified; rollout blocked by dedicated tunnel
- Owner reported `/admin/store/storepayment/`; authenticated Production browser re-opened that exact URL and displayed `Server Error (500)`. The preceding read-only Host investigation had identified the `date_hierarchy`/MySQL timezone-table failure affecting StorePayment and other finance/admin changelists; the local fix is present in Draft PR #82, not Production.
- Re-ran the isolated candidate regression on Django 6.0.7: 46 related Admin, checkout, provider, and gateway tests PASS; `manage.py check` PASS with existing optional Google/CKEditor warnings; `makemigrations --check --dry-run` reports no changes; `git diff --check` PASS.
- Tried the only permitted Host route, `project-host.ps1 -Project 3dprinthub -Health`; the bridge closed the transport before returning health. No alternate Host route was used. Therefore no new Host traceback or state was collected and no Production change/deploy was performed.
- Settings link: `/admin/website/sitesetting/2/change/` (section «پرداخت»). Live payment configuration currently has online payment unchecked and no Merchant credential configured; nothing was edited. This confirms ZarinPal is not provisioned/active in the live application. The Merchant ID is not shown or stored by the Admin form.
- The user also reports other failing pages but did not yet provide their exact URLs. The authenticated live command center itself loaded and showed current operational links/metrics. Verify additional reported URLs individually after the tunnel/browser route is stable; do not mark the broad error set fixed from the local test suite alone.
- Exact next task: recover and verify the dedicated 22024 tunnel, gather correlated read-only errors and current Host identity/quota, then push/merge/release the tested PR through GitHub with verified rollback capacity and re-check `/admin/store/storepayment/` plus every supplied failing route. Continue the separate Admin operational checklist/wizard for unresolved site setup items after the production error boundary is restored.

## 2026-12-14 — Live Admin payment setup review and PR checkpoint
- In the authenticated Production browser, inspected `/admin/website/sitesetting/` and the existing SiteSetting change form. The configuration is already split into tabs including a dedicated «پرداخت» tab; the payment fields are card destination, deposit percent, online-payment switch, provider, display title and minimum amount. Live UI currently reports the online-payment switch unchecked (disabled). No values were edited and no form was submitted; credential values were not inspected.
- Refreshed PR #82: it remains Draft/Open/MERGEABLE, base `release/phase50-a2u-order-journey-base-20261207`, head `d474b8bffc2a1291f08bba7b7e5be5bc06d17348`, with no CI checks. Updated PR description to distinguish the tested code commit `2d8ef3b8108e1f68e0907191425b9c7075baf644` from the docs-only latest head.
- Browser showed the incumbent SiteSetting UI is tabbed, while the general SiteSetting changelist exposes dense technical columns and labels. Follow-on Admin wizard/IA work remains separate from the payment Admin 500 repair and needs its own scoped local phase.
- Production was not changed. No live charge, credential access, settings mutation, migration, merge, or deployment occurred. Exact next task: continue isolated Phase50 Admin onboarding/workflow improvements and authenticated browser audit, then separate sandbox checkout/UAT from any live-money activation.

## 2026-12-14 — Payment Admin root causes identified; local correction tested
- Active worktree: `C:\Users\Emad-PC\.codex\worktrees\zarinpal-store-20261214\3DPrintHub`, branch `codex/phase50-store-zarinpal-20261214`, pushed exact head `2d8ef3b8108e1f68e0907191425b9c7075baf644`; Draft [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) is open and mergeable. Its description now contains the new diagnosis and 46-test evidence; GitHub reports no CI checks for this branch.
- Fresh authenticated browser GETs: `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, `/admin/store/storepayment/` = HTTP 500; `/admin/website/sitesetting/` = HTTP 200.
- Read-only Host reproduction identified the main cause: MySQL `CONVERT_TZ()` for `Asia/Tehran` returns `NULL`; Django's timezone-dependent `date_hierarchy` raises a ValueError. Two additional changelist render bugs were found and fixed locally: StoreOrder bound display signature and ProductionJob number formatting.
- Local correction replaces all 13 affected Admin date hierarchies with the built-in date-range filter and repairs both displays. Host in-process simulation against the real DB, with these changes held in memory only, rendered all 13 affected changelists HTTP 200. No Host files/settings/MySQL/financial/customer data were modified.
- Verification: 46 related Admin/ZarinPal/Store tests PASS on Django 6.0.7; Django check PASS with optional Google/CKEditor warnings; migration check = no changes; compile and diff hygiene PASS. No real charge, merchant secret access, migration or Production deploy.
- Production is unchanged at Host `ffacd85efb97a056d5065207e02b9afaf02b0c25`; Host migration plan is empty. Nominal cPanel space is not accepted as a rollback reserve; retain the deployment gate. Live-money activation remains separately gated.
- Exact next task: inspect the remaining Admin order/settings/catalog workflows, then continue responsive RTL checkout/Admin QA and the ordered wizard/UI phases. Deploy only from approved GitHub through the dedicated tunnel after the repository's fresh quota and rollback gates pass.
## 2026-12-14 — Phase 50.A.3 Store payment reconciliation (LOCAL_TESTED / GITHUB_PENDING)
- Isolated branch `codex/phase50-store-zarinpal-20261214`, tested source commit `2b0a564389d5783b1df3f88f29e5419c1500459b` on top of GitHub checkpoint `232393a3ca89cfb980dde2f955545aedfce5a3d3`; this source/doc commit is local and ready to push. Canonical `D:\projects\3DPrintHub` owner WIP remains untouched.
- Candidate adds customer-owned re-verification of a saved ZarinPal Authority, Admin operator reconciliation, verified late-payment financial exception handling for terminal orders without changing their order/payment status, accurate receipt-review messaging, stale receipt resubmission protection and immutable separation of Gateway/bank-transfer ledger entries.
- Verification: focused payment/checkout suite 40/40 PASS; included `store.0044` migration. Final `manage.py check`, migration drift, Python compile and `git diff --check` are being rerun after latest edits; existing Google OAuth, CKEditor4 and in-memory realtime warnings were observed during tests.
- PR #82 remains Draft/open at checkpoint `232393a3…`; the 28-test figure in its current description is checkpoint evidence, not evidence for source commit `2b0a564…`. PR #80 library files were selectively copied and committed at `2b0a564…`; the PR #80 branch itself remains divergent and was not merged wholesale. Its divergent branch/base and operational placeholder docs were not wholesale merged.
- Fresh cPanel UI shows 1,937.02 MB used of 2,000 MB (about 62.98 MB nominal free) and explicitly warns the figures may be stale. Directory table lists `3dprinthub/` 818.23 MB, deploy backups 531.66 MB, virtualenv 274.15 MB, and public_html 193.30 MB. This is not sufficient proof of safe rollback/deploy reserve.
- Fresh cPanel Errors view shows only Passenger restart INFO markers, latest visible 2026-12-14 12:17:32. Read-only Host inspection found 3,588 archived `ImportError` occurrences for `filament_sync_view`, while the current Host Git/source both define it at line 466; the archive has zero literal matches for the reported payment Admin paths. This suggests a historical/runtime import-state mismatch but does not correlate to the payment 500. Root cause remains unresolved. Production source/database/credentials remain unchanged; no live charge, refund, merchant activation or payment-state mutation.
- Exact next task: finish the full 40-test candidate regression and hygiene gates, commit/push code plus selected reference docs, update PR #82 evidence, then continue Host traceback/quota recovery and Admin/order browser QA. Production rollout remains gated.

## 2026-12-14 — Payment Admin fix and ZarinPal configuration status
- Dedicated tunnel health PASS. Production identity is `release/phase50-a2j-hero-20260915 @ ffacd85efb97a056d5065207e02b9afaf02b0c25`; worktree has only preserved untracked `stderr.log.20261214.gz`. Migration plan is empty.
- Live root cause confirmed: missing MySQL timezone tables make `CONVERT_TZ()` return NULL; Django date-hierarchy changelists then raise `ValueError`. Related profit display issues were fixed in the same scoped Admin boundary.
- Hotfix worktree: `C:\Users\Emad-PC\.codex\worktrees\storepayment-admin-hotfix-20261214\3DPrintHub`, branch `codex/storepayment-admin-hotfix-20261214`, based on exact Production SHA. Focused Admin tests 6/6 PASS; all 13 affected changelist routes render HTTP 200 in regression coverage. Python compile, Django check, `makemigrations --check --dry-run`, and `git diff --check` PASS. Known optional Google/CKEditor and in-memory realtime warnings are pre-existing.
- Related payment integration suites on the existing isolated candidate: 46/46 PASS. This does not constitute Provider sandbox or Production checkout UAT.
- Fresh masked Production state: 1 SiteSetting row, site online switch `True`, required merchant ID unset, environment gateway `False`, Sandbox `True`, effective gateway readiness `False`. Site settings do not accept secrets; the gateway reads `ZARINPAL_MERCHANT_ID` from Host `.env`. `ZARINPAL_ACCESS_TOKEN` is not used by current adapter.
- cPanel UAPI: 2,045,063,168 / 2,097,152,000 bytes used (~49.65 MiB nominal free). Same-phase rollback source and DB snapshots differ; no valid backup removed. Deployment remains blocked by required reserve/full-backup capacity. Production code/config/database are unchanged.
- Exact next: submit the isolated no-migration Admin hotfix for the Production release base; obtain safe quota headroom while preserving rollbacks; deploy through the dedicated guarded route and verify the failing Admin URLs. Then accept merchant ID only via a masked Host input, retain Sandbox, and perform authorized sandbox request/callback/receipt/fulfillment UAT. Keep live charges off.

## 2026-12-14 — Payment/Admin release preparation continued
- Active worktree: `C:\Users\Emad-PC\.codex\worktrees\zarinpal-store-20261214\3DPrintHub`, branch `codex/phase50-store-zarinpal-20261214`; Host and dedicated 22024 route reverified healthy at baseline `ffacd85efb97a056d5065207e02b9afaf02b0c25`.
- Added `scripts/host/phase50_a3_store_online_payment_deploy.sh`, pinned to the exact Host identity/baseline and release branch. It enforces allowlisted GitHub delta, real quota reserve probes, checksummed source/.env/full-MySQL rollback, 28 MiB backup cap, 16 MiB post-backup headroom, exact Store.0044 plan, sandbox/live-payment guards, payment/order state preservation, and read-only 13-list Admin render smoke. It includes a separately invoked source/schema rollback script and preserves the known Host stderr artifact.
- Added runner contract self-test and a direct RequestFactory render regression for all 13 affected Admin changelists. Full related Local regression: 47/47 PASS. Python compile, runner self-test, and `git diff --check` PASS. Bash syntax check could not run because this Windows workstation has no installed WSL distribution; no shell was executed on Host.
- PR #82 is still Draft pending the latest tested changes; no CI statuses are available. Production has not been mutated. Latest cPanel UAPI free reading is about 49.63 MiB; only live real-reserve and backup gates can determine whether deployment is feasible.
- Merchant remains unconfigured (`ZARINPAL_MERCHANT_ID` unset); global payment gateway stays disabled and Sandbox enabled. No real payment operation or secret access.
- Exact next task: commit/push runner, tests and docs to PR #82; update PR evidence, then merge to the authorized release branch and invoke the guarded runner via `project-host.ps1 -Project 3dprinthub`. If quota or rollback gates fail, stop before promotion/migration; if deployment passes, verify Admin routes, configure the secret via masked prompt and conduct Sandbox UAT.

## 2026-12-14 — Phase 50.A.3 deployed; Admin payment routes verified
- PR #82 merged. Production branch `release/phase50-a2j-hero-20260915` is at `73087f04adff86a07aaaaf84c79cc0c357015227`; exact GitHub release branch was fetched and fast-forwarded through the dedicated 22024 route.
- Runner passed real 48/32 MiB account-quota reserve probes. Verified full source/.env/MySQL backup at `/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment` (21,317,527 bytes; SHA256 manifests and gzip integrity passed; 51,367,936 bytes free after backup). No old backup was deleted.
- Applied only `store.0044_storepayment_callback_token`; migration plan is empty. Callback tokens are non-null/unique. Existing payment remains `awaiting_review` and order remains `payment_review`; no financial data/state changed. Host worktree is clean except the preserved `stderr.log.20261214.gz` artifact.
- Deployment smoke rendered 13 finance/order/source Admin changelists HTTP 200 and public `/` and `/store/` HTTP 200. Authenticated browser separately verified `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/website/sitesetting/` now render. Payment settings direct link: `https://3dprinthub.ir/admin/website/sitesetting/2/change/#phase49-admin-panel-5`.
- Post-deploy configuration is masked: SiteSetting online-payment switch true, global gateway `False`, Sandbox true, Merchant ID not configured. Online checkout remains safely unavailable until the owner provides the merchant identifier through an approved masked secret-entry channel. No credential was read, no real payment was initiated, and no Sandbox transaction was run.
- After deployment a fresh 16 MiB allocate/fsync/remove probe passed. cPanel UAPI continued to report 51,367,936 bytes free; this reported figure was not treated as conclusive by itself.
- Remaining: securely configure Merchant ID, complete sandbox request/callback/receipt/fulfillment UAT, then inspect additional pages only if their exact failing URLs are supplied. Keep real charges disabled.
## 2026-12-15 — Late verified callback reconciliation fix

- Fixed the service quote callback race: a successful provider Verify arriving after its Order was cancelled now stores the provider reference and `verified_order_terminal` evidence, leaves Payment pending for Finance, creates no ledger entry, and preserves the cancelled Order.
- The new regression failed before the fix and passed afterward. Combined payment/Admin/Store suites: **52/52 PASS** on Django 6.0.7 with in-memory SQLite, including temporary Verify failure/retry with no premature ledger credit and rejected Verify with no ledger credit. Django check passed with the existing CKEditor 4 and in-memory realtime warnings; migration check reported no changes; Python AST syntax and `git diff --check` passed.
- No schema, Production, real payment, customer data, or protected Windows application paths were changed. PR #84 remains the isolated implementation branch; exact SHA will be recorded after commit/push.


## 2026-12-15 — Settlement-boundary cancellation regression closed

- In the isolated `codex/zarinpal-sandbox-uat-status-20261214` worktree, fixed the race where an Order could be cancelled after the callback's post-Verify check but before the separate payment settlement transaction. The settlement boundary now preserves the verified provider reference for Finance reconciliation, leaves Payment pending, writes no ledger credit, and preserves terminal Order status.
- Added regression `test_order_cancelled_between_callback_check_and_settlement_requires_reconciliation`; it passed individually and in the combined payment/Admin/Store suite. Combined suite result: 53/53 PASS on Django 6.0.7 using an in-memory SQLite test database. Django reported existing warnings for empty Google OAuth credentials, unsupported CKEditor 4.22.1, and in-memory realtime channels.
- No real provider transaction, Production setting, database, customer record, backup, or protected Windows application/dependency was accessed or changed. No Remote Desktop.
- Exact next task: push this code/test/documentation change to PR #84, refresh GitHub status and review evidence, then continue remaining payment lifecycle and G0-G6 acceptance. Production payments remain disabled.


## 2026-12-15 — ZarinPal shared adapter and payment race fixes

- Added reusable provider contracts and ZarinPal adapter at `shared/payment_gateways/`, with backward-compatible `website.payment_gateways` aliases. Explicit `ZarinPalConfig` lets another Django site use the provider code without reading this site's settings. Code source commit: `9133ee4df31abd67cce58ff4d866a9fe18a7dd5d`.
- Added `docs/integrations/zarinpal/` with reusable setup guide, safe blank environment sample and CSV acceptance matrix; linked the new capability in project docs/registry. Guide documents the actual admin routes, configuration split, software/dependency versions, infra, response codes, tests and site-specific integration boundary.
- Closed two additional service-payment races: cancelled Payment cannot be revived by a late successful Verify, and an active Verify is not expired based only on old attempt creation time. Unresolved terminal success/timeout remains blocked for new charges and goes to reconciliation; no ledger credit/automatic fulfillment.
- Focused payment/Admin/Store suite: 56/56 PASS on Django 6.0.7 with an in-memory SQLite database. Existing Google OAuth empty-credential, CKEditor 4.22.1 and in-memory realtime warnings remain. No schema change, real payment, production setting, customer data or protected Windows application/dependency was touched.
- Official ZarinPal docs page returned no readable text to the web fetcher on 2026-12-15. Endpoint and response contract remain `VERIFY_REQUIRED` for future integrations; verify the vendor documentation and merchant panel before reuse.
- Exact next task: review/publish PR #84 and continue the remaining G0-G6 acceptance matrix. Production gateway stays disabled; Host quota/rollback gates remain outstanding.

## 2026-12-15 — Admin gateway safety follow-up (LOCAL_TESTED / NOT DEPLOYED)
Owner clarification: Merchant ID and gateway settings are entered only through Admin UI; the source/config file is not the credential-entry path. The regular form refuses enabling non-Sandbox payments; a separate authorized Live activation flow is not yet implemented. Every new service/store attempt stores encrypted Merchant/Sandbox/currency snapshot for later Verify, independent of subsequent Admin edits. Added migrations website.0032 and store.0045. Focused Admin/service/store tests: 50/50 PASS; Django check and migration-drift check pass with known optional warnings. Legacy attempts without a snapshot keep compatibility through current configured gateway; new attempts always carry a snapshot. Production unchanged; Host quota prevents deploy.

## 2026-12-15 — Encryption rotation and Admin audit follow-up (LOCAL_TESTED / NOT DEPLOYED)
- Payment credential decryption now accepts Django `SECRET_KEY_FALLBACKS` during planned key rotation; newly stored values always use the current `SECRET_KEY`. Runbooks now state how to retain the old key temporarily and remove it after re-encryption.
- Admin change history records only actual changed settings, with a generic credential changed/cleared marker; it never includes Merchant ID values. Regression added for rotation and audit precision.
- These changes follow the same PR #84 branch. Production unchanged; deployment still requires increased cPanel quota and verified rollback reserve.
Verification refresh: after key-rotation fallback and precise audit changes, Admin/service/Store focused suite passed 51/51; `manage.py check` passed with existing warnings, migration drift none, `git diff --check` passed.
## 2026-12-15 — Admin-entry and reusable ZarinPal kit follow-up
- Owner confirmed Merchant ID and gateway settings must be entered only from the Admin page like the supplied screenshot. PR #84 implements `/admin/website/sitesetting/payment-setup/`; the dedicated Production browser check currently redirects that route to `/admin/`, so it is not deployed/usable there yet. No form was submitted and no credential was entered.
- Reusable guide was corrected so the adapter receives decrypted Admin-stored settings in memory; the sample env file no longer contains a Merchant ID field. Target site must implement authorized Admin input, encrypted server-side storage, per-attempt config snapshots, and its own order/receipt/ledger/fulfillment integration.
- PR #84 is Draft/open/mergeable at `696c9b3f7b969746d4d8e0a0f5f4605f576d3850`. The documentation-only follow-up passes `git show --check`; no CI checks are reported. Runtime tests were not rerun because this worktree has no pinned Django 6.0.7 environment (available global Python 3.12 has Django 5.2.16; Python 3.13 has no Requests).
- Dedicated Host route Health and identity pass. Host remains `release/phase50-a2j-hero-20260915 @ 73087f04adff86a07aaaaf84c79cc0c357015227`, retaining `stderr.log.20261214.gz`. A fresh quota read could not be completed: cPanel HTTPS by loopback failed certificate hostname validation, and account-level UAPI CLI refused setuid as a normal user. Last successful exact quota remains the prior recorded ~27.8 MiB free, below deploy reserves; treat fresh quota as unverified. No Host mutation, backup deletion, deployment or payment setting change.
- Exact next: recover a valid read-only quota report through the dedicated Host route/cPanel authenticated interface without bypassing certificate verification; preserve backups. Keep PR #84 unmerged/deployment gated until the payment candidate's required review, quota and rollback gates pass. After deployment, enter Merchant ID through Admin, verify Sandbox checkout/callback/receipt/fulfillment, then implement the separate Live activation workflow and continue G0-G6.
## 2026-12-15 — Independent payment security review fixes
- Read-only review of the full PR #84 diff identified two gaps: the regular Admin form accepted Sandbox-off settings when the gateway checkbox was also off, and re-entering the same Merchant ID did not re-encrypt it after Django `SECRET_KEY` rotation.
- Candidate now rejects Sandbox-off in every ordinary settings save and explains that Live requires its separate flow. Re-entering the same Admin credential always encrypts it with the current key; blank still preserves and explicit clear still clears. Added regressions for both.
- Relevant security/key-rotation docs updated. With pinned Django 6.0.7 and isolated in-memory SQLite, Admin settings regressions pass 11/11 and combined payment/Admin/Provider/Store suite passes 60/60. `manage.py check`, migration drift and `pip check` pass with known Google OAuth/CKEditor/Realtime warnings; no credential entry, Production change, or live payment.

## 2026-12-15 — Final-delivery continuation and live route recheck
- Payment code candidate was validated at `300ec6a23461695cd45c1276ba1f2000ef53e7c2`; final-delivery and owner-precedence docs are committed on the same PR #84 branch. PR #84 remains OPEN/Draft, no CI checks are reported, and no reviewer approval exists; its exact current head is the live GitHub PR ref. Production remains on `73087f04adff86a07aaaaf84c79cc0c357015227`; no merge, deploy, migration, payment setting, database, backup or customer data changed.
- Dedicated 3DPrintHub router health passed. Read-only Host identity is still `/home/sfkilvrs/3dprinthub`, `release/phase50-a2j-hero-20260915 @ 73087f04adff86a07aaaaf84c79cc0c357015227`; preserve `stderr.log.20261214.gz`. Host `quota` command is unavailable and `df` only reports filesystem capacity, not cPanel account quota. cPanel browser is at its login screen. Therefore fresh exact quota remains unverified; last valid reading (~27.8 MiB free) is below the Runner reserve.
- Authenticated Production Admin browser rechecked `/admin/website/sitesetting/payment-setup/`; the app returned to `/admin/` and displayed that the `payment-setup` anchor target does not exist. This confirms PR #84 is not live and the owner cannot yet enter Merchant ID through the desired Admin form.
- PR #80 remains OPEN/Draft on `main`. Its four project reference files exist on the payment candidate; two match PR #80 exactly while mission/ZarinPal guides are evolved. `AGENTS.md` differs between the main-based PR and release candidate, so do not merge main wholesale; resolve only applicable rules without overriding owner precedence.
- Added `docs/FINAL_DELIVERY_PLAN.md` and `docs/NEXT_WORK_PACKAGE.md` with G0-G6 statuses, acceptance evidence and exact safe next steps. Added the Owner execution precedence supplied in the current project instructions to `AGENTS.md`; updated the reusable ZarinPal reference to clarify environment variable names are historical compatibility, not the credential-entry procedure. User's rule is explicit: all gateway settings and Merchant ID are entered through Admin; never ask for a settings-file edit.
- Candidate evidence remains 60/60 focused payment/Admin/provider/Store tests PASS; Django system check PASS with known Google OAuth/CKEditor warnings (and realtime warning on the broader suite); migration drift and `pip check` PASS. No Sandbox UAT using an Admin-entered Production credential, live transaction, refund, or Live activation occurred.
- Exact next task: obtain a valid cPanel quota report through an authenticated read-only session; retain all backups; then complete PR #84 review/CI and only proceed with the existing GitHub-first deployment gates when quota and rollback pass. After deployment, verify the Admin route and have the owner enter Merchant ID there, then run Sandbox UAT and continue G0-G6.
## 2026-12-15 — Admin-only gateway settings clarification
- Owner explicitly confirmed all Merchant ID and business gateway fields must be entered through the Admin UI matching the supplied screenshot, never in project/configuration files. Clarified the multi-site adoption guide and ZarinPal reference: every target site needs its own authorized Admin form and encrypted DB storage. Infrastructure `SECRET_KEY` is a separate secret-store dependency, not an operator gateway field.
- Current 3DPrintHub form candidate remains PR #84 at `bd96e045f6dac23624faa4bf60c0592a9ad2bdb8`; local checkout is the isolated payment worktree. Authenticated Production route check previously redirected to `/admin/`, so the form is not live/available on Production yet. No form submission or credential entry occurred.
- PR #80 was closed because its old base risked reverting current `AGENTS.md`. The four guides plus current project rules are now in PR #86 on `main`, open with Sourcery review pending and no CI checks. No wholesale branch merge was used.
- `git diff --check` passes for this documentation clarification. No runtime tests apply because application code is unchanged; no payment, migration, Host or Production operation occurred.
- Exact next: complete CI/review and integrate PR #86 into main; continue PR #84 review. Production quota/rollback gate remains blocked; no deploy, backup deletion, live charge or activation.
## 2026-12-15 — Candidate CI coverage and deployment contract recheck
- Active payment worktree: `C:\Users\Emad-PC\.codex\worktrees\payment-readiness-check\3DPrintHub`, branch `codex/zarinpal-sandbox-uat-status-20261214`, HEAD `8e2cdb8e64b1d005583b520ec7e33954f27e3a34`, clean and pushed. PR #84 is ready for review, not approved. GitHub CI on this exact SHA passes Python 3.12, 78 tests, compile, Django check, migration drift, dependency/diff checks, exact deploy-runner allowlist/migration contract and Bash syntax. No Merchant ID is configured in CI; uploads use disposable `.ci-media`.
- Rechecked `scripts/host/phase50_a3_store_online_payment_deploy.sh`: it is pinned to old baseline `ffacd85...`, accepts only Store migration `0044`, and does not allow the new Admin/setup delta or migrations `website.0031/0032` and `store.0045`. It is not a valid runner for PR #84; do not invoke it for this candidate.
- Production is unchanged at `73087f04adff86a07aaaaf84c79cc0c357015227`. Dedicated reverse route/Host identity passed; preserved untracked `stderr.log.20261214.gz` remains untouched. Fresh read-only cPanel Quota UAPI at 2026-12-15 12:31 UTC: 2,068,000,768 / 2,097,152,000 bytes used; 29,151,232 bytes (~27.8 MiB) free, below 48 MiB reserve. No credential entry, deployment, backup cleanup or real payment.
- Candidate target branch ancestry includes Host SHA. Existing A3 runner is invalid for this delta: wrong historical baseline and only `store.0044`, whereas this candidate needs `website.0031/0032` and `store.0045`. Added `scripts/host/phase50_zarinpal_admin_deploy.sh` with exact baseline/allowlist/migration, quota reserve, source/.env/MySQL backup, migration state, Live-off, Admin route and additive-data-preserving source rollback gates; offline allowlist/migration contract and GitHub Bash syntax both pass. It has not been run on Host.
- First CI attempt had one failure because a receipt-upload test inherited Production-default MEDIA_ROOT; CI now uses disposable workspace media. A second workflow validation attempt exposed pre-existing trailing whitespace in two lines of `docs/integrations/zarinpal/README_FA.md`; corrected. Exact current SHA's latest CI then passed all 78 tests and checks.
- PR #84 is marked ready for review; Sourcery skipped review because diff exceeds its 150,000-character limit; no human review approval is recorded. PR #86 documentation review passed but it remains open.
- Exact next: obtain independent GitHub review for PR #84 and inspect any findings; Sourcery skipped for diff size, while scoped source review reported no findings. Keep the runner unexecuted until fresh quota/reserve and verified rollback gates pass. After deploy, verify Admin route, then operator enters Merchant ID only through the form, run both Admin-credential Sandbox checkout UATs, and continue G0-G6 acceptance.
