## 2026-12-15 — Production payment Admin route recheck
- Authenticated browser verified the service payments list, payment ledger list, and SiteSetting list render; the earlier payment-page 500 screenshots were not reproduced. The Admin-only ZarinPal setup route remains unavailable in Production.
- Rechecked Host source identity read-only at `73087f04`; no Host state changed.

## 2026-12-15 — ZarinPal Admin release gate re-verified
- Recorded that candidate `9adaf436` has passing CI while PR #84 remains open without a GitHub approval; authenticated Production still redirects the proposed Admin setup route to `/admin/`.
- Corrected delivery notes to distinguish the historical ~27.8 MiB quota reading from a current measurement. cPanel currently requires sign-in, so no fresh quota is verified; no Production changes were made.

## 2026-12-15 — Service quote Sandbox acceptance correction
## 2026-12-15 — Admin-only gateway setup rule clarified
- Made the reusable ZarinPal adoption guide require an Admin form as the only merchant/business-settings entry path on every site; clarified that `.env` examples do not contain or request Merchant ID.
- Updated Master Mission and final delivery plan to distinguish operator-entered gateway values from the application's infrastructure encryption key. No runtime code, credentials or Production state changed.
- Closed stale-base PR #80 to avoid reverting current `AGENTS.md`; selectively carried the four docs and current project rules to PR #86 on `main`.
A fresh no-charge run through an isolated SQLite database and a local callback reachable from the checkout browser passed: provider `Status=OK`; server Verify code `100` and reference present; service Payment and Order `paid`; one ledger entry; duplicate callback preserved paid state and ledger count `1`. The earlier `testserver`/expired-Authority result was inconclusive and is superseded, not a confirmed application failure. Production gateway remains disabled; Host quota is still below deploy/rollback reserve. No Production/customer data or the protected Windows Catalog Center was accessed.
## 2026-12-15 — Phase50.A3 ZarinPal Sandbox UAT continuation
- Store product Sandbox checkout completed through `Status=OK`, real server-side Verify, paid receipt/order, one fulfillment event and idempotent duplicate callback in isolated in-memory SQLite (`SANDBOX_E2E=PASS`). No Production/customer data was used.
- Initial service quote Sandbox result was inconclusive because the browser could not reach `testserver` and the Authority expired. Superseded by a fresh passing service E2E: Verify code 100, paid order/payment, one ledger entry and idempotent callback.
- No code, Production setting/data, real charge, Merchant ID, or protected Windows Catalog Center path/runtime/data was changed. Temporary service test script removed; in-memory database discarded.
- Fresh Host quota is about 28 MiB free, below deployment and rollback reserve. No Host deployment or backup cleanup attempted. Gateway remains disabled and Merchant ID unset.

## 2026-12-12 — Enamad trust seal (in progress)
- Added a Home-only partial containing the owner-provided Enamad HTML unchanged and included it below the homepage footer.
- Added a narrowly scoped, quota-aware GitHub-to-Host deploy and rollback runner; no database, media, or static asset operation is in scope.
- Production verification pending.
## 2026-12-08 — Phase50.A2U customer order journey presentation
- Reworked the customer order detail journey as a clear seven-stage responsive wizard with current/completed/waiting/pending states, progress summary, completion times and focused action requests.
- Kept journey transitions, customer ownership, quote/payment flow and database schema unchanged; no migration.
- Added regressions for accessible progress, completion rendering and internal-note privacy. Focused 5/5 presentation tests pass; Django check and migration drift check pass with existing warnings.
- Production deployment and rightful-customer browser verification are pending.

## 2026-10-13 — Phase50.A2Z public contact links (Production-verified)
- Added configured WhatsApp/Instagram links to desktop and mobile navigation, the Home contact section, and a reusable footer shared by Home, Store, customer account, auth, order-detail, and password-reset pages.
- Formatted local/international WhatsApp numbers for `wa.me` without hard-coded contact data.
- Added focused tests and a guarded Production smoke for Home and Store. No social publishing, SEO/schema, Product, order, migration, or DB-data behavior changed.
- 8/8 focused Local tests and 7/7 deploy-runner contract tests passed; Django check, no-migration, compile, Bash syntax and diff hygiene passed with known warnings.
- GitHub and Production runtime SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895`; guarded deploy, full source/.env/MySQL backup and checksum/gzip verification passed. Live Home/Store social smoke and eight service-page smoke checks passed.

## 2026-09-21 - A2X Hero public-media persistence follow-up
- Unified Desktop->Hero sync now persists Product-owned gallery/main media instead of private ImportedPrintAsset working-media.
- Selected gallery ordering is preserved when a corresponding ProductImage exists; Product.main_image is the safe public fallback.
- HTTP(S) source image is only a fallback when the Product has no public-owned media.
- Added direct persistence regression; Unified Sync/Hero ownership/import E2E 11/11 and Home/Slicebox/Hero 16/16 PASS.
- No migration and no Product #620 re-publish was required.
- Follow-up `94e53831be67368ec199c1ea5b3ab728cbfff445` is Production-verified; Hero #17 was normalized in place to canonical `/media/p/620/...` with revisions unchanged, and real browser Hero acceptance passed.

## 2026-09-21 - A2X Server material parity + authoritative SEO hotfix
- Material-only republish parity now treats case-only names as the same resolved Store material, preventing false pla/PLA and petg/PETG rollbacks.
- All non-material parity fields remain unchanged and strict.
- Server SEO sync now assigns the current Desktop-derived SEO values instead of retaining stale previous Site values.
- Added regression for case-only material parity; focused Server 6/6 PASS plus compile/diff/Django/no-drift.
- Hotfix `143848eeeeac7be8ec64c33ab7aa4c95c9f42165` was deployed GitHub-first with no migration; controlled #620 retry then passed and created Product #41 / Slider #17.

## 2026-09-20 - A2R Production preflight transport gate
- Fixed two local central-router compatibility defects with a pre-change backup: JSON-array selection and named PowerShell REST parameters.
- Verified the router now selects 3DPrintHub correctly.
- Dedicated loopback `127.0.0.1:22024` remains unavailable with no reverse SSH session, so Host preflight/deploy stays fail-closed and Production is unchanged.

## 2026-09-20 - A2R Canonical Windows Local PASS
- Verified exact source `fef8a27dfb66f367a3b383004e21dc7ca18e4659` from an isolated clean Windows worktree without touching the primary dirty Local clone.
- Python 3.12.10 compile/check/no-drift passed; payment/Admin regressions 29/29 passed; diff hygiene passed.
- Empty migration plan was proven against a disposable copy of the canonical Local SQLite state (Store 0042 / Website 0024); no Local or Production database mutation occurred.

## 2026-09-20 - A2R CI gate PASS
- GitHub Actions A2R gate run `35499242459` completed SUCCESS on exact SHA `22437cbbfe263db9134c74fb1ed65b04eab015f8`.
- Compile, Django system check, no unintended migrations, focused payment/Admin regressions and diff hygiene passed.
- Fixed the CI-only fixture error caused by a missing module-level `unittest.mock.patch` import; no Production mutation was performed.
- Next required boundary is Canonical Windows Local on the exact documented WIP lineage before release promotion.

## 2026-09-20 - Phase50.A.2S finance/receipt Production acceptance
- Guarded runner deployed exact GitHub SHA `a8baf281f2a60cb4acbf301d9db32ef12a627811` from clean Production baseline `888af6b4...`.
- Fresh rollback `20260920-180912-phase50-a2s-finance-receipt` passes source/.env/MySQL checksum and gzip verification.
- Post-deploy `phase30_payment_audit` and `phase50_finance_reconciliation` both PASS; migration plan remains empty.
- Manual-payment readiness remains configured/active; all current Store/Website payment, ledger and ProductionJob counts remain zero.
- Home/Store HTTP 200, Passenger restarted, final Host worktree clean.
- First attempt stopped safely before promotion on account quota; after verifying a newer same-phase rollback, exactly 15,600,484 bytes of redundant/incomplete backup data were reclaimed (ERR-49-193).
- Finance/receipt scope is ACCEPTED; no financial correction write or migration occurred.

## 2026-09-20 - Phase50.A.2S guarded finance/receipt deploy runner
- Production read-only preflight PASS at clean `888af6b4...`: correct branch/origin/MySQL, empty migration plan and Phase30 audit OK.
- Added guarded no-migration A2S runner with exact baseline/target/delta checks and verified source/.env/MySQL rollback creation before source promotion.
- Runner post-merge gate executes compile, Django check, no-drift, Phase30 audit, Phase50 reconciliation, masked payment readiness, Passenger restart and Home/Store HTTP smoke.
- Git Bash syntax + diff-check PASS; Production remains unchanged until exact GitHub runner execution.

## 2026-09-20 - Phase50.A.2S finance reconciliation + receipt reviewer evidence
- Added read-only cross-authority reconciliation for Store payments/orders/jobs, Website payments/ledger/quotes, finance summary and manual receipt lifecycle.
- Store manual-payment Admin approval now carries the authenticated reviewer into the existing order event; Website manual approval stores reviewer id/source in existing ledger metadata.
- No new ledger, model or migration.
- Focused reconciliation 7/7 PASS; broader payment/finance regression 39/39 PASS; Django check/no-drift/diff-check PASS.
- Production baseline currently contains zero Store/Website payments, ledger entries and Production jobs, so no corrective financial write is required.

## 2026-09-20 - Phase50.A.2S Social hardening
- Ported hardened Buffer Feed/Story, media-host, IRANSans Story and Instagram SEO-v4 policy onto the accepted A2R lineage without merging unrelated parallel-branch changes.
- Wired Buffer/Direct provider selection into current `InstagramCore` and Settings; secrets remain in Windows Credential Store.
- Social 32/32 + Qt 32/32 + Settings construction 1/1 PASS.
- Real Buffer connection PASS; Catalog policy scan reports zero forbidden-free claims.
- Product #625 same-ACK Feed/Story duplicate guards are both true; no new Instagram publication was sent.

## 2026-09-20 - Phase50.A.2R accepted
- Manual-payment configuration is active and masked-readiness PASS.
- Production rollback-only UAT PASS: Cart -> Checkout -> manual payment -> receipt upload -> Admin review -> Admin approve.
- UAT receipt file was deleted, DB transaction rolled back and Product inventory returned to the exact pre-UAT state; no UAT user/order remains.
- Production remains clean at `888af6b4551b2e6b1e5681aab4c3d9610735474a` with empty migration plan.
- Next workstream: Instagram/SEO Social, finance reconciliation and receipt audit.

## 2026-09-20 - A2R pre-activation rollback + quota cleanup
- First fresh activation backup stopped safely on Host quota before any financial DB write.
- Verified newest rollback, removed only the incomplete activation directory and one redundant older A2R deploy backup, reclaiming 15,669,731 bytes.
- Fresh MySQL rollback `20260920-163425-phase50-a2r-manual-payment-activation` now passes gzip + SHA256 verification.
- Manual-payment row remains absent; financial destination must be entered through authenticated Admin before masked verification/activation.

## 2026-09-20 - A2R Production verification
- Guarded resume deployed exact `888af6b4551b2e6b1e5681aab4c3d9610735474a` with fresh verified source/env/MySQL rollback evidence.
- Post-deploy Admin readiness render, payment dry-run, Passenger restart and Home/Store HTTP smoke PASS.
- Windows Playwright Production browser smoke PASS for Home/Store/Product #39/Checkout/Admin with zero page/console errors.
- Manual-payment go-live remains configuration-blocked because no StorePaymentSettings row and no `STORE_PAYMENT_*` environment entries exist; ZarinPal remains disabled/unconfigured.

## 2026-09-20 - A2R fail-closed resume hardening
- First Production run verified backup and fast-forwarded to `0c9d328…`, then stopped before restart on an encoding-sensitive Persian smoke marker.
- Verified the actual Admin Payment Readiness HTML is healthy and secret-safe; DB/payment state remained unchanged.
- Replaced localized runner markers with ASCII structural markers and added a fresh-backup resume runner from exact `0c9d328…` baseline.

## 2026-09-20 - A2R release runner + restored Production transport
- Restored dedicated 3DPrintHub reverse tunnel and authenticated bridge Health; no alternate project tunnel was used.
- Production read-only preflight PASS at clean `65d42e40979830b306e92457093aefe068086f66`, correct MySQL and empty migration plan.
- Added guarded A2R deploy runner with verified source/env/MySQL backup before ff-only GitHub promotion and no migration/payment-settings write.
- Release Local gate PASS: payment/Admin 29/29, compile/check/no-drift/empty-plan, Bash syntax and diff hygiene.
- Current masked state remains manual payment unconfigured/inactive and ZarinPal disabled/unconfigured.

## 2026-09-20 - A2R Payment Readiness Command Center
- Added a secret-safe payment readiness panel using existing gateway/manual-payment authorities.
- Added Treasury access to manual-transfer settings and regression coverage that forbids rendering payment destination values.
- No schema/migration change; WIP requires canonical regression before promotion.

## 2026-09-20 - Phase50.A.2R secure manual-payment operations
- Started isolated A2R WIP from the current Site release without migration or Production mutation.
- Replaced repository-embedded manual-payment destination data with \`STORE_PAYMENT_*\` environment-only overrides.
- Manual-payment command remains dry-run by default; write requires \`--apply\`, activation/deactivation is explicit, activation fails closed without a holder + destination, and command output never prints card/Sheba/account values.
- Added Finance navigation placement for \`StorePaymentSettings\` and focused regressions with dummy data only.
- Canonical Windows Local regression is required before release promotion.

## 2026-09-20 - A2Q cache-safe removal of retired Slicebox shadow
- Current Hero template remains free of the historical shadow DOM node.
- Wrapper CSS now force-disables any legacy/cached #shadow presentation, including background raster and box shadow.
- Runtime removes a surviving legacy node before Slicebox initialization.
- Hero asset cache key advanced to 50.10.0 without changing Product SEO content, 1280px layout or 3D navigation.
- Local Hero/Home regression 19/19, Django check/no-drift, Node, deploy-runner Bash syntax and diff-check PASS.

## 2026-09-19 - Profile-driven re-publish parity ownership hotfix
- Corrected republish parity so explicit Windows sales profiles keep `Product.fixed_price=0`; authoritative range remains on ProductCatalogProfile/Variants.
- Legacy products without an explicit profile matrix still compare Product.fixed_price to their fixed/range minimum.
- Added a focused 1.095m-1.215m profile-driven parity regression and a guarded no-migration Production hotfix runner.

## 2026-09-19 - Hero 50.9 clean-frame fix
- Removed the legacy Slicebox `shadow.png` runtime element that JS was re-showing after CSS hid it.
- Eliminated the owner-visible dark shadow and rectangular lower raster edge without changing the Slicebox 3D cuboid engine, arrows or dots.
- Bumped Hero CSS/JS cache keys to `50.9.0`.
- Corrected one stale 840px Hero test contract to the accepted 1280px frame.
- Focused Hero/Profile/Import gate 32/32 PASS.

## 2026-09-19 - Authoritative existing-Product re-publish replacement
- Current Windows sales_profiles_json is now the sole active ProductVariant authority when present.
- Old manual/MW-FIX/EP49/EP49-3F/removed CC rows are retained for historical order/FK rollback safety but deactivated.
- Explicit current sales profiles suppress the legacy EP49 material/color regeneration path.
- Republish parity now rejects extra active legacy rows by comparing total active Product Variants with the Windows profile count.
- Real incident evidence: #625 / Site #39 revision 7 had three correct current CC rows plus two stale active EP49-3F rows carrying 1 g / 60 min / 104,500-Toman state.
- Product gallery replacement stays exact to the current selected/finalized Windows media set.
- Focused Server gate 25/25 PASS; check/no migration drift/deploy-runner syntax/diff-check PASS.

## 2026-09-19 - Canonical public media route + manual payment activation source
- Added DEBUG=False serving for the compact content-addressed Product namespace `/media/p/...` from the configured MEDIA_ROOT; legacy public Store media remains supported and imported working-media remains private.
- Added regression coverage for canonical public media serving and private imported-media rejection.
- Added the approved manual bank-transfer settings seed (dry-run unless `--apply`) and operator notification after receipt persistence; notification failures cannot roll back the receipt/order state.
- Aligned two stale Store checkout fixtures with migration-seeded ShippingMethod identity and current weighted shipping fee signature.
- Local gate 18/18 PASS with compile/check/no-migration-drift/diff-check.

## 2026-09-19 - ERR-49-174 post-matrix Profile range finalization
- Real #625 batch `desktop_catalog_v85_20260919_151926` proved updated managed Variant/Filament inputs could coexist with a stale persisted ProductCatalogProfile range.
- Extracted `finalize_product_variant_prices()` as the single managed-Variant range authority and invoke it directly after Desktop profile-matrix mutation as well as from the Catalog Profile wrapper.
- Added exact regression from stale 705k-825k to Bambu/eSUN range 1.095m-1.215m.
- Relevant pricing/API and Unified Import E2E gate 12/12 PASS; no migration delta.

## 2026-09-19 - Slicebox frame cleanup + mobile image-priority
- Removed the visible outer Slicebox border/outline/shadow contract while preserving the original Tympanus engine and desktop 3D behavior.
- Mobile Hero now uses a taller 4:3 image presentation and removes long description, focus-keyword pill and CTA from the image overlay; only the compact Product title remains.
- Bumped Hero CSS cache key to `50.8.0`.
- Guarded A2L pricing runner now includes collected Hero CSS rollback evidence, collectstatic under public-safe `umask 022`, source/collected SHA parity and public Home/CSS marker verification.
- Combined Hero/pricing regression 16/16 PASS; no migration change.

## 2026-09-19 - ERR-49-174 guarded pricing deploy runner
- Added `scripts/host/phase50_a2l_pricing_engine_deploy.sh` with exact `ba05c7fc...` Production baseline, live GitHub SHA/FF-only, MySQL identity, readiness, no-migration, source/.env/MySQL backup, Product #39 managed-Variant pricing-authority and public HTTP gates.
- Local Bash syntax and `git diff --check` PASS. Deployment remains blocked only on dedicated reverse tunnel recovery.

## 2026-09-19 - ERR-49-174 Catalog/Site pricing unification
- Desktop-managed `CC-P...` Variants now use the Catalog formula inputs directly: material sale cost, print time/rate, supervision, preheat and assembly.
- Profile sync now persists exact part weight and support multiplier/assembly inputs required by that formula.
- Public Product price range prefers the active Desktop-managed Variant set when present, preventing historical/manual Variant prices from contaminating Catalog republish parity.
- Cross-runtime focused verification 5/5 PASS; no migration delta.

## 2026-09-19 - ERR-49-173 compact SEO-media storage hotfix
- Real #625 resend exposed a Production-only persisted path limit: Gallery content-addressed SEO path was 106 chars while the ImageField/MySQL contract is 100.
- Replaced long main/gallery directory prefixes with one compact Product namespace: `p/<desktop-id>/<sha12>/<exact-seo-basename>`.
- Added explicit final-path max-length validation and fail-closed hash-collision handling; exact basename and idempotent content reuse remain mandatory.
- Added real long-filename regression asserting both main and gallery stored names remain within model max length.
- Focused 18/18 unified-import/Profile/Hero tests PASS; no migration drift.

## 2026-09-19 - A2L enlarged Product Hero + complete same-identity Republish
- Enlarged the official Example-4 Slicebox wrapper from 840px to 1280px, reduced dead vertical padding, reserved responsive 16:9 geometry and bumped Hero CSS cache version to 50.7.0.
- Product-backed Hero slides now use Product meta title/meta description/focus keyword, Product microdata and direct Product-detail navigation from both media and the full caption.
- Product-backed curated slides take precedence over source-only fallback slides once active Store Products exist.
- Added fail-closed transactional Republish parity covering Desktop-owned Product SEO, price range, media basename/SHA, active Profile/Variant identities, material/brand/manufacturer/color, weights, print time, dimensions and filament pricing inputs.
- Product media now preserves the exact SEO basename under Product-specific content-addressed directories: same bytes reuse the same URL; changed bytes move to a new hash directory without deleting history or receiving random Django filename suffixes.
- Preserved explicit manufacturer separately from brand in Profile sync and Variant API.
- Focused 37/37 regression PASS; deliberate parity mismatch rolls back the entire Product mutation.

## 2026-09-19 - ERR-49-170 A2L nested static permission hotfix
- First Production promotion reached `28cac45...` cleanly with MySQL/readiness/migration/static wrapper gates PASS and rollback root `20260919-011903-phase50-a2l-site-priority`.
- Real Chromium found Slicebox vendor CSS/JS 404 because new public `static/vendor` directories were created as `0700` under runner `umask 077`; files themselves were correct `0644`.
- Deploy prevention now runs collectstatic under temporary `umask 022`, normalizes only the Slicebox vendor tree to `0755` directories / `0644` files, and verifies nested public URL MIME/body markers.
- Dedicated permission-hotfix runner preserves GitHub-first/ff-only flow and records source/.env, before/after modes and content hashes before filesystem mutation.

## 2026-09-19 - Phase50.A.2L site-priority release candidate
- Rebased site delivery on the verified Production-descendant A2K release instead of deploying the broader Windows WIP lineage.
- Promoted owner-approved official Tympanus Slicebox Example-4 runtime: right orientation, random cuboids, disperseFactor 30, eager slide loading, arrows/dots/shadow and existing managed Hero data.
- Applied ERR-49-168 by removing only ProductVariantInline from Product change pages; dedicated ProductVariant/Profile admin remains authoritative.
- Added `scripts/host/phase50_a2l_site_priority_deploy.sh`: exact baseline/live-GitHub/FETCH_HEAD guards, MySQL/readiness/no-migration gates, verified source/.env/static backup, ff-only merge, collectstatic, Passenger restart and public/runtime verification.
- Local verification: Node syntax PASS; Django check PASS with known warning; no model drift; focused Hero/Admin 25/25 PASS; runner Bash syntax and diff-check PASS.

## 2026-09-16 - Phase50.A.2J standalone Hero Production acceptance
- Production release/GitHub/Host exact at `859b9e77de1c8ecd5c53a9c395382b35579f78b4`; Host clean, MySQL correct, migration plan empty.
- Store remains intentionally empty: Product/Variant/ProductImage `0/0/0`.
- Seeded four safe source-backed Hero slides: assets `119,120,135,136`, sort order `10,20,30,40`, CTA `/#order`.
- Closed ERR-49-147: later Persian-sales runtime could exceed the 480-character persisted Hero description limit; persistence now derives and enforces the model bound and Seeder copy is explicitly short.
- Failed seed transaction was proven fully rolled back before the fix; no partial Hero activation remained.
- Focused 29/29 and broad Hero 90/90 regressions PASS; compile/check/no model drift/diff-check PASS.
- Verified rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20260916-030333-phase50-a2j-description-seed`: baseline/pre-seed bundles, real MySQL gzip and Hero JSON checksum PASS.
- Production Playwright desktop PASS: four slides, A2J 50.4 assets only, five real 3D cuboids, `preserve-3d`, `p50j-cuboid-v`, slide advance and overlay cleanup, no page/request/image errors.
- Production Playwright mobile 390x844 PASS: four slides, fallback transition, zero cuboids, slide advance, exact 390px document width, no errors/broken images.
- `/store/` stays HTTP 200 with no Product-detail links. No A3/payment delta is part of the release.

## 2026-09-15 - Host transport diagnosis before client handoff
- Diagnosed dead 3DPrintHub reverse-management transport without touching other project tunnels.
- Verified Host/Windows tunnel public-key fingerprints are identical.
- Verified private watchdog state stopped updating and final tunnel log ended with reset/broken pipe.
- Verified FTPS is file-only, stored FTP credential is rejected by cPanel API, and repository has no automatic cPanel/GitHub deploy hook.
- Production source/database/store remain unchanged pending restoration of the authorized 3DPrintHub Host execution channel.

## 2026-09-15 - Client handoff deployment gate
- Added dedicated `phase50_client_handoff_deploy.sh` for exact clean Production baseline `70a74e6...`.
- Deployment remains GitHub-first, ff-only, no-migration, backup-gated, collectstatic/restart/HTTP verified.
- Local Hero 50.3.0 browser QA confirms full-bleed desktop and native 3D cuboid transition with mobile fallback.

## 2026-09-15 - Client handoff Store Reset + Hero 50.3.0 candidate
- completed a fail-closed authenticated Store Reset API for imported Catalog Products only;
- reset preserves source ImportedPrintAsset records, master Material/Quality/Color/Brand data, Portfolio, Homepage Hero slides and historical commerce records; protected/manual/inventory-conflicted state blocks deletion;
- added `scripts/host/phase50_store_reset_prepare.py` to create exact live-count manifest plus checksum-identical Product-media rollback copies under an approved backup root; reset still additionally requires a verified real MySQL gzip dump;
- upgraded the pending Hero from flat segmented flips to true four-face 3D cuboids with randomized horizontal/vertical orientation, odd 3/5/7 slice counts, dispersion and full-bleed desktop presentation; mobile/reduced-motion keep the mature fallback;
- preserved SSR Hero title/description/alt/Product link authority and existing managed Hero data;
- Site→Instagram workflow now explicitly publishes/verifies the Site Product URL before social delivery; token remains in Windows Credential Store and live Instagram cannot run without configured Professional credentials;
- added ambiguous Bridge-import timeout reconciliation by exact batch UUID instead of blindly resubmitting the same import;
- local acceptance: Store Reset+Hero 8/8 PASS, broader Qt/Publish/Instagram/SiteConnection 57/57 PASS, compile/Node/Django/no-drift/empty-plan/diff-check PASS;
- Production not yet mutated; reverse Host loopback 22024 must be restored and Host state reverified before GitHub-first deployment/reset.

## 2026-09-14 - ERR-49-144 initial GitHub CI contract correction
- Pushed runtime/docs checkpoint `1a5ba6a...`; three workflows passed and Qt6 runtime CI exposed one stale test expectation.
- The failed test still required the superseded three-large-column image layout and failed only on `4 != 3`.
- Updated the parity test name/assertion to the accepted four compact columns; exact failed CI suite now passes 23/23 locally.
- Created checksum-identical Catalog rollback backup before launch and successfully launched the pushed Qt runtime with 6 routes / 11 actions / 11 cores.

## 2026-09-14 - ERR-49-144 Published lifecycle and factual local image gallery
- Published workspace now keeps uploaded Products visible after Local edits while the work queue still exposes republish work.
- Product gallery image counts/cards are based on real locally-displayable files, not every raw source URL.
- Legacy numbered local images can render through a display-only compatibility layer; strict publish mapping remains unchanged.
- Unmapped legacy display-only cards cannot change selection/primary/slider/SEO/delete state.
- Product image gallery is compact four-column again.
- Real Catalog acceptance: Published=19; #33=16 displayable files from 60 source URLs; #34=25/60; modern #63/#628/#634 remain 2/2.
- Focused + adjacent Qt/Crawl/Publish suites: 77/77 PASS; no migration or Production mutation.

## 2026-09-14 - Catalog publish diagnostic integrity / Product #303 preview
- restored the canonical Sales Profile blocker message after Windows encoding corruption;
- added exact regression preventing future `????` diagnostic corruption;
- focused Catalog publish suite 11/11 PASS;
- audited all approved non-uploaded Catalog Products on a copied SQLite database; #303 is the only candidate with AI-fixable-only missing data;
- preview-only #303 repair reused finalized image keywords and passed Content/Images/publish-media/publish-gate checks without mutating the canonical Catalog.

## 2026-09-14 - Product #62 canonical Profile repair and sales acceptance
- Added no new source schema or migration; used the existing canonical CommerceCore/Profile ledger runtime.
- Repaired Catalog #62 with verified fixed-price 500,000 Toman, 138 g / 180 min, PLA E-Sun white offer with one real roll.
- Preserved Host asset 140 and Site Product 18 identity; republish returned published=1 / failed=0 and visible/orderable true.
- Public Product and Product-owned WebPs return HTTP 200; Variant API exposes orderable Variant 884 at 500,000 Toman.
- Chromium default-selected Variant 884, enabled Cart and emitted variant_id=884 / quantity=1; request was intercepted before server delivery.
- Products 16/17/18 are now sales-ready. Product 19 remains non-orderable pending stale-public deployment and factual black-matte stock.

## 2026-09-14 - ERR-49-138 stale-public orderability
- Already-public Products that fail current Store orderability are now deactivated and noindexed instead of remaining stale-public after a transaction rollback.
- Catalog importer marks a committed non-visible republish as `publish_incomplete` and does not increment published Product count.
- Added regression proving stale active non-orderable Product is deactivated. No migration or dependency delta.

## 2026-09-14 - ERR-49-135 orderable publish contract
- Added Desktop fail-closed requirement for canonical sales Profile data before Product FTP/publish.
- Added shared Store `variant_is_orderable()` contract and reused it in Variant API plus Catalog visibility.
- Store visibility now requires at least one actually orderable active Variant, not only an active/priced Variant.
- Added regression coverage for missing canonical Profile and active/priced-but-nonorderable Variant.
- Added guarded no-migration Production runner from exact `6569e5a...` baseline.
- #62/#84 are not considered sales-ready until canonical Profile repair + republish + live Cart acceptance; #628/#634 remain accepted.

## 2026-09-14 - Bounded sales publication accepted
- Production owner-license hotfix verified at `6569e5a9ec7e75da7185b851fc6eea82cd7fc0ea`.
- Product #628 and #634 successfully republished to Site Products #16 and #17.
- Both strict ACK/public HTTP/media visibility contracts PASS; Local sync errors cleared and rows moved to uploaded.
- Browser QA: Variant 651 = 360,000 Toman; Variant 775 = 560,000 Toman; Cart POST wiring PASS without server-side test order creation.
- Added rollback-grade SQLite backup `phase50-owner-license-retry-20260914-141227`.

## 2026-09-14 - ERR-49-131 owner-license publication parity
- aligned Host importer, fixed-Product conversion and Store visibility with the existing explicit `source_license_owner_approved` authority;
- preserved raw source `commercial_status`/license evidence instead of rewriting `review` to an allowed value;
- retained fail-closed behavior when neither owner approval nor an allowed raw commercial status exists;
- added positive owner-approved-review and negative unapproved-review E2E/visibility regressions;
- added guarded no-migration/no-DB-write/no-collectstatic Production runner from verified `44a7be9...` baseline.

## 2026-09-14 - A2I + Bridge public-media Production verification
- Deployed exact GitHub commit `44a7be91057c60891960fbb9d9b4f53780273c33` from Production baseline `443d1b70...` with verified rollback bundle/environment/static evidence.
- Collected and hash-verified A2I CSS, A2I JS and mature Hero engine; restarted Passenger; Home/Store/Bridge/readiness/new assets all HTTP 200.
- Verified Product #15 exposes only Product-owned public WebPs; Product #63 stored strict ACK confirms public visibility and HTTP success.
- Real browser QA: seven desktop Hero slices with cleanup, mobile fallback at 390px, canonical Variant 618 + 2,303,200 Toman price, and intercepted Cart POST without server mutation.
## 2026-09-14 - Phase50.A.2I combined deploy gate
- Added `scripts/host/phase50_a2i_bridge_hero_combined_deploy.sh` for the exact Production `443d1b70...` -> current GitHub promotion.
- Runner combines ERR-49-125 Product-owned Bridge media correction with A2I Hero static deployment, verified backups, collectstatic hash checks, restart and authenticated/public verification.
- Local syntax/compile/focused Django/no-drift/empty-plan/delta safety gates PASS; Production unchanged pending GitHub promotion.
## 2026-09-13 - A2G Bridge media hotfix deploy gate
- Added `scripts/host/phase50_a2g_bridge_media_hotfix_deploy.sh` for the ERR-49-125 serializer promotion from exact Host baseline `443d1b70...`.
- Runner is no-migration/no-DB-write/no-collectstatic, creates verified source/.env rollback evidence, uses explicit live GitHub/FETCH_HEAD + ff-only promotion, and verifies authenticated Product #15/Hero public WebP media after Passenger restart.
- Local bash syntax, `git diff --check` and forbidden-command contract scan PASS.

## 2026-09-13 - Bridge Product media ownership regression fix
- Unified Product/hero Bridge payloads now resolve image URLs from Product-owned public media instead of imported working-media.
- Imported image IDs remain stable for Desktop selection/sync identity.
- Resolution order: matching ProductImage basename -> Product main image -> safe HTTP(S) source fallback.
- Added regressions proving Product/hero payloads do not expose `/media/store/imported-models/`.
- No migration, pricing, stock, Product-data or public-routing expansion.
- Local focused gate: 31 tests PASS; compile/check/no-drift/diff-check PASS.
## 2026-09-13 - Phase50.A.2H Storefront showcase polish
- added a dedicated professional Hero product stage with separate image/copy composition and responsive mobile stack;
- improved guided configurator price presentation while preserving server-authoritative Variant price/stock/facts;
- collapsed the first-visit theme chooser into an accessible default-closed toggle with click/Escape behavior;
- preserved all existing theme choices/persistence;
- synced stale Local-only Django SQLite through existing Website 0024 + Store 0041/0042 only after a checksum-identical backup; Production DB untouched;
- Django/no-drift, Node 8/8, Playwright responsive, JS parse, diff-check and real 1440/1024/390 Home browser QA PASS;
- known desktop/tablet page-wide overflow is from unrelated mature sections, not the new Hero.

## 2026-09-13 - Reverse tunnel E2E + Phase50.A.2G Production verification
- ff-only promoted reviewed reverse-management ops/docs to Production with verified rollback bundle `/home/sfkilvrs/3dprinthub-deploy-backups/20260913-094206-reverse-tunnel-onboarding`;
- established Host outbound SSH/443 -> dedicated Windows `PrintHubTunnel` -> loopback `22024` -> Host authenticated bridge `22224`;
- proved Windows OpenSSH accepted the Host `89.39.208.237` public-key connection and both bridge/tunnel processes are running;
- protected operator token was transferred outside Git/chat into the Windows local security boundary;
- authenticated Host identity/worktree proof PASS at exact `d7cf71dceca95e191a118336c7004683083278ee`;
- repository Production read-only audit PASS: Python 3.12.13, Django 6.0.7, exact MySQL DB, Store 0036-0042 + Website 0024 applied, no model drift, empty migration plan, storage/schema/prerequisites healthy;
- in-process and public publish readiness PASS with no blockers; public Home/Store/A2G JS/CSS and authenticated Bridge endpoints HTTP 200;
- A2G is now `PRODUCTION_VERIFIED`; one real Product E2E remains before acceptance/bulk publish;
- no DB migration/write, Product/media mutation, collectstatic or Passenger restart was performed by tunnel onboarding.

## 2026-09-13 - Reverse Host management transport based on Asal proven standard
- imported the Asal loopback-authenticated command bridge/operator scripts byte-for-byte;
- added a 3DPrintHub runbook and shared-cPanel Host bootstrap runner;
- prepared dedicated Windows non-admin `PrintHubTunnel`, remote-forward-only policy and firewall restriction for `89.39.208.237/32`;
- reserved Windows loopback `22024` and Host bridge loopback `22224`;
- verified Python compile, Git Bash syntax, PowerShell parse, no-DB/no-deploy bootstrap contract and Asal hash parity;
- no database migration, Product/media mutation or direct Production source edit is part of this transport work.

## 2026-09-12 - Phase50.A.2G Publish-ready Product media + responsive order wizard
- fail-closed Ready/Publish unless every selected Product image is a current finalized SEO WebP with complete metadata/signature/SHA;
- Batch packaging now copies the exact final SEO WebP name and bytes and no longer falls back to original/download media during publish;
- real Django importer refreshes explicit current-Batch media only when bytes differ, preventing stale media and duplicate storage suffix/revision churn;
- manifest desktop_product_id now reaches canonical Profile sync on first import;
- Storefront wizard adds four-step progress/guidance, active/completed/ready state, keyboard navigation, touch targets and desktop/tablet/mobile responsive behavior;
- regression: Catalog 10/10, Django 16/16, Node 8/8, Playwright responsive suite, compile/check/no drift/diff check PASS;
- A2G no-migration Host runner syntax/no-migrate/exact-delta contract PASS;
- Production remains unchanged at `7d0b3df...` pending commit/push and clean-head gate.

## 2026-09-12 — Phase50.A.2F PRODUCTION VERIFIED

Status: `PRODUCTION_VERIFIED`.

Production deployment completed successfully from recovered baseline `e12fdaf281f7e08013e54c7cf936f8275127ab2b` to exact GitHub commit `7d0b3df03c3657106ebaf86d5f9123ba262495a5` using `scripts/host/phase50_a2f_storefront_production_deploy.sh`.

Verified Host evidence: MySQL `sfkilvrs_EmiAdmin_3dprinthub`; required Store 0036–0042 + Website 0024 migrations present; migration plan empty before and after promotion; publish-readiness ready=true with no blockers; verified source/.env/static backup at `/home/sfkilvrs/3dprinthub-deploy-backups/20260912-182234-phase50-a2f-storefront`; ff-only Git promotion; collectstatic; Passenger restart; Home/Store/Bridge health/readiness/new JS/new CSS all HTTP 200; final Host worktree clean.

Guided customer ordering is now live on Production: size → color → compatible material → print quality → canonical ProductVariant → server-authoritative price/stock/weight/time → cart. Native Variant select remains fallback.

Next exact acceptance: one controlled Product publish from Windows Catalog Center to the now-ready receiver, verify Product/Profile/Variant/images/public Store/strict ACK, then enable bounded multi-product publish. In parallel continue Phase50 finance/payment/admin work after this Product-publish acceptance.
- 2026-09-12: ERR-49-115 ? A2F Production runner now recognizes reviewed root `PROJECT_CONTEXT.md`; first Host attempt had stopped safely before merge/DB write.
## 2026-09-12 — Phase50.A.2F production recovery revalidation and deploy guard

- Reverified Local/GitHub clean head `38458ce...`; canonical Windows gate passed with 139 + 34 + 68 tests and checksum-backed Catalog data.
- Re-established secure explicit FTPS access to the cPanel account and read Production Git metadata without modifying source.
- Corrected stale Production assumption: Host source is `e12fdaf...`, not `5f6c...`.
- Live authenticated publish-readiness proves MySQL recovery complete: Store 0036–0042 + Website 0024 applied, schema complete, `ready=true`, no blockers.
- Added `scripts/host/phase50_a2f_storefront_production_deploy.sh`, a no-migration guarded deployment path with source/env/static backup, explicit FETCH_HEAD/ff-only promotion, collectstatic/restart and public/Bridge/static verification.
- No Production source, DB, media or static file was changed while preparing this gate.

## 2026-09-12 — Phase50.A.2F guided Storefront configurator
- recovered and inspected the existing dirty Local worktree instead of resetting it;
- added four-step size → color → material → quality progressive enhancement over canonical ProductVariant data;
- preserved native select/API-failure fallback and mature cart listener;
- fail-closed unavailable/out-of-stock options and ambiguous duplicate paths;
- added canonical material/quality/color/stock API fields needed by the browser selector;
- added responsive sticky mobile cart, keyboard focus and reduced-motion treatment;
- added Node state-machine regression and isolated Playwright real-browser regression including >100 Variant batching;
- Local verification: Node 8/8 PASS, Django 15/15 PASS, Playwright PASS, Django check PASS with known warning, no migration drift;
- no Production/Host/DB mutation.
## 2026-09-02 — Phase49.3I.53G
- recorded Production partial migration state: Website 0024 + Store 0037/0038 applied; Store 0039 failed before recorder commit; 0040–0042 pending;
- found duplicate schema declaration: ProductVariant.support_weight_grams already exists from Store 0033 and was incorrectly AddField'ed again by 0039;
- changed 0039 ProductVariant support weight to AlterField;
- added `AddFieldIfMissing` for genuinely new 0039 columns to safely recover a persisted MySQL DDL prefix;
- added `scripts/host/phase49_3i53_partial_0039_resume.sh` with exact recorder/schema forensics and fresh partial-state backup before repair;
- added focused migration contract test and real MySQL AddField idempotence probe;
- broad MySQL-from-zero test attempts were retired after exposing unrelated old/third-party migration limitations before the 0039 boundary;
- final Product Admin workflow `33666085743` PASS including real MySQL probe; Single Active AI `33666085841` PASS; Variant/Profile `33664796042` PASS on same migration implementation.

## 2026-09-02 — Phase49.3I.53F
- recorded that Production source fast-forward to `b372586a...` succeeded before the deploy paused;
- DB migrations/static/restart remain unapplied;
- fixed Site bootstrap dependency on eager desktop AI transport imports;
- `ai.model_policy` provider client is lazy while preserving mature `AIProviderClient` patch seam;
- `ai.product_content` loads `AIContentService` only for explicit AI Generate;
- added Django-without-httpx startup regression;
- added exact `httpx==0.28.1` install/version/`pip check` gate to normal Production deploy;
- added `scripts/host/phase49_3i53_postmerge_resume.sh` for the current already-promoted source state;
- resume re-verifies valid rollback backup, creates fresh pre-migration DB backup, requires exact migration plan and completes receiver verification;
- first 53F CI exposed a compatibility test seam and was fixed before final PASS;
- Product Admin `33663316332` PASS; Single Active AI `33663316324` PASS.

## 2026-09-02 — Phase49.3I.53E
- fixed Production backup helper import context when executed from outside the repository;
- helper now requires `PHASE49_PROJECT_ROOT`, validates project markers and prepends the project root to `sys.path` before Django setup;
- deploy runner passes the verified Production root explicitly;
- self-test covers project-root/sys.path binding plus existing gzip round-trip;
- second Production attempt stopped before any merge/migration/restart;
- Product Admin CI `33661199115` PASS; Single Active AI `33661199159` PASS.

## 2026-09-02 — Phase49.3I.53D
- fixed Production MySQL backup compression: mysqldump stdout is now piped through the parent Python gzip encoder instead of being attached directly to a GzipFile descriptor;
- added `scripts/host/phase49_3i53_mysql_backup.py`;
- helper redirects stderr to a private file, removes partial output on error, verifies gzip magic and mysqldump/MariaDB dump signature;
- deploy runner extracts the exact helper from fetched GitHub target and still requires `gzip -t` + SHA256 before `PREDEPLOY_BACKUP_VERIFIED=YES`;
- first Production attempt stopped before merge/migrate when invalid gzip was detected;
- fixed CI self-test argv overflow by generating the large fixture in the child process;
- final Product Admin CI `33659707983` PASS and Single Active AI `33659707957` PASS.

## 2026-09-02 — Phase49.3I.53C
- accepted clean Production read-only audit: MySQL DB correct, Store 0036/Website 0023 applied, Store 0037–0042 + Website 0024 pending;
- corrected effective Production Media path evidence to `/home/sfkilvrs/3dprinthub/media`;
- recorded active Material=13, PrintQuality=5, Bridge token configured, disk/inode headroom and mysqldump availability;
- added `scripts/host/phase49_3i53_production_deploy.sh`;
- deploy runner verifies live target/ancestry/exact migration-file delta and baseline migration recorder;
- creates checksum-verified Git bundle, environment, pending-import and MySQL backups before source promotion;
- validates exact target MigrationExecutor plan before applying migrations;
- post-migration requires in-process publish readiness, collectstatic, Passenger restart, authenticated Bridge health/readiness and public home/store HTTP 200;
- no automatic destructive rollback on failure; verified restore evidence is preserved;
- deploy-runner CI `33658713537` PASS; Single Active AI `33658713594` PASS;
- rollback branch `rollback/phase49-3i53-predeploy-host-198fa8e-20260902` created at actual Host baseline.

## 2026-09-02 — Phase49.3I.53
- added authenticated Site publish-readiness endpoint;
- readiness checks required migration rows, required receiver schema, pending/media storage, Bridge token configuration and active Material/PrintQuality prerequisites;
- Desktop bulk Product publish checks readiness before FTP/package/import;
- Settings now distinguishes Bridge connectivity from receiver publish readiness;
- missing readiness endpoint on an older Site is reported as blocked receiver rather than broken Bridge;
- added Production read-only audit script under `scripts/host/`;
- audit checks repository/HEAD/worktree/runtime/MySQL/migrations/storage/prerequisites/disk/backup tooling and performs no deploy/migration/restart;
- no new Django migration;
- Site `33652584032`, Variant/Profile `33652583964`, audit contract `33652996666`, final Qt `33653229142`, Single Active AI `33653229219`, Portable `33653229400` PASS;
- Portable regression 235 PASS; artifact `9855771656`; SHA256 `a6bebd3c10a56aac1c65a58d5ffb1029382e98c7b0782a4b034a315e60c2f1ed`;
- ERR-49-104 fixed the pre-deploy Bridge-only test/compatibility regression;
- Production/Host/MySQL not changed.

## 2026-09-02 — Phase49.3I.52G
- added persistent redacted acquisition JSONL under the Catalog data root;
- added `پوشه لاگ Crawl` and recent method/quality/image diagnostics to Qt History/Report;
- separated `discovery_ready` from full Product acquisition success;
- added Product quality validation for meaningful title/data and actual local images;
- added adaptive failover across rich, network capture, classic exact, public HTTP and attached Chrome;
- reused mature resilient image fallback;
- successful method is preferred for following Products;
- added circuit breaker after all distinct methods fail or Product URL/source is invalid;
- later selected rows remain untouched/new after circuit break;
- permanent Crawl `بازیابی دیتا + عکس` opts into adaptive recovery;
- fixed ERR-49-102 and ERR-49-103 compatibility regressions;
- runtime `bf1fafdb38233a23e13a5715ffac72f772412005`: Qt `33644903042`, Single Active AI `33644902970`, Portable `33644902962` PASS;
- dedicated suite 27 PASS; portable regression 235 PASS; artifact `9852476786`; EXE SHA256 `f3e0bce9e5d3b40317b5fd37cff8a5fc6ff1d5a2cef6f5b1bf84dc6f6699c310`;
- no migration, destructive media operation, Host change or Production write.

## 2026-09-02 — Phase49.3I.52F
- added permanent Crawl `انتخاب ناقص‌ها` bulk selector;
- added 5/10/20 image recovery target;
- added `بازیابی دیتا + عکس` for selected Crawl rows;
- complete Product + sufficient local images are reused without network;
- incomplete existing Products use mature safe source refetch;
- orphan terminal identities can be explicitly rebuilt from Product URL;
- URL slug supplies readable identity before receive;
- split crowded queue actions into separate selection/data rows;
- renamed queue status recovery to `بازگردانی به صف`;
- Qt `33637452385`, Single Active AI `33637452588`, Portable `33637452243` PASS;
- 227 portable regressions PASS; artifact `9849484898`; SHA256 `f0150359fd36c7ead84599ccd0b799797ed48e85e4c6eac1d191abc3f0315a64`;
- no migration, destructive media operation, Host change or Production write.

## 2026-09-02 — Phase49.3I.52E
- fixed permanent Crawl inventory image misses from mature refetch/source-refresh sibling folders;
- added read-only lookup for `_refresh_latest`, `_refetch_*`, and `_bulk_refetch_*`;
- fixed lazy MakerWorld card Preview extraction for srcset/picture/data-lazy/background-image sources;
- duplicate Search reruns now refresh candidate Preview evidence without duplicating identity;
- Qt shell reports `Phase49.3I.52E`;
- Qt `33632062812`, Single Active AI `33632062877`, Portable `33632062880` PASS;
- 223 portable regressions PASS; artifact `9847317893`; SHA256 `f9bcfc0770a38b0c8eabc9f2deab7c05b2c4d8b577fd25eb540ea9b65f7dc970`;
- no migration, destructive media operation, Host change or Production write.

## 2026-09-02 — Phase49.3I.52D legacy image-path + Crawl numeric layout repair
- verified mature Windows storage: `D:\projects\3dprinthub-catalog-manager\collected\<source>\<external_id>\images`, with `seo_images` preferred when present;
- fixed Qt Crawl cards that could report no Preview while real downloaded files already existed in the mature collected tree;
- added read-only identity-path image discovery even when a Crawl row is not linked to a Product id yet;
- added case-insensitive source-code Product matching for legacy `MakerWorld`/current `makerworld` drift;
- cards and table now report the real local image count for those rows;
- live single-candidate review can show mature local images without Product linkage;
- retained `D:\projects\3dprinthub_catalog_center\collected` only as a secondary read-only compatibility fallback;
- fixed RTL QSpinBox crowding for requested Product count and per-Product image limit using LTR numeric controls, safe width/padding and explicit grid spacing;
- runtime `a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`: Qt `33628825851` PASS, Single Active AI `33628825772` PASS, Portable `33628825715` PASS;
- Portable release regression 221 tests PASS; artifact `9846044486`; EXE SHA256 `c08aa1e9d12926203cb59c580aab6c606c2b0e259ad83df37aa3b3abec86c22a`;
- no migration, destructive file operation, Host change or Production write.

## 2026-09-02 — Phase49.3I.52C Crawl visual review recovery
- restored Preview-first visual cards in Add Product/Crawl so Product title/thumbnail is visible before full receive;
- current Search now clears the previous live result workspace and remains scoped to that Search/Listing URL;
- cards report image state/count and full receive emits per-image progress such as 3/5 and 5/5;
- selected collected Product now exposes an actual local image review strip with total image count and local-displayable file count;
- shortened dense receive/bulk button labels while keeping complete behavior descriptions in tooltips;
- corrected the Qt sidebar/About phase identity from stale `49.3I.48` to `49.3I.52C`;
- restored explicit Qt MultiSelection, select-all/clear and selected-count feedback for current Search and persistent Crawl inventory;
- selected transfer now returns Product ids and navigates to Products; already-collected identities route to their existing Product;
- persistent Crawl inventory reuses discovery-candidate/legacy Preview title and thumbnail evidence;
- added explicit Product source action `دریافت داده و عکس بیشتر از لینک محصول` with source-only safe recovery that preserves operator Persian content, final price, sale approval and publish state;
- added dedicated 3I.52C regression coverage;
- fixed ERR-49-097: Portable release regression now installs the Qt requirements required by the new Qt test instead of dropping the regression;
- final Qt run `33625988684`, Single Active AI `33625988674`, and Windows Portable `33625988663` PASS on `f43c7aa464948832ba349543f94c94498490ab25`;
- Portable release regression: 218 tests PASS; artifact id `9844889166`; EXE SHA256 `cd54431bd29bad76990c17eb818671e3f32c4d53a244cdc07132f5d93a532f4b`;
- no Django migration, Host change, Production deploy or Production MySQL write.

## 2026-09-02 — Phase49.3I.52 / 3I.52B
- made Django Admin a canonical fallback Product authoring surface using the existing Product/Profile/Variant commerce authority;
- added root `ai/` shared Product AI policy/playbook, Persian Structured model probe, verified-free-first/low-cost fallback policy and environment-only Host secret boundary;
- added Preview-before-Apply Site AI that cannot change operator-owned pricing/stock/material/color/license/factual production data or publish state;
- completed Bridge Product payload parity for source identity, category slug, pricing strategy, pricing inputs and technical summary;
- added bounded Product offset pagination for Site→Windows reconciliation;
- added Windows `دریافت تغییرات سایت`, Site-only non-publishable Local mirrors and revision-aware clean-update/dirty-conflict behavior;
- added fail-closed Site revision verification before republishing an existing Product;
- preserved the mature Batch 8.5 → FTP → Bridge → public HTTP verification path after the revision gate;
- owner Local gate is now `49.3I.52.1`;
- ERR-49-096 records the missing timestamp import and Bridge test-fixture correction;
- final tested source `6d19bed7659b9ca4cd54ff1ffd1323ec423bea6a`;
- Qt `33619876564`, Portable `33619876411`, Single Active AI `33619876317`, Admin/Bridge `33619558467`, Variant/Profile `33619558562` PASS;
- no new Django migration, no Production MySQL write, no Host/Production deploy.

## 2026-09-02 — Phase49.3I.51
- enlarged Product image review while preserving multi-image selection and bulk image actions;
- restored fixed source-page open behavior and MakerWorld URL Source auto-detection in Crawl;
- added live Discovery/Receive result presentation;
- added explicit `پیش‌فرض` Profile fallback using 100 g model, 50 g support and 60 min when source production facts are absent;
- fallback Profile now matches all active PLA/PETG-family Filaments, including variants such as PLA-CF/PLA Silk/PETG-HF;
- split Filament management into Filaments / Materials / Brands / Colors;
- changed Filament Brand/Material/Color identity to managed registry selection and added rename propagation/collision guards;
- preserved optional Filament/Brand/Material descriptions plus Material reference price/kg;
- restored Filament description through Qt table/edit normalization;
- added selected/full Filament Site Sync over the existing authenticated Bridge without requiring FTP;
- full Site reconciliation includes inactive Local Filaments;
- added persistent Site FilamentBrand and optional Brand/Material/Filament descriptions;
- kept Material print/supervision rates visible in Django Admin;
- Bridge contract is `phase49-filament-library-v3`;
- candidate migrations added: `website.0024`, `store.0042`;
- final Windows Qt `33611776817`, Portable `33611776806`, Site/Admin/Bridge `33611936196`, and Single Active AI `33611936216` PASS;
- Production/Host/MySQL remain untouched.

## 2026-09-02 — Phase49.3I.49
- added guarded multi-select Product ready/publish actions to Qt Products;
- added reusable bulk publish service over the mature Batch 8.5 / FTP / Bridge / public HTTP verification path;
- successful ACKs now move Local Products to the existing Published lifecycle state; failures never do;
- added explicit ready/published labels in Product Gallery/Table;
- completed full existing Slider presentation-field round-trip between Desktop, Bridge, ProductCatalogProfile and HomepageHeroSlide;
- reorganized ProductCatalogProfile and Hero Slider Admin around task-first content, responsive composition, motion/timing, publish and collapsed sync diagnostics;
- expanded owner Local gate through 3I.49;
- added dedicated Qt and Django regressions;
- Windows Qt run `33596830380`, Single Active AI run `33596830268` and Admin run `33596562467` PASS;
- no Django migration, Production deploy, Host change or secret migration.

# CHANGELOG

## 2026-09-01 — ERR-49-088 Windows PowerShell 5.1 owner-gate repair
- fixed the Phase49.3I.47 Local runner ParserError caused by one non-ASCII Persian QA label violating the existing ASCII-only runner rule;
- runner is now `49.3I.47.2`;
- CI now rejects any non-ASCII byte and parses the owner gate under Windows PowerShell 5.1 before the existing `pwsh` parser/stdin regression;
- exact source `36a710953276aae99fa668f477ad5569f8dc23ba`: Qt full parity run `33511403943` PASS and Single Active AI run `33511403901` PASS;
- Production/Host/DB migrations untouched.

## 2026-09-01 — Professional specialist-commerce design architecture
- reviewed owner File Library constituent references for UX/IA, typography, design systems, brand identity, 3D UI and SEO/performance;
- added `docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`;
- established IA-first, progressive-disclosure, restrained specialist trust, Persian typography, accessible state, server-rendered SEO and optional/lazy 3D principles;
- book framework examples do not replace the current Django architecture.


## 2026-09-01 — Phase49.3I.46 / ERR-49-086 Catalog lazy loading + acquisition parity

### Added
- incremental Product Gallery loading in 50-Product pages;
- incremental Product Table/Detail loading in 20-Product pages;
- incremental persistent Crawl inventory loading in 100-row pages;
- bounded Product/Crawl count/page APIs and planner indexes;
- restored Classic Isolated, Classic Exact, Network Capture, Chrome Attached 9222, Saved HTML, Browser DOM and Public HTTP acquisition choices;
- Chrome profile, 9222 launcher, multi-source harvest, public model-file option and source-refresh operations in Qt;
- source refresh history while preserving operator-owned editorial/pricing decisions.

### Changed
- Qt Product list surfaces use lightweight list projections rather than full Product payload reads;
- Product search/filter/sort is pushed to the database page boundary;
- Crawl page identity resolution is bounded to the displayed page;
- Gallery uses Qt batched layout plus `fetchMore` rather than eager full-list layout.

### Verification
- code `a659155da4a4a41e01e926b2ac1263a1756c24e6`;
- Qt Full Parity `33500317538` PASS;
- Windows Portable `33500317554` PASS;
- Single Active AI `33500317788` PASS.

### Safety
No Django migration, no Production/Host change, no destructive Catalog rewrite. Rollback: `backup/pre-phase49-3i46-catalog-lazy-acquisition-parity-20260901`.


## 2026-09-01 — Catalog Center 8.9.10 / ERR-49-085

### Added
- OpenRouter JSON-mode Product support with exact local JSON-schema validation.
- Persistent Qt Crawl inventory browser over existing `discovered_urls`.
- Product lifecycle + SEO readiness badges/borders.
- Bulk Product archive, reversible reject/tombstone and restore.
- Bulk Crawl queue add/reject/restore.
- Explicit Qt release markers for OpenRouter, semantic translation, final SEO WebP, Crawl inventory, Product lifecycle and Slider UX.

### Fixed
- bounded TLS/connect retry for transient OpenRouter handshake/connect failures;
- false equivalence between `response_format` and strict JSON Schema;
- semantically broken Persian lamp/Product titles such as the owner-reported Driftbloom example;
- `AI همه مراحل محتوایی` not reopening AI-owned finalized stages for explicit repair;
- Qt showing source/cache JPG/PNG instead of final SEO WebP;
- image SEO metadata edits not rebuilding the actual WebP/SEO filename;
- Stage 6 spin-arrow-heavy numeric input;
- hidden persistent Crawl records and unclear Product state;
- stale 8.9.9 release/version contracts after the 8.9.10 bump;
- Qt CI path filter now includes version/manifest/config/legacy-launcher contract changes.

### Verification
- runtime/package checkpoint `205ceff6b7033e2fcd6f03c25dc8a81720ae067d`;
- Qt CI-contract checkpoint `12284a255d27451b9160eeb48bc289f4f34fdc16`;
- Single Active AI `33488996741` PASS;
- Modern Acquisition `33488996767` PASS;
- Portable Release `33488996802` PASS;
- latest Single Active AI `33489296415` PASS;
- latest Qt full parity `33489296349` PASS.

### Artifact
`3DPrintHub-CatalogCenter-v8.9.10` — artifact ID `9793033040` — digest `sha256:68099747e151677fa355dcc4f0dad7d290a5f35ce8ad3ad5ff739dfba88e5533`.

Production/Host/Django migrations were not changed.


## 2026-08-31 — ERR-49-084 Product AI Link fallback + verified persistence
- isolated Product #309 MakerWorld 403 to the pre-Provider Link source fetch; changing OpenRouter models could not affect this failure;
- Link mode now falls back once to already persisted Product/Crawl evidence on explicit 403/429 instead of repeating the same blocked HTTP request;
- saved-data fallback remains grounded in existing source title/description/spec/category/author/license/metrics and does not invent operator-owned material/color/price/stock facts;
- added requested/effective source truth and a Qt status note when Link falls back to saved data;
- added pre-source scope guard so locked/no-work stages do not fetch the source or call a Provider;
- AI stage writes are now re-read and field-by-field verified before `changed_fields` can report success;
- all `openrouter/auto*` variable-router IDs, including `openrouter/auto-beta`, are rejected as deterministic Product defaults;
- regressions cover 403 fallback + real Stage-1 persistence, no-call locked scope, no-op DB write failure, and auto-beta rejection;
- code checkpoint `0c67fa30493d100b99ec37314586e0491ecbcda5`;
- CI `33409112402`, `33409112322`, `33409112381`, portable `33409112367` PASS;
- rollback `backup/pre-err49-084-ai-link-fallback-apply-verify-20260831`;
- no migration, Host, Production, secret or default-launcher change.

## 2026-08-31 — Phase49.3I.42C Classic + Hybrid acquisition controls + ERR-49-081 Local gate hardening

## 2026-08-31 — ERR-49-082 OpenRouter Product Model Gate
- Added output-modality and product-purpose filtering to the live AI model catalogue.
- Separated native Structured JSON support from Tools/Tool Calling.
- Excluded media/music/audio/image/embedding/rerank and coding-specialist models from Product recommendations.
- Changed OpenRouter Product Structured requests to strict JSON Schema with `require_parameters=true`.
- Removed OpenRouter prompt-only JSON compatibility fallback for Product Structured work.
- Added persisted non-secret verified model capability profile and Product AI preflight.
- Improved Settings badges/details for JSON✓, Tools-only, coding-specialist and non-text models.
- Added regressions reproducing the Lyria and North Mini Code failures.
- Final verification on `0421bccff040ced53513625af95d05e0c8c27a9a`: Qt/Crawl/AI `33399095190` PASS; Single Active AI `33399095198` PASS; Portable `33399095224` PASS.
- Production/Host/Django migrations/default launcher untouched.


## 2026-08-31 — Phase49.3I.42C3 Add Product + OpenRouter/Crawl parity

- Restored the visible Add Product/Crawl workflow in Qt with Automatic, Search/Listing, Category URL, Site Crawl and Direct Product modes.
- Preserved Classic browser continuation and Hybrid structured-first acquisition over the mature 3I.43–45 engine.
- Added live AI model catalogue enrichment: free flag, internal Persian ranking, Structured/JSON hints and Provider pricing.
- Added model filters, per-run AI cost estimation/confirmation and a real Persian structured Product probe.
- Added diagnostic dialogs for AI/Crawl errors with execution context and detailed copyable text.
- Extended the repository-owned Local gate and Qt CI markers/tests.
- Verification: `33394215803` PASS; Single Active AI `33394215742` PASS on code checkpoint `ba3d1358d91aa78719f618630c290abf97ee8427`.
- No Django migration, Production, Host, default-launcher or media change.


- migrated live acquisition controls into Qt Operations over the existing ApplicationKernel/AcquisitionCore;
- preserved the old `Classic` Search-Link + browser continuation behavior rather than replacing it;
- added explicit `Hybrid` strategy using the mature 3I.43–45 robots/pooling/cache/Sitemap/freshness/unseen intelligence before browser fallback;
- added direct single-Product and Listing batch receive, requested Product count, per-Product image cap, retry-failed, safe stop, queue reset, progress and recent-run status;
- rich Product receive persists source title/description, author, license, category/tags/specs/snapshot and bounded selected images into the existing Catalog authority;
- classic continuation, hybrid browser avoidance, rich receive, listing-scoped pending queue and robots denial have dedicated regressions;
- 42C code checkpoint `3f7038b52723aa2b70cd12d4c1a617c50d0ad4d8` passed the Windows Qt/full-parity, portable and Single Active AI checks;
- owner Local then passed repo guard, checksum DB backup and dependency verification but the pasted Playwright probe failed because multi-line Python was sent through Windows `python -c` quoting;
- added repository-owned `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` at `71c55010bc900e8d3c1afd7cea71441193db68eb`, using Python stdin and installing Chromium only for a real missing-browser error;
- added Windows CI syntax + PowerShell→Python stdin regression guard at `e6980fcfb2bdc72846e007e9d935290225dcb39e`; Phase49.3I.42C run `33386654632` PASS;
- Production, Host, Django migrations and default launcher remain untouched.

## 2026-08-31 — Phase49.3I.42B2 requested Product/Settings parity

- Added shared Qt parity cores for categories, stage state, commerce/Profile, Filament, AI providers and Site connection.
- Added Filament create/edit/deactivate with mature inventory/rate/preheat fields.
- Added Product list description + real sorting and Persian/source title visibility.
- Added Profile Matrix: size/dimensions × multiple weight/support/time rows × many Filaments/colors/prices.
- Added image dimensions/file-size/Alt/SEO metadata view.
- Added full Content/SEO, Source/License/Specs, homepage slider and readiness/publish editors.
- Added red/pending/green stage truth and explicit save/finalize/unlock.
- Added one process-wide AICore wired to mature Link/Saved Data/Screenshot and exact saved Provider/Model/key.
- Added AvalAI/OpenRouter/Google Gemini/OpenAI Provider Hub with searchable model list/test/default selection.
- Added FTP/Bridge settings/test with secrets retained in Credential Store.
- Windows Qt run `33369749205` PASS; Single Active AI `33369749123` PASS.
- Code checkpoint: `c3b0105eaa6c6141eb6d6d8463a96d547101564c`.
- No Django migration, Host or Production change.
- Qt live Scan/Crawl/Acquisition controls remain Phase42C; legacy launcher remains default.

# PROJECT CHANGELOG

## 2026-08-30 — Phase49.3I.42B1 Qt Kernel + first Legacy parity adapters
- owner accepted the Qt6 shell/menu direction but correctly rejected the missing legacy capability parity;
- added a long-lived `ApplicationKernel` and `CoreRegistry`;
- registered one Product, Image, Filament, Acquisition, Publish and AI core per process;
- established one shared AI engine boundary for future Qt callers;
- restored folder-style Product presentation in Qt with local-only thumbnails and a detail image preview;
- added the first real editable Wizard adapter for Stage-1 title/category with mature Stage-lock protection and explicit unlock;
- added real local Product image presentation in Stage 3;
- preserved legacy `launch.py`, mature SQLite and all existing business/domain implementations;
- code checkpoint `0b826dccabcb3d98d5f5b4cca6543d7547ff8773`;
- Qt6 Windows CI `33319343447` PASS;
- Single Active AI CI `33319343464` PASS;
- rollback `backup/pre-phase49-3i42b-qt-core-parity-20260830` → `3d32c2510ee0fee2c5929e35acc79c32bdb05acb`;
- Production/Host/Django migrations untouched.


## 2026-08-30 — Phase49.3I.45 Incremental Discovery Intelligence
- reviewed the new owner-supplied GUI, FastAPI and web-scraping references and added a permanent engineering index;
- reconciled version-sensitive recommendations against current official Qt for Python, FastAPI, HTTPX, Playwright, Scrapy, RFC 9309 and Sitemaps documentation;
- preserved Django Production and the mature 3I.43/44 acquisition runtime instead of introducing a second web backend/crawler framework;
- added `acquisition_discovery_observations` to Catalog SQLite for metadata-only URL discovery history;
- added direct-child Sitemap XML parsing with `lastmod`, `changefreq`, and `priority`;
- newest nested Sitemaps are processed first inside the existing bounded document budget;
- unseen Catalog Products rank before already-known Products;
- custom sources without an exact regex can discover bounded model-like paths from Sitemaps;
- nested image/video extension `loc` entries are not treated as Product URLs;
- build advanced to `2026.08.30.3` while version stays `8.9.9`;
- dedicated Windows acquisition run `33313008595` PASS;
- Single Active AI run `33313008558` PASS;
- source checkpoint `846cb63038a79cfe450f5a60aa66e531cf6fe0de`;
- rollback `backup/pre-phase49-3i45-book-driven-discovery-intelligence-20260830` → `3616bf222f394b769cb2e3198164d735fca5267b`;
- ERR-49-078 fixed robots policy classification: 4xx-unavailable stays non-blocking, while 429/5xx/network-unreachable fail closed; Windows acquisition CI `33313008595` PASS includes the fix;
- no Host, Production MySQL, Django migration, media, secret or access-control change.


## 2026-08-30 — Phase49.3I.42 Qt 6 Desktop Modernization foundation
- reviewed two owner-purchased PyQt5 GUI references and added a project-specific architecture/UX knowledge index;
- selected current PySide6/Qt6 for the new presentation layer while preserving the mature Tk runtime;
- added isolated `catalog_center/qt6` presentation package and `qt_launch.py` preview launcher;
- added permanent sidebar routing, QMainWindow, QStackedWidget, seven-stage Product Wizard shell, QSplitter, menu, toolbar, status bar and QSettings persistence;
- added centralized QAction registry and Ctrl+K command palette;
- added Product/Filament Model/View tables and Filament proxy filtering;
- added light/dark QSS themes and RTL application direction;
- added QThreadPool/QRunnable signal worker contract for responsive long-running operations;
- pinned preview runtime to PySide6 6.11.2 in a separate requirements file;
- added Windows offscreen Qt6 CI and legacy-launcher regression protection;
- initial CI run `33299686593` failed before job creation due invalid `runner.temp` evaluation scope; fixed without repeating the same condition;
- corrected Qt6 run `33299745502` PASS; existing Single Active AI run `33299745499` PASS;
- no DB migration, Host, Production, default launcher, media or secret changes;
- rollback `backup/pre-phase49-3i42-qt6-desktop-foundation-20260830` → `753539b0d76ccf0d185e35add458925628812a44`.


## 2026-08-29 — Phase49.3I.41 Central Filament Library + grouped Product checklist + Site sync
- replaced the ambiguous Ctrl/Shift Stage-2 Filament selection surface with a grouped one-click checklist;
- added a dedicated Product selection pane showing all currently checked Filaments;
- material groups such as PLA/PETG can toggle all child Filaments in one click;
- moved normal Filament definition/editing into a new main-app `فیلامنت‌ها` library page;
- manufacturer, brand and material are reusable editable selector histories rather than mandatory retyping;
- central editor preserves color type, primary/secondary/tertiary HEX, image, roll weight, stock, purchase/sale/USD+FX, print/supervision and preheat facts;
- live final roll/per-gram calculation remains visible;
- Product checklist save preserves Product-specific fixed price while refreshing global operational Filament facts;
- Stage-2 confirmation now persists the Phase49.3I.41 checklist before readiness/finalization;
- added authenticated Site Bridge routes for global Filament list/upsert;
- Filament Save, Product Filament commit and soft deactivation synchronize to Site without making local save depend on network success;
- added Catalog and Django Bridge regression coverage;
- no new migration; Site contract uses existing `store.0039` and `store.0040`;
- rollback `backup/pre-phase49-3i41-filament-library-sync-20260829` → `92a3f4dfcf64d5fedaf837eb9a37dac028cabd59`;
- Production untouched; owner Local + local Site verification next.


## 2026-08-29 — ERR-49-075 Filament list refresh + authoritative price preview
- owner screenshots showed a newly saved Filament not appearing under the retained filter and a price preview row with zero material/print/supervision/preheat/total despite valid inventory rate;
- fixed the post-upsert return SELECT so immediately saved Filament objects include hourly/preheat/image operational fields;
- selected-Filament edit now delegates through the final 3I.40 editor rather than the stale 3I.39 closure;
- saving a Filament switches manufacturer/material filters to that exact Filament and selects/focuses it in the list;
- pricing resolver refreshes Product Filament snapshots from current global inventory without losing Product-specific fixed price;
- a currently selected unregistered Filament can be priced as a clearly marked draft before explicit Product registration;
- range mode no longer falls into formula component preview; it displays the stored range and directs the operator to formula mode when component calculation is wanted;
- added DB return-contract, pricing-context, editor-delegation and saved-row visibility regressions;
- rollback `backup/pre-err49-075-filament-refresh-pricing-preview-20260829` → `d66c68f36d1fd3e4143d461bccd999046c4baaf7`;
- Production untouched; quick Local QA next, then website receive/sync.


## 2026-08-29 — ERR-49-074 live Filament rate/final-price display restored
- owner ERR-49-073 gate on exact `954c051...`: Catalog backup + SHA256 PASS, compile PASS, exact image regressions 2/2 PASS, OpenRouter-only 4/4 PASS, full Windows stage suite 73/73 PASS, foreground launch/visual acceptance PASS;
- image Metadata issue is accepted fixed and Product reached ready-for-publication state locally;
- restored always-visible Stage-2 final amount for fixed, formula and range pricing;
- formula summary reuses the authoritative material + print + supervision + preheat + assembly calculation and shows min/max across valid Filament × production-row combinations;
- global Filament editor now shows live final roll basis and exact Toman/gram rate from sale-roll vs USD × explicitly entered FX;
- changed operator-facing `Offer` terminology to `Filament` while deliberately retaining internal `offer_*` compatibility identifiers;
- added regression tests for formula/fixed result math, final-rate basis and visible Filament labels;
- enlarged Filament editor for the new calculation surface;
- rollback `backup/pre-err49-074-filament-rate-final-display-20260829` → `954c0516661e6c70145d7f6f395b4e92ceeb40bd`;
- no DB/migration/Host/Production change; Local retest pending, then website receive/sync is next.


## 2026-08-29 — ERR-49-073 image Metadata refresh through confirmed Stage lock
- owner exact `6d5897e...`: ERR-49-071/072 exact 7/7 PASS, OpenRouter-only 4/4 PASS, full Windows stage suite 71/71 PASS, foreground launch PASS;
- explicit Stage confirmation now works outside Images; Stage-2 price/Profile intentionally left incomplete for this QA;
- isolated remaining Images defect: later Content/Source updates changed image SEO signatures, SEO files rebuilt, but image Stage lock blocked the derived DB metadata/signature write;
- added a strict finalizer-owned derived-image persistence boundary for only selected/primary/Alt/Metadata fields;
- Stage-3 confirmation now finalizes current image SEO/Metadata before locking;
- pressing confirm again on an already-confirmed Images Stage refreshes deterministic Metadata and keeps the lock;
- manual Metadata override save now refuses while Images is locked and directs the operator to `اصلاح مرحله`;
- rollback `backup/pre-err49-073-image-confirm-metadata-refresh-20260829` → `6d5897ecefc427c940c690daabc311f85cc6e044`;
- Production untouched; owner Local focused/full/foreground retest pending.


## 2026-08-29 — ERR-49-072 Stage-2 regression fixture schema alignment
- owner ERR-49-071 gate on exact `34c65bc...`: repo/head PASS, fresh Catalog SQLite backup + SHA256 PASS, changed-source compile PASS;
- exact 7-test gate stopped on one deterministic test error before OpenRouter/full-suite/foreground launch: `sqlite3.OperationalError: no such column: price_min`;
- root cause: the new clean test DB initialized minimal Database + Profile/Ledger schemas but omitted the real ProductWorkspace schema layers that create `price_min/price_max` and `pricing_strategy`;
- test helper now calls `ensure_epic49_desktop_schema()` and 3F pricing `ensure_schema()` before Profile/Ledger setup;
- runtime application source and real Catalog DB behavior unchanged;
- fix `1307f4c438de184a930041d365976c2ce018bff8`;
- rollback `backup/pre-err49-072-commerce-test-schema-20260829` → `34c65bc9e39d851b4fd3f7e0d2d4ec9627aed5b9`;
- owner Local rerun pending; Production untouched.


## 2026-08-29 — ERR-49-071 explicit Stage confirmation + historical layout recovery
- executable code/regression checkpoint: `6085ea70d1075c5a1abaca4b4b2efdebe1254829`; Stage-2 explicit confirmation also persists its visible Product type + dimensions before locking;
- current-head GitHub Actions: none attached; Local verification pending;
- owner exact `d4da997...`: backup PASS, compile PASS, exact regressions PASS, OpenRouter-only 4/4 PASS, full Windows stage suite 67/67 PASS, foreground launch PASS, **visual acceptance FAIL**;
- removed mounting of the rejected Stage-1 type/dimensions/use-case panel and returned those existing controls to Stage 2;
- stopped mounting the ERR-49-070 additive Stage-5 panel so the historical source/license surface remains visible authority;
- accepts deliberate `external-other / سایر محصولات` as a real category;
- separates `missing_data` from `pending_finalization` so confirmation does not inflate Product defect counts;
- green Stage tick now means explicitly confirmed; complete-but-unconfirmed is `◌`;
- added independent `✅ ثبت و تأیید مرحله →` footer action and permanently hides the repaint-prone legacy Next widget;
- confirmation persists current Stage before validation, writes its lock, refreshes and advances;
- actual visible title-only AI button now routes through the same Stage-1 runtime guard/OpenRouter-only engine;
- rollback `backup/pre-err49-071-stage-confirm-rollback-20260829` → `d4da99744659d06ebe5c04fd69532cd0e03db3e8`;
- Production untouched; owner Local retest pending.



## 2026-08-29 — ERR-49-070 Stage-5 clean-schema and visible-panel recovery
- owner ERR-49-069 Local gate: compile PASS, OpenRouter-only 4/4 PASS, 67-test Windows contract stopped before launch with one schema error and one missing-visible-contract failure;
- added `technical_summary_fa` to canonical Catalog SQLite self-schema;
- implemented Stage-5 `منبع و مجوز کامل` panel for source/designer, Persian license, technical summary and technical-features JSON;
- added persisted-state refresh for those controls;
- Stage-5 finalization now maps the visible Persian license label to the stored code;
- extended regressions for clean schema and real Stage-5 builder definitions;
- rollback: `backup/pre-err49-070-stage5-schema-panel-20260829` -> `382a34fa6e876dc7098c8152c98c7cb076d508e8`;
- Production untouched; owner Local rerun pending.



## 2026-08-29 — Catalog Center 8.9.8 Stage Contract + OpenRouter-only Recovery (ERR-49-069)
- owner exact Local `3f43260...` gate: backup/checksum PASS, compile PASS, 60/60 focused tests PASS, canonical foreground launch PASS;
- real Product 63/295 UI still reproduced late footer repaint, Stage ownership drift, out-of-scope AI defect counting, overlapping Product AI jobs and AvalAI fallback;
- base 3B refresh now always yields to final 3I.39 footer authority; legacy Next persists before readiness and delegates to final confirmation;
- restored Stage-1 Product type/dimensions/use-case controls and both stage-specific/global persistence;
- restored Stage-5 source/designer/license/technical summary/features controls and stage-specific persistence;
- legacy title-only AI delegates to the final Stage-1 engine; deferred error text is frozen safely;
- single-stage repair and 3I.40 completion progress now count only the selected Scope while whole-product runs keep global truth;
- one app/process Product-AI guard blocks concurrent Product Workspace AI jobs;
- Product AI candidates are now OpenRouter-only: saved model Primary + optional `openrouter/free`; AvalAI/Google/OpenAI are not fallback Providers;
- focused regressions updated for OpenRouter-only policy, late repaint protection, Stage-1/5 persistence, Scope-aware completion and single-job behavior;
- executable-code hotfix head `136011971dea907ac777b3e66190dd27982a0c38`;
- rollback `backup/pre-err49-069-stage-contract-openrouter-only-20260829` → `3f43260db669b458a682f594b5d50eb5221b9ef3`;
- Production/Host/Django schema/media/secrets untouched; owner Local retest pending.



## 2026-08-29 — Catalog Center 8.9.8 Windows Stage Confirmation Recovery (ERR-49-068)
- owner rerun on `0191a07...`: exact prior failure PASS, focused 43-test set PASS, canonical foreground launch PASS;
- real Product 63 still exposed a Windows workflow deadlock: manually filled Stage 1 had no practical visible confirm path and the mature Next flow read persisted readiness before saving current widget values;
- historical comparison confirmed the old 3B footer Next/AI flow and later 3I.36 separate stage-finalization rail had become disconnected in the final visible composition;
- restored fixed footer `✅ تأیید و مرحله بعد →`, `✨ پرکردن ناقص‌ها با AI`, and `✏ اصلاح مرحله`;
- confirm now uses stage-specific persist/finalize before advancing and is reasserted after Wizard refreshes;
- rebound actual already-created legacy Tk AI buttons across the whole Workspace to final 3I.39 callbacks;
- exact source identity tokens may remain inside otherwise-Persian SEO/title/description; arbitrary Latin remains invalid;
- prevented an OpenRouter-shaped key from being sent to another Provider and stopped fallback Providers from inheriting the primary Provider model;
- fixed deferred exception callback by freezing redacted error text before scheduling;
- rollback `backup/pre-err49-068-windows-stage-confirm-20260829` → `0191a07f980d3cf5ba48ed1379a1c9da98c39e1b`;
- Production/Host/Django schema untouched; owner Local focused test + foreground Product 63 QA pending.



## 2026-08-29 — ERR-49-067 Locked-stage Test Fixture Alignment
- owner Local pulled `9f3b765...`, created checksum-verified Catalog SQLite backup, and passed Python compile;
- focused gate ran 43 tests with one deterministic error before foreground launch;
- failing test was the locked Quick/Content immutability regression, but its mocked `seo_description_fa` contained Latin `AI`;
- ERR-49-066 intentionally requires Persian-only SEO title/description, so runtime validation correctly rejected the stale mock before lock behavior was exercised;
- runtime checker remains strict; only the fixture wording was changed to fully Persian placeholders at `38cb415bc12d7ec08943809fd14f3478b3ddac1b`;
- rollback `backup/pre-err49-067-seven-stage-test-fixture-20260829` → `9f3b765e28f9b9adda1e7713dbc48c1255a52c1c`;
- Production untouched; owner Local rerun pending.



## 2026-08-29 — Catalog Center 8.9.8 Readiness Ownership / Checker Alignment (ERR-49-066)
- owner Local retest of `c679c66...` passed 12 targeted tests but real Product 63 still remained red after persisted AI content;
- audit proved the final repair loop classified 5 Content defects as AI-fixable, accepted a fallback response, then changed 0 fields and stalled;
- removed duplicate readiness ownership: Persian title is Quick-only; selected-image Alt is Images-only; Content owns descriptions/SEO/search text;
- added persisted source-identity-aware Persian validation for title/description while keeping SEO and keyword/tag/hashtag text Persian-only;
- made `_field_needs_fill()` use the same semantic rules as the readiness checker, including invalid non-empty lists;
- changed guided-wizard red stars/icons/Next gating to use `data_ready/missing_data`, keeping explicit operator finalization separate;
- rebound mature full-AI/link/current-stage aliases to final 3I.39 seven-stage repair authority;
- added focused regressions for stage ownership, source identity, checker/repair agreement, data-ready navigation and final AI entrypoint authority;
- rollback `backup/pre-err49-066-readiness-checker-alignment-20260829` → `c679c66d8c6554ff14e5705b7eb3aada24495990`;
- no DB/schema/media/secret/Host/Production change; owner Local regression/foreground retest pending.



## 2026-08-29 — Catalog Center 8.9.8 SEO Readiness Reconciliation Hotfix (ERR-49-065)
- owner QA confirmed the new professional Stage-2 / seven-stage workspace renders after ERR-49-064;
- seven-stage AI persisted Persian/SEO fields but some red readiness/help widgets remained stale after completion;
- added a post-AI reconciliation boundary that rehydrates the Product from Catalog SQLite, reloads the workspace, refreshes lock/guided-wizard/readiness surfaces, and leaves 3I.40 readiness as the final painter;
- the same reconciliation runs again after a short UI settle delay for both whole-product and single-stage repair;
- source `b9eb9d74b0c0c0be49ca8d04a4333750e68e93f4`;
- regression `375961a1621c43f168b7c3fd76523c6d3c9c9a26`;
- rollback `backup/pre-err49-065-seo-post-ai-refresh-20260829` → `3edda5ffe98d8c37dd66e3e7fc0d6eab3ec6c554`;
- no Provider/source/Offer/Profile/schema/Host/Production change; owner Local targeted test + foreground retest pending.



## 2026-08-29 — Catalog Center 8.9.8 Owner Visual-QA Hotfix (ERR-49-064)
- foreground owner QA on canonical `D:\\projects\\3DPrintHub` proved the correct 8.9.8 source/branch was running;
- opening Product 63 raised a Tk `pack`/`grid` geometry conflict in `phase49_3i35_operator_ledger.build_material_actions()`;
- the exception occurred before 3I.39/3I.40 ProductWorkspace wrappers completed, explaining why the owner still saw the older Stage-2/SEO UI;
- modern material/color picker presence now suppresses the obsolete 3I.35 Listbox action row instead of mounting it into the grid-managed legacy card;
- added executable regression proving no obsolete `ttk.Frame` mount occurs when the modern picker marker exists;
- source fix `aa37dcf916dfab71409738f7087a171daffe4a0a`;
- regression `9a3ebd43b22a50ac1447b90cae159dcffb1ed451`;
- rollback `backup/pre-err49-064-stage2-geometry-20260829` → `c62df9dd1bbfee4cfa915beed6f9523efaa4937f`;
- Production untouched; owner Local retest is the next gate.


## 2026-08-29 — Catalog Center 8.9.8 / Phase49.3I.40 + Store 0040
- preserved the mature 3I.38 Crawl/Direct Link/parser/image/file acquisition path and extended only the final Stage-2/readiness boundaries;
- Stage 2 now follows manufacturer → filament/material → color → Product Offer registration → pricing → production rows → Profile identity/dimensions;
- fixed multi-brand selection scope so registering eSUN/Bambu/other filtered Offers does not erase previously selected manufacturer Offers;
- separated global filament Offer inventory/rates/preheat from Product-specific fixed price per exact Offer;
- added Catalog color preview with explicit HEX/name fallback and optional filament image access;
- kept production weight/print-time/support in the upstream production rows; Profile identity remains name/size/actual dimensions with snapshot registration;
- hardened readiness UX to distinguish real missing data from complete data waiting for operator finalization;
- blocked cosmetic terminal 100% until final `ai_fixable_count == 0`; remaining AI defects stop below 100 and are reported;
- kept AI source authority at Link / Saved-Crawled Data / Screenshot; Repair is an operation, not another source;
- added Store migration `0040_phase50_filament_offer_operations` for hourly print/supervision, preheat hours/temperature/cost and filament image URL;
- first Store 0040 run `33246706102` failed on Decimal string representation only; migration plan/apply/no-drift had already passed;
- corrected tests to compare Decimal values numerically; Store run `33246843145` PASS with full SQLite migration through 0040 and 21 regressions;
- Catalog targeted run `33247729316` PASS;
- final Single Active AI run `33247815007` PASS;
- Windows Portable run `33247815027` PASS on `55139b909f214f33994d76bc1e6fdfd028b5d6c7`;
- Catalog Center `8.9.8` / build `2026.08.29.2`;
- artifact `3DPrintHub-CatalogCenter-v8.9.8`, ID `9713426658`;
- artifact digest `sha256:776eebb4daa1039119721697988508558991c6c4ccd6a2b1cca8b50b6f3b57a2`;
- EXE SHA256 `2be8be49e05575cb20ea12f061d006935df070ec9abb0f87e4f00e4151d5f02a`;
- rollback branch `backup/pre-phase49-3i40-commerce-readiness-20260829` → `b59c93cf37dcb66d3e97f61d2669df6e1d1644a4`;
- Production untouched; owner Local SQLite 0040 + 31–40 visual/functional QA is next.


## 2026-08-27 — Catalog Center 8.9.6 / Phase49.3I.38
- preserved the mature Browser/Crawl/Parser/image/file receive pipeline and extended only its identity/continuation boundaries;
- added permanent crawled/received Product ledger UI over the existing `discovered_urls` authority;
- added persisted `crawl_listing_state` continuation cursor so repeated Listing scans go deeper instead of repeatedly stopping at the first fixed discovery window;
- verified the 100+next-100 contract: 100 previously collected identities are skipped and Products 101–200 become the next 100 pending entries;
- added `رد دائمی + حذف فایل‌ها و عکس‌های محلی`: local Product acquisition files are purged while source URL/external ID remain as a `rejected` tombstone;
- physical deletion is restricted to the Product directory below Catalog `collected/`; out-of-bound paths fail closed;
- fixed `ERR-49-062`: Direct Link now checks terminal rejected/blocked identity before browser/HTTP/image/file acquisition;
- fixed `ERR-49-063`: category/site crawl now persists bounded deeper scroll progress while keeping the mature `discover_classic()` implementation;
- explicit restore is required before a rejected identity can be received again;
- kept one Product AI engine with Link / Saved-Crawled Data / Screenshot inputs and the same configured Provider/Model/retry/fallback authority;
- added optional Stage write scope to the same resilient orchestrator;
- Products bulk Content/SEO now uses that same engine with Stage 4 scope rather than a separate AI path;
- added single-stage cleanup/completion; out-of-scope and finalized stages remain immutable;
- image-only scoped AI makes no Provider request when image SEO is already complete;
- runtime `c904193a7f0af9aad80365834ec3f0b856e77dc9`;
- Phase49.3I.31–38 run `33077213590` PASS with 84 tests;
- Single Active AI run `33077239617` PASS;
- Windows Portable run `33077239660` PASS;
- Catalog Center `8.9.6` / build `2026.08.27.8`;
- artifact `3DPrintHub-CatalogCenter-v8.9.6`, ID `9648474905`;
- EXE SHA256 `6490e4815f1e6e0d75f09c112bb6990041578616f170954f62fae037b98bd507`;
- artifact ZIP digest `sha256:13ae8582be09b71f90e607c2230075d875b7445f8a46b6462a9241edf9d52563`;
- browser smoke, portable self-verify and source URL preservation gate PASS;
- rollback branch `backup/pre-phase49-3i38-crawl-ledger-stage-ai-20260827` → `d1ed566a82d3818aa45a5c720df3e7efcb0044f3`;
- Production untouched; owner Local visual/functional 3I.38 QA remains the next gate.

## 2026-08-27 — Catalog Center 8.9.5 / Phase49.3I.37
- added one persisted Product AI source mode: Link / Saved Data / Screenshot;
- replaced visible per-run Product AI modes with one missing-only seven-stage orchestrator shared by single and selected-Product bulk runs;
- separated stage data completion (`✅`) from operator finalization (`🔒`) and persisted finalization locks in Catalog SQLite;
- AI now skips finalized stages and never owns Profile/price/material/color/brand/stock/publication fields;
- fixed `ERR-49-061`: both `sales_profile_ledger_json` and legacy `sales_profiles_json` are protected by the Commerce lock;
- unified Persian identity/SEO validation; `Twistmas Tree` is normalized to `درخت کریسمس اسپیرال`, with mixed Cyrillic/unrelated Latin SEO contamination rejected;
- kept image rename/WebP generation deterministic and separate from AI; AI image ownership is SEO metadata only when missing;
- upgraded Product-page Screenshot to a selected site image with SEO/metadata and preserved `source_page_url`;
- runtime `8d5e58a839c89eedbe258d9236889834fc02d9a9`; targeted run `33074245603` PASS (77 tests); Single Active AI `33074245489` PASS; Windows run `33074245604` PASS;
- artifact ID `9647216177`; EXE SHA256 `4a3e15a3c475460c2dac035cedcd8ccebb40107fec6360b7be6a313f69186079`;
- Production untouched; owner Local visual 3I.37 acceptance remains the next gate.


## 2026-08-27 — Catalog Center 8.9.3 Profile Workspace Binding Hotfix
- owner 8.9.2 diagnostic confirmed startup success, then Product 305/303 open callbacks failed with `AttributeError: ProductWorkspace has no attribute _profile_by_key`,
- recorded as `ERR-49-060`,
- fixed 3I.34 selected Profile loader to call installed namespaced `_phase49_3i34_profile_by_key`,
- added executable non-Tk wrapper-binding regression,
- backup anchor `backup/pre-err49-060-profile-matrix-bind-fix-20260827` → `6f9334705c74a65d47473580944d79d61d501293`,
- bumped release atomically to Catalog Center `8.9.3` / build `2026.08.27.5`,
- targeted run `33067612565` PASS,
- Single Active AI run `33067618639` PASS,
- Windows portable run `33067618679` PASS on `9637829a255a1d09800bc062c2f049cf5d92b585`,
- artifact `3DPrintHub-CatalogCenter-v8.9.3`, ID `9644438652`,
- EXE SHA256 `fd525fad977f592dc62e68fc3a4310bba98c7ed9689c5101cbdc35589fef7bed`,
- artifact ZIP digest `sha256:216b62072fd95a0a4d292b28ce99605fd60f3e4d9622d06987d6fe5b434e6141`,
- Production untouched; owner foreground Product Workspace QA remains required.


## 2026-08-27 — Catalog Center 8.9.2 Visible Startup Hotfix
- owner foreground 8.9.1 launch exposed a real Tk startup failure: 3I.35 AI-resilience settings used `grid` directly inside UX87 `settings_tab`, whose existing children use `pack`,
- root cause matches permanent `ERR-49-001`; incident recorded as `ERR-49-059`,
- fixed only the outer AI-resilience panel to `pack(fill="x", padx=8, pady=8)`; internal panel controls remain grid-managed safely,
- added regression `test_ai_resilience_settings_respects_pack_managed_settings_tab`,
- bumped release atomically to Catalog Center `8.9.2` / build `2026.08.27.4`,
- targeted 31–35 run `33066472847` PASS,
- Windows portable run `33066468014` PASS on `9bd9d0b4cd070a35c82c6ecefd6f6b3027b20284`,
- artifact `3DPrintHub-CatalogCenter-v8.9.2`, ID `9643957471`,
- EXE SHA256 `fac29fc610215cfc4115fcdb4c005fc69f99c3e6569b44c501d63ec82d6ba257`,
- artifact ZIP digest `sha256:78a371693563b3293d7b49e39e5acd8dbf3032be9f6fee1b5252fffc5a29d0fb`,
- Production untouched; owner foreground visual QA remains required.


## 2026-08-27 — Owner Local 3I.35 / 50.A.2E Automated Gate PASS
- owner Local root `D:\\projects\\3DPrintHub` verified exact repository/branch and clean worktree,
- Local fast-forwarded to `2cdb356fca6d6c4c4bcd0edf203acf8e24bab2b9`,
- effective Local Django DB verified as SQLite `D:\\projects\\3DPrintHub\\db.sqlite3`,
- fresh pre-0039 DB backup `D:\\projects\\3dprinthub-backups\\phase49-3i35-resume-20260827-142404\\django-local-before-0039.sqlite3` with matching SHA256,
- `store.0038` verified applied and `store.0039` verified pending before write,
- exact `0039_phase50_filament_offer_pricing` plan inspected, then `0039` applied successfully,
- 16 Store/Profile/Checkout regressions PASS,
- post-migration `makemigrations --check --dry-run` = no changes detected,
- Catalog Center 31–35 Local gate PASS with 107 tests, source URL invariant PASS, launcher verify PASS,
- Catalog Center `8.9.1` / build `2026.08.27.3` launched successfully,
- Production touched = NO.
- next gate is manual owner visual/functional QA; no Host/Production operation performed.


## 2026-08-27 — Local Owner Gate PowerShell DB Probe Runbook Fix
- owner Local checkout fast-forwarded cleanly to `35ab63105f30fdca42518d5273a424a3200977e3`,
- packaged-runtime/tooling ancestry and Catalog SQLite backup passed,
- the wrapper stopped before any new migration because multiline PowerShell `python -c` quoting corrupted the embedded Python DB detector,
- recorded as `ERR-49-057`; this is a command-transport defect, not a Django/schema failure,
- resume procedure now uses a single-quoted PowerShell here-string piped to Python stdin, then backs up the effective Local Django SQLite DB before migration,
- Production remains untouched.


## 2026-08-27 — Phase49.3I.35 / Phase50.A.2E — Operator Ledger, Resilient AI and Brand-aware Filament
- Catalog Center bumped to `8.9.1`, build `2026.08.27.3`,
- replaced duplicate Profile editing surface with accounting-style registered Profile ledger while preserving the mature 3I.34 transport,
- working form now registers independent Profile snapshots; new Profile can load the latest snapshot safely,
- production rows now model Product weight, print time and support weight,
- quick/basic Product page no longer owns fixed-price/weight/Profile authority,
- material/color UI adds select-all and local-register without full Products refresh,
- added material + brand + manufacturer + color + roll stock/purchase/sale/USD/explicit FX offer facts,
- dynamic formula pricing consumes effective brand/color sale rate; FX is never guessed,
- added observable AI preflight/progress/retry/failover and per-Product bulk isolation,
- added manual SEO readiness and source-review controls without commercial-license bypass,
- migration `0039_phase50_filament_offer_pricing` adds brand-aware offer fields, Variant support weight and immutable order support/brand/manufacturer snapshots,
- Storefront distinguishes same material/color across brands and exposes brand/manufacturer/support in selected Profile/API,
- fixed migration metadata drift `ERR-50-016` without creating a fake 0040,
- fixed stale 8.9.0 config + retired quick-price test contract `ERR-49-056`,
- Phase50 run `33059883188` PASS: no migration drift, clean CI migration through `0039`, 16 regressions PASS,
- Smart/Profile 31–35 run `33060613937` PASS,
- Single-AI run `33060613914` PASS,
- Windows portable run `33060047878` PASS on runtime `2622818d898e19b745c61ff653b80c03d22288f1`,
- artifact `3DPrintHub-CatalogCenter-v8.9.1`, ID `9641338334`,
- EXE SHA256 `3099b26713a460fbd55c1204ef750b37dbef542269b5520fd393526cd8c9476c`,
- Production remains unchanged at `c283864290f9c989a9fcdf24ee8eef519560e917`; last verified DB has `0034/0035` only and owner Local QA is required before any `0036 → 0037 → 0038 → 0039` Production work.


## 2026-08-27 — Product Profile Matrix 49.3I.34 / 50.A.2D — GitHub CI Tested
- Catalog Center 8.9.0 build 2026.08.27.2 now has a Step-2 Product Profile Matrix with add/clone/delete/edit profile workflow,
- every profile can independently own size, final/material weight, fixed price, print time, part dimensions, build, material, color, quality, package facts, stock/default/sort state,
- Desktop profile JSON travels through the mature batch/import boundary and idempotently becomes canonical Django ProductVariant rows; unrelated manual Variants are preserved,
- added compound customer modes including size→weight and 3-level size/weight/build flows,
- migration `0037` adds professional pricing/shipping/payment policy; migration `0038` adds profile descriptions, size↔weight modes and actual part dimensions with immutable order-item snapshot dimensions,
- Storefront selected Profile is the single product price/facts authority; navy/gold presentation aligns with the Catalog Center visual language,
- fixed Variant API callable price-contract bug (ERR-50-012),
- fixed saved-address checkout rejection in the shipping policy wrapper (ERR-50-013),
- fixed dependent selector hierarchy so downstream state cannot hide upstream choices and weight/profile prices are scoped to the selected size (ERR-50-014),
- added dedicated Node behavior gate `PHASE50_PROFILE_SELECTOR_HIERARCHY=PASS`,
- Web CI `33051311828` PASS on runtime snapshot `7d0a2a1125e8f38771ba325427d1efa8b8d07da6`; migrations through `0038` and 15 Store/Profile/Checkout tests PASS,
- Windows release trigger now watches mature Product studio files (ERR-50-015),
- Windows portable run `33051114515` PASS on `b3280dd67cd7772f337f6792036ea92d3f252747`; artifact ID `9637671099`; EXE SHA256 `32aed719e6d374447fc4b05f09a30fe12f0ce4dc05e570382f2e74036044900c`,
- Production remains unchanged at `c283864290f9c989a9fcdf24ee8eef519560e917`; Local owner QA + fresh Host/MySQL audit/backup are required before the pending `0036 → 0037 → 0038` chain.


## 2026-08-27 — Catalog Center Local Gate Self-Dirty Hotfix
- root cause of the reported “does not come up” log was not a startup exception: the gate stopped before `-LaunchApp` because a prior portable build left untracked `catalog_center/release/` output,
- added `/catalog_center/release/` to `.gitignore` without deleting existing local EXEs/manifests,
- added regression coverage so generated portable output stays outside Git status,
- Windows portable CI run `33042158052` PASS on `1a490fecb5a22b855c4f10a12bb74f04a28c57b9`; one-file build/self-verify and artifact upload PASS; release publication remains manual pending owner QA.

Record meaningful changes only. Older detailed entries remain available in Git history.

## 2026-08-26 — Phase49.3I.32 Canonical Product Source URL Guard — Packaged Windows CI PASS
- root cause confirmed in mature `ProductStudio.save()`: both mirrored URL controls could be temporarily blank and generic/silent Save would overwrite `source_url`, `normalized_url` and fingerprint with empty identity,
- silent Save is reused by close/refetch/AI/publish/layered Workspace actions, explaining why an unrelated button could appear to delete the Product link,
- added final additive `phase49_3i32_source_url_guard.py` after 49.3I.31; existing canonical URL is fed into both URL controls before the mature Save chain when both are blank,
- explicit non-empty main/spec URL edits remain supported,
- defensive post-save invariant restores canonical URL/normalized URL/fingerprint if a legacy layer still erases it,
- already damaged Products can recover the exact prior HTTP/HTTPS source URL locally from Product history, with matching `discovered_urls(source_code, external_id)` as fallback; no network or guessed/reconstructed URL,
- recovery is recorded in Product history/diagnostics,
- Catalog Center candidate remains `8.8.2`, build `2026.08.26.2`,
- targeted Phase49.3I.31-32 CI run `32996526852` PASS on `2ca69c4928333fc15247b99014a8fe77d781b50b`,
- first Windows packaged run `32996526842` failed only on one stale legacy test literal expecting 8.8.1; new source-link tests were already PASS,
- replaced stale release literal with runtime-version == package-manifest-version contract,
- Windows packaged rerun `32997106056` PASS on `5208aa4dd3b070e9a7c7c6d6dde9b60569879631`: full regression, launcher composition, source URL invariant, one-file EXE build/self-verify, release-manifest/SHA256 verification and immutable artifact upload PASS,
- Actions artifact `3DPrintHub-CatalogCenter-v8.8.2` created as artifact ID `9617048629`,
- automatic public release publication disabled; release is explicit/manual only after owner Local QA.

## 2026-08-26 — Catalog Center 8.8.2 Smart Link + Batch AI — GitHub Candidate
- Phase49.3I.29 Windows performance base: 48-card Product presentation paging, full SQLite result preservation, deferred global Product refresh and exact saved mother Provider/Model execution without hidden Product model scans,
- Phase49.3I.31 unified Product AI: exact Product URL validation/fetch, canonical source identity, safe source facts flattened into one heading-structured text body, Persian content/SEO and selected-image metadata/finalization,
- normal Product AI transmits only `source_title` + one `source_description` text field; raw HTML, auth/cookies/secrets and unrelated pricing/stock/workflow state stay local,
- main Product AI/link actions converge on the same grounded runtime boundary,
- Products Explorer supports selected-product batch AI using each Product's own exact source URL, isolated per-item errors/cancel and one global Products refresh at batch end,
- mother AI settings remain authoritative for AvalAI/OpenRouter/Google/OpenAI; no cross-provider fallback.

## 2026-08-26 — Phase50.A.2B Immutable Checkout/Profile/Shipping Snapshot — GitHub CI Tested
- added migration `store.0036_phase50_checkout_snapshot`,
- StoreOrderItem immutable profile/selection/final-weight/shipping-weight/print-time snapshots,
- existing `0034` size/build/packaging-weight/package-dimension snapshots populated during successful checkout,
- StoreOrder `insured_value` + normalized `shipping_quote_snapshot`,
- mature Phase6 validation/coupon/inventory/address/notifications/payment remains authoritative,
- checkout finalization uses outer atomic boundary, effective shipping weight and ShippingMethod fallback without inventing external carrier contracts,
- integration regressions prove snapshot immutability and payment/shipping synchronization,
- `Phase50 Variant2 Gallery CI` run `32966720475` PASS on `fba0631e60bce1f6e3f622317b70c2f7f35d978f`,
- Production remains at `c283864290f9c989a9fcdf24ee8eef519560e917`; `0036` not yet applied.

## 2026-08-26 — Phase50.A.1H + Phase50.A.2A Production Verified
- Production fast-forwarded to `c283864290f9c989a9fcdf24ee8eef519560e917`,
- rollback backup `/home/sfkilvrs/3dprinthub-deploy-backups/20260826-143650`,
- MySQL `store.0034` + `0035` applied; no new migration executed,
- Admin shell stability and Storefront sales-profile selector deployed and verified,
- Home/Store/Admin/Product/static/Variant API healthy; public Home private imported-media refs = 0.

### Deployment-verifier incidents
- cPanel `/dev/fd` process-substitution failure corrected with Python enumeration (`ERR-50-010`),
- JSON verifier execution mistake corrected with `python - <json-path> ...` + `json.load` (`ERR-50-011`).

## 2026-08-26 — Phase50.A.1H Admin Shell Stability + Phase50.A.2A Storefront Profile Selector
- Admin CI `32958276378` PASS on `27335832e90c35dd95bb8a686dd89d1efd46dc8f`,
- Storefront CI `32958296546` PASS on `e3c57311c0c3980befeaf6012f3bb8fc502333bc`.

## 2026-08-26 — Phase50.A.1G Velzon Operator Surface V2
- on-demand filter drawer/full-width lists,
- CI `32955310832` PASS on `3687d0922959fca53f2118be6dacd32639159346`.

## 2026-08-26 — Phase50.A.1F Business Admin Navigation / Product Admin 500 Fix — Production Verified
- fixed Product changelist SafeString numeric-formatting 500,
- deployed/verified at `bc7b97f9c63432b8105f52f61cf5cdae1369689b`.

## 2026-08-26 — Phase50.A.1E Production Deployment Verified
- deployed `9cfbc54ed4196144864b5f4201976d8466a88134`,
- backup `/home/sfkilvrs/3dprinthub-deploy-backups/20260826-114327`,
- `0034`/`0035` applied; HTTP/private-media gates PASS.

## 2026-08-26 — Phase50.A.1E Unified Product Admin Workspace
- business-ordered Product workspace preserving mature Product/Profile/Variant/SEO contracts,
- CI `32941662288` PASS on `f34eaa3bbad965b2092279291ff8adf93f3d908e`.

## 2026-08-25 — Phase50.A.1C Admin Media / Mobile / SEO / Windows Dimensions
- safe ImportedPrintAsset Admin public-media resolver, compact mobile Hero, homepage SEO audit and Windows image dimensions; CI PASS.

## 2026-08-25 — Phase50.A.1B Product Gallery + Variant 2.0 Foundation
- Product gallery/lightbox, Variant2 size/build/package fields, StoreOrderItem snapshots, `store.0034`; CI PASS.

## 2026-08-25 — Catalog Center Windows v8.8.1 Final Portable Release
- released `3DPrintHub-CatalogCenter-v8.8.1.exe`, build `2026.08.25.2`, SHA256 `c32f37affcbd2c6ffacb803247daf804a490fecd7c8162bc37c2729a2197e990`.

## 2026-08-25 — Phase50.A.1 Admin Storefront / Hero Parity
- Product/imported-asset Hero controls and Storefront/Coupon/Shipping/Pricing/address Admin surfaces.

## 2026-08-25 — Phase50.A Admin Command Center
- authenticated `/admin/command-center/` organized around Sales, Treasury, Accounting/Ledgers, Purchasing and Inventory/Production.

## 2026-08-25 — Phase49.3I Production closeout
- Product-owned public Hero media, structured web Product presentation and verified Production deploy; imported Catalog working-media remained private.

## 2026-09-14 - Phase50.A.2I Slicebox-inspired Hero
- Added dependency-free seven-slice CSS/JS 3D transition over the existing managed Hero.
- Preserved server-rendered Hero SEO/content/Product links and mature controls/rotation.
- Added mobile, reduced-motion and unsupported-3D fallback to the mature transition.
- Aligned the stale Hero media regression with ERR-49-125 Product-owned public-media policy.
- Local Hero/Public-Media suite 30/30 PASS; real Playwright desktop/mobile QA PASS; no migration/dependency/DB write.

## 2026-09-14 - Local Filament defaults + all-Product Profile preselection
- Backed up canonical Catalog SQLite before mutation.
- Set all 66 active Filament rows to one 1000 g roll and nonzero purchase/sale/print/supervision pricing.
- Applied owner pricing overrides for PLA, PETG, HT-PLA-GF and PLA-CF; specialist Material prices came from existing project Material reference data.
- Backfilled canonical Sales Profiles for all 635 Products and selected all 64 unique active Filament identities in every Profile.
- Opened 12 Commerce locks through StageCore so dimensions can be edited; 19 prior uploads now carry `needs_update=1` for republish/update.
- Focused Filament/Profile tests 34/34 PASS, Qt verify-only PASS, Catalog integrity `ok`.
- Relaunched Windows Catalog Center v8.9.10. No Production publish/deploy was performed.

## 2026-09-23 — A2R Product motion media selective Server release
- Based a new release candidate on exact clean Production `e03bdd2b...`, not the stale remote A2J branch head.
- Selectively ported only the Server receiver video persistence, Product Detail motion-media rendering and dedicated regression from Windows A2R commit `03808add...`.
- Release Local gate: 12/12 tests PASS, Django check PASS with known warnings, no migration drift, compile/diff-check PASS.
- Added `phase50_a2r_video_media_deploy.sh` with exact baseline/target/allowlist/readiness guards and quota-aware scoped source/env + full MySQL rollback verification.
- Production remains unchanged until release candidate is committed/pushed and the guarded runner passes through the dedicated project router.

## 2026-10-08 — Google Search publication and indexability release

- Added Production-safe Google crawl controls: current robots rules, Home-inclusive sitemap and Product image sitemap.
- Store faceted query URLs now use `noindex,follow` with clean canonical URLs once public indexing is enabled.
- Product variant structured data now uses real directly loadable `?variant=<code>` URLs and server-side Variant preselection.
- Product schema no longer emits zero-price variant Offers, unknown shipping as free, a default/unverified merchant return policy, or obsolete SearchAction markup.
- Shared Home Organization/WebSite schema now follows configured site identity.
- Release `2b85a9c0d5d4a79219182bc9b986a5a81e70ed50` deployed ff-only from GitHub after verified source/environment/MySQL rollback.
- A second verified rollback was taken immediately before the Production indexing switch. `allow_search_indexing` was then changed from false to true.
- Production verification: robots 200 and open, root sitemap 89 URLs with no private leak, image sitemap 47 Product URLs/96 images, Home/Store/Product indexable, filters noindex+canonical, sample Product/variant structured-data checks PASS.
- Search Console ownership/submission remains external and unverified; no indexing guarantee is claimed.


## 2026-10-08 — Search Console ownership preflight
- Reverified A2T release/GitHub/Host state without changing Production.
- Confirmed no public HTML meta ownership token, no apex `google-site-verification` TXT record on either authoritative DNS server, and no root Google ownership HTML file.
- Search Console submission remains blocked only on authenticated property access/ownership; no Google-side submission or inspection is claimed.


## 2026-10-08 — A2T Search Console auth boundary clarified
- Verified that Production Google OAuth credentials are limited to the existing Django-allauth `profile`/`email` login flow and do not establish Search Console authorization.
- No Search Console-specific credential/session was found; the external ownership/access gate remains the exact blocker with no Production mutation.

## 2026-10-08 — Product snippets Google compliance follow-up (local)
- Corrected Store ProductGroup JSON-LD: variant-family Offers remain on each real Product variant, while misleading AggregateOffer derived from profile-price ranges is removed.
- Standalone fixed-price Product emits a direct Offer in IRR only if the actual fixed selling price is positive; unknown-price items never emit fabricated offers or fake reviews.
- Added exact regression coverage for variant/fixed/unknown-price/approved-review contracts (41 selected tests PASS).
- No pricing, product records, SQL migration, image pipeline or checkout behavior changed. GitHub/Production promotion pending.

## 2026-10-08 — Google Product snippets released and Production verified
- Published exact SHA `8e9f395b93f6a31802b951a71fcabbc8171985af` via GitHub-first, dedicated Host reverse tunnel, verified pre-deploy source+MySQL rollback and Passenger restart.
- 41/41 selected Local tests PASS; 6/6 reported Product URLs externally HTTP 200 with valid individual Variant IRR Offers and no redundant ProductGroup AggregateOffer. Exact Production Git SHA clean.
- Resolved cPanel account quota-blocked Git fetch safely by purging 82.2MB disposable pip cache only; preserved backups, media, DB and other user data.
- Addressed initial deployment-script allowlist gate by auditing 42 added lines across 3 historical documentation-only files and committing minimal allowlist amendment. No DB migration or Product record modification.
- Search Console Google-side `Validate Fix` and eventual recrawl are still external and not yet attested.


## 2026-10-09 — Product default-price and Google Offer parity
- Isolated local Product-snippet release worktree: select the first orderable and positively priced material -> sales/print profile -> real color, with deterministic tie-breaks, preserving ?variant preselection.
- Render a server-side base price with exact material/profile/color identity on Product Detail; leave configurable Variant selection and cart pricing intact.
- Reuse one live Variant price calculation for HTML selector and Google ProductGroup Product/Offer JSON-LD; ignore stale cached price when quoting public pricing. Prices in JSON-LD are actual Toman x10 in IRR.
- Preserve fixed-price products, unknown-price/no-review markup and genuine customer reviews; no new migrations.
- Deployment is gated on test results, GitHub exact SHA, verified Host current state and cPanel quota/backup safety.

REQ-50-040 RELEASED 2026-10-09: GitHub-first guarded rollout to verified Production SHA 2b567c9485ec5b2950d2c2644eb8d19ab425fdea. Exact source/DB rollback checksums PASS, MySQL gzip PASS, Passenger restart, public Google Default Offer parity 6/6 PASS, Host clean. ERR-50-046 quota-parser failed closed on first bootstrap; corrected with offline regression before released SHA. cPanel quota 99%; no cleanup of retained data.

## 2026-10-09 — REQ-50-041 homepage Hero Product structured-data correction
- Remove invalid Product microdata scope/properties solely from Homepage Slicebox marketing slides. Keep images, titles, descriptions, SEO text, links, controls, 3D vendor assets and canonical URLs unchanged.
- Existing Store Product/Variant JSON-LD with verified IRR Offers from REQ-50-040 remains the Google pricing authority; do not place cloned Offer/Rating data in homepage snippets.
- Update existing Slicebox SEO contract and add rendered six-slide regression for complete SSR links and zero Product microdata.
- Add strict exact-SHA GitHub-to-Host guarded rollout with quota preflight, scoped source + protected env + fresh full MySQL gzip rollback and six-URL public verification, per ERR-49-213.

REQ-50-041 PRODUCTION_RELEASED (2026-10-09) at exact c4cf19504081b8ccc9ed9cbeed392d44745a24ba. Removed six invalid Product microdata scopes from Home Hero with no visual/SEO text/media/link/Variant/price changes. 53/53 Local regression PASS. Full fresh MySQL gzip + prior Hero HTML + protected env rollback checksum PASS. Initial post-restart smoke observed stale HTML (ERR-50-048); independent public retry after workers stabilized: zero Product scopes on homepage, all six Hero links and Store ProductGroups PASS. No second deploy/DB/source rewrite. Host cPanel quota still ~100%; Google Search Console external revalidation pending.

## 2026-10-09 — Phase50.A2U SEO audit / category indexability (LOCAL_TESTED)
Public read-only sitemap crawler added (3 simultaneous GET max) and run on all 89 live URLs. Existing technical SEO passed crawl access and Product Offer checks; discovered 25 missing category snippets, one eight-category duplicate-description cluster, 26 empty but sitemap-indexed categories, 42 missing og:image and one absent Twitter card. Added category name-grounded, bounded meta+OpenGraph description fallbacks that preserve explicit editorial metadata; added SEO noindex/sitemap exclusion for empty categories with automatic restoration when an indexable Product appears. No content/price/DB/migration/Windows Catalog/Production modification. Focused 29/29 and broad 62/62 regression, syntax/check/no-migration PASS. Host cPanel ~1996/2000MB, guarded Production release pending verified backup headroom.

A2U GITHUB CHECKPOINT `6751ab85350683e080bfd54b19cb7d4224d72d55` (2026-10-09): 62/62 final Django regressions PASS; compile/check/no-migration/diff PASS. Local and GitHub code match; Host stays at `c4cf1950` due 1996/2000 MB account quota, intentionally not deployed. This is not a Production SEO improvement claim.

Phase50.A2U owner-authorized safe Host quota recovery 2026-10-09: four 46,832,890-byte duplicate old media backup archive copies deduplicated as hardlinks (preserve all archive paths and checksums, unique MySQL DB dumps), physical backup root 501,992→319,036 KiB. Removed only two >30-day-old backups already in cPanel Trash; Trash 107,532→74,108 KiB; preserved active Media, DB, latest verified backup and older historical recovery copy. Official StatsBar cached 1996/2000 but fsynced 24MiB real quota probe PASS, temp removed. Created guarded exact GitHub SHA A2U deployment runner and offline self-test. No Production Source updated by cleanup.
## 2026-10-10 — Phase50.A2V (release candidate)
- Add Persian Isfahan 3D-printing service landing with factual City/Service structured data and sitemap/Home discovery links.
- Improve page-specific Persian SEO fallbacks and Open Graph/Twitter metadata; no Product or pricing data is invented.
- Add exact-baseline guarded Host deployment and public sitemap SEO smoke tooling.
- Local verification: 39 related tests + 4 deploy-runner contract tests pass; no DB migrations. Host rollout pending.
## 2026-10-10 — A2V Production verification
- Runtime SHA `dc229de53db652ffe76464431c7271e5fbc25fae` deployed via the project reverse tunnel after fresh verified rollback and no-migration gates.
- Public endpoints passed; independent crawl checked 64/64 sitemap URLs and Isfahan structured data. Google index inclusion and Iran Post API remain pending.

## 2026-10-10 — Phase50.A2W Service SEO (Local tested)
- Added two crawlable Persian service pages: design/CAD from an idea or drawing, and jig/fixture/mold-prototype feasibility.
- Reworked seven existing service pages with unique practical requirements, workflow and limitations; preserved custom operator metadata.
- Added crawlable internal links, request-form prefill and factual Service structured data; Instagram `sameAs` reflects the owner-provided profile.
- Local: 22 focused tests pass, no migration, Django check/compile/diff hygiene pass. GitHub/Production pending.

## 2026-10-10 — A2W Production verification
- Deployed exact SHA `5a1a6ea08abf6400661fbeb80dec03446500e158` from GitHub through the dedicated project tunnel with verified rollback and no migration.
- New service pages and sitemap/robots passed HTTP 200; full sitemap crawl 66/66 passed unique metadata/canonical/indexability checks.
- Rollback: `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-120836-phase50-a2w-service-seo`. Google URL inspection for new pages remains owner-side.

## 2026-10-10 — Home Hero leaked developer note (PRODUCTION_VERIFIED)
- Removed the developer-only note that appeared six times, one per slide. No Hero image or destination changed.
- Regression: six slides retain six image links and raw note/template markers occur zero times. Hero test 8/8; deploy-runner contract 4/4.
- Exact runtime SHA `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8` deployed from GitHub. Live Home HTTP 200, zero note occurrences, six slides/six images; Host clean.
- Fresh backup `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-130050-phase50-a2w-home-hero-comment`; source, protected environment, full MySQL gzip and rollback checksums PASS. No migration/DB write; product gallery and screenshot capture untouched.

## 2026-10-10 — Phase50.A2X Studio discovery (LOCAL_TESTED)
- Added a Persian landing for custom photography-studio props/decor, linked from Home, Isfahan services and sitemap, with request prefill and factual printability/safety limits.
- Store search now matches Product hashtags/technical notes and maps studio/photography intent to existing decor/prop products. No catalog records or DB schema changed.
- Live read-only review found `?q=آتلیه` returned zero cards before this change while decor search showed existing products. Public `@3dprinthub_ir` profile is reachable and describes custom 3D printing/decor; no authenticated Instagram-management connector was available and no account/post mutation occurred.
- Related A2W/A2V/A2U/Hero regressions 31/31 PASS; Django check, no-migration, touched Python compile and diff hygiene PASS. GitHub/Host release and Search Console URL inspection remain pending.
## 2026-10-10 — Phase50.A2Y Persian service pages (Local candidate)
- Added distinct landing pages for custom figures, rare car/motorcycle/appliance components and architectural maquettes, alongside the studio-props page.
- Added page-specific Persian SEO titles/descriptions, editorial H2 sections, request-prefilled CTAs, sitemap and Home/Isfahan navigation.
- Pages display up to six matching real public catalog products; inactive or unrelated items are not substituted and no catalog rows/tags are changed.
- Removed public equipment/model specifications from service pages per owner confidentiality instruction; technical feasibility remains subject to private case-by-case review.
- Confirmed project Instagram architecture: Buffer default Feed/Story, Direct Meta Graph Feed/Carousel, secure credential store; no account mutation or post was made.
- Focused Store/SEO/Hero regression 33/33 PASS. Not committed/pushed/deployed.
## 2026-10-10 — A2X/A2Y Persian service discovery published
- Added six Persian service landing pages for studio props, custom figures, rare vehicle/appliance parts and architectural maquettes; linked from Home/Isfahan and sitemap with safe request prefill and catalog matching that only surfaces relevant public products.
- Follow-up GitHub/Production runtime SHA `f9d7968d0e157326bff3c060cfa67230432b91ac` includes genuine general-section figure matches and removes public equipment/model disclosures; clean Host, MySQL identity/no migrations and all-eight-page positive/negative public smoke PASS.
- Search Console indexing review remains owner-side; no ranking promise.
## 2026-10-13 — Existing footer and feedback visibility (LOCAL_TESTED)
- Corrected the existing single shared footer's contrast under global light-theme overrides; no second footer added.
- Empty customer feedback sections are hidden; real reviews remain above the footer.
- Added tests and live-smoke assertions; published at runtime SHA `dd1d679a9033146849283a7851dceaa6396fa695`; public smoke passed.
## 2026-10-13 — Social links placement (PRODUCTION_VERIFIED)
- Removed duplicate Instagram/WhatsApp links from desktop and mobile headers. Existing shared footer links and Home contact cards remain. Runtime SHA `90011a529c74875faeebdefd583781645939cddb`; live smoke passed.
## 2026-10-13 — Original footer A / PRODUCTION_VERIFIED
Owner-designated contact/map A is the shared footer; dark B removed. Map at top, address and branded WhatsApp/Instagram icons beneath it. Home, Store and customer page shells share it once; header social links absent; empty reviews hidden. Runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50; release/phase50-a2w-service-seo-20261010. Local and live/browser verification passed; versioned CSS resolves cache. Rollback /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo.
## 2026-11-07 — Fix service order admin attachment rendering
- Import `pathlib.Path` required by `OrderAttachment.extension`; this removes the reproducible NameError behind order #1's admin detail 500.
- Add regressions for image, PDF, unknown extension, and stored-name fallback. No schema or data change. Local tests pass 2/2; Production deployment is pending.

## 2026-11-09 — Service order finance workflow and agreed price snapshots (LOCAL_TESTED)
- Added admin order summary including quote total, discount, receipts, pending amounts, remaining debt and a protected manual receipt form with reviewer-annotated ledger entries.
- Prevented duplicate manual bank references across orders, false paid order status, overpayment, and editing paid receipt/settled quote amounts.
- Added Website migration 0025 with nullable immutable pricing snapshot columns (no historical data backfill). Finalizing a new Quote freezes material unit rate, quantity, costs, discount, total and timestamp; draft quotes remain live-priced.
- Passed 65/65 local tests across quote pricing, manual/gateway payments and website regressions. Production remains unchanged; release pending verified full MySQL backup, migration preflight and exact Host HEAD integration.

## 2026-11-07 — Protected previews for service-order uploads
- Order images and reference photos now use an authenticated owner/staff preview endpoint; Admin gallery, order-image inline, and reference-photo thumbnail use that route instead of inaccessible public media URLs.
- Browser verification found remaining legacy links in the reference-photo inline preview and the Django clearable-image widget. Both now use the protected route; local regression suite 6/6 PASS.
- Production runtime `a8796c465e8139ee89e0f109350211e70bab1611` is verified; four photos load in the authenticated admin page and no `/media/orders/` references remain. No uploaded file or order data changed.

2026-11-09 addendum: Integrated current live SHA `29495708` into finance release branch with a preserving merge `b60203b0`; 69/69 post-merge regressions PASS, including secure attachment previews. Added a single-use fail-closed, migration-aware Host release runner requiring full checked source/env/database backups. Not yet deployed.

## 2026-11-09 — Explicit per-piece vs batch print-time quote pricing (LOCAL_TESTED)
- Added `Quote.print_time_scope` with `per_piece` historical default, `batch` optional for one complete print job; machine time is rounded once per entered time, multiplied by order quantity only in per-piece mode.
- Admin and customer quote display now label the time's meaning and the total machine minutes; preliminary draft prices are not displayed to customers as accepted prices.
- Sent/accepted quotes lock the mode and snapshotted money figures. Additive `website.0026_quote_print_time_scope` keeps existing data in per-piece mode without repricing.
- Example quantity 4/200 minutes: existing total 805000 Toman, optional batch total 325000 Toman (what-if only). No writes to the real order.
- Focused+website tests 80/80 PASS; production release gated by the exact 3b6a74a7 Host baseline and a new verified full backup.

## 2026-11-09 — Quote time basis PRODUCTION_VERIFIED
- Runtime SHA `df1be38355da6f3fa16ce5f480e5da81b5ae239a` deployed from GitHub with exact sha/allowlist; one additive Website migration 0026 applied without historical repricing.
- Source/env/full MySQL backup checksums/gzip verified at `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-184700-quote-time-basis`.
- Order #1 Admin GET 200 and private Quote GET 200 via read-only Host Django execution; customer draft does not expose unconfirmed price, no new payments or ledger entries.
- Order #1 remains `per_piece` / 805000 Toman. Batch what-if=325000 Toman without save. Home/Store HTTP 200; 80/80 local regression tests PASS.

## 2026-11-10 — Service Order unified pricing, collections and delivery (LOCAL_TESTED)
- Added Quote link to active Store filament Offer/material/brand/color with optional PrintQuality, support grams/multiplier, per-piece assembly, exact Desktop rounded total and immutable component snapshots. Legacy quotes untouched.
- Added staff manual cash and office POS receipts, idempotent cash submissions, card-transfer partial customer receipts with finance confirmation and row locks; online gateway still independently server Verified.
- Added service delivery event based on existing Store ShippingMethod (post/courier/pickup) with delivery guard requiring full settled accepted Quote, tracking code/recipient and operator audit.
- Added Website 0027 additive migration; 22/22 latest focused tests PASS, broad suite pending final rounding patch. Production source and financial data unchanged pending guarded publish.

2026-11-10 LOCAL_TESTED addendum: Final 97/97 broad regression PASS, including fractional Desktop HALF_UP total parity and durable signed rounding adjustment snapshot, 112 active/stocked live Offers, and post/courier/pickup delivery restrictions. One additive Website 0027 only; no production financial data changed. SHA-pinned backup-aware Host deployment runner authored and syntax-checked; rollout pending.

## 2026-11-10 — Service credit note/refund follow-up (UNRELEASED)
- Added immutable `ServiceCreditNote`, proposed/completed/cancelled `ServiceRefund`, admin credit/refund forms, quote effective total, credit/refund disclosure and debit-ledger preservation; additive website 0028.
- Corrected financial approval locking and back-office approval queryset change-during-iteration issue; shipping settles adjusted due, not original when a valid credit note exists.
- Finance reconciliation checks refund debit/receipt linkage, overcredit and overrefund, operator verified bank evidence. **No automatic external refund is performed.**
- Final local **129/129 broad regression** PASS (including Store reconciliation), static, schema drift and Bash syntax checks PASS. Production unchanged at `b5687b81` until verified deployment.

## 2026-11-10 — Store Item / ProductVariant returns (LOCAL)
- New Store.0043 adds ReturnRequest quantity and three RMA models for actual item inspection, verified external Store refund requests and immutable debit ledger. Existing checkout price and sale history remain original source of truth.
- Return stock only after physical inspection of a real sold original ProductVariant, once per RMA; quality rejects do not increase inventory, and no return can exceed purchased quantity/sale inventory movements.
- Staff-admin controlled status forms replace direct editable refunded flag; Store payment admin forbids manually confirming gateway attempts, shipping of unpaid orders and rewriting paid receipt state. Partial refund cannot reverse whole affiliate commission.
- Customer order page shows quantities, inspection, refund state and actual external proof. Finance reconciliation calculates store net paid and detects invalid stock/ledger connections. 42/42 initial targeted tests PASS; baseline 3 unrelated legacy commerce test failures independently reproduced.

## 2026-11-10 — ProductVariant order returns published and independently verified
- Host source `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`, clean; Store.0043 migration applied with no pending, full source/env/MySQL rollback SHA256/gzip verified at `/home/sfkilvrs/3dprinthub-deploy-backups/20261110-144004-store-variant-rma`.
- Physical return, original variant sale/stock proof, quantity-specific inspection and only healthy inventory restock, externally proven refund/debit ledger and customer/admin RMA flow active. No fake payout or price rewrite.
- 176/176 relevant regression PASS; three unchanged pre-existing baseline tests documented separately. Independent finance reconciliation PASS, Store Admin HTTP200, Home/Store/Admin Login HTTP200; 3798 Variant stock/reservation fingerprints identical before/after, one real StoreOrder/payment and no return/refund/stock movement changed.
## 2026-12-07 — Phase50 A2S order media and watchdog recovery (Local-tested, deployment pending)
- Added bounded admin thumbnails and aligned private order-file access with staff `view_order` / `change_order` permissions.
- Added a fail-closed, exact-baseline GitHub-first deploy runner with read-only Order #1 media checks and full source/`.env`/MySQL rollback verification.
- Closed fd 3 for both detached reverse-tunnel children to prevent inheritance of the cron watchdog `flock`; added regressions.
- Local order media regressions 9/9, runner contract 5/5, watchdog contract 3/3 pass. No Production code, DB, order, or uploaded media has changed yet.


## 2026-12-07 — Phase50.A.2U Order journey wizard (LOCAL_TESTED)
- Added seven-stage order journey models and migration/backfill, append-only audit events, admin editing/progression, customer-visible status timeline and owner-scoped response/address submission.
- Existing order and finance forms remain in place. Legacy stages are seeded conservatively; added-payment actions are blocked until a ledger-backed adjustment/allocation flow is available, so journey edits cannot change the accepted quote or existing payment capacity.
- Verification after correction: website plus focused journey tests 41/41; migration drift check, Django check, compile and `git diff --check` passed.
- GitHub and Production delivery pending; no Host mutation performed.

### Phase50.A.2U clarification
The immutable original quote snapshot is preserved. An active admin-requested extra is added to the effective payable total and removed if the step is skipped. Final combined verification: 39/39 website and order-journey tests passed; Production remains unchanged.


### Phase50.A.2U correction and final verification
A prior draft incorrectly stated that journey payment requests altered the payable total. That behavior was removed before release: the wizard blocks extra-payment requests until a ledger-backed allocation is implemented. No accepted quote or historic payment capacity can be changed through journey steps. Final combined website/order-journey suite: 41/41 PASS; Production remains unchanged.
### Phase50.A.2U final correction (supersedes earlier draft notes)
Journey payment requests do not change the payable total; they are blocked until a ledger-backed allocation exists. Quote snapshots and historic payment capacity remain unchanged. Final combined website/order-journey suite: 42/42 PASS, including migration seeding. Production remains unchanged.


## 2026-12-07 — Phase50.A2U guarded order-journey deployment

Added a source-controlled Host deployment runner with exact baseline/target guards, cPanel quota threshold, strict target allowlist, verified rollback artifacts, and an exact migration-plan check. Runner contract test and 42 website tests pass. No Production migration or source change has run.

## 2026-12-07 - Phase50.A2U Order journey deployed
- Deployed audited seven-stage order journey to Production (`c65aef33a2903c6f555a5a00cbe8684fc9130ce5`).
- Applied migration 0029; verified no pending/drift migrations and seven stages for order #1.
- Admin order change form now visibly shows completed/current/remaining stages and a link to edit/progress them. Passenger restarted; rollback artifacts preserved and checksummed.
- Customer-facing journey still requires separate live browser verification. Extra payment requests remain guarded by ledger allocation.


## 2026-12-07 — Phase50.A2U delivery reconciliation
- Fixed journey stage mapping to honor the service-order delivery record.
- Added idempotent Website migration 0030 to mark historical delivered/non-cancelled journeys complete with an audit event and authoritative final timestamp.
- No order or payment state is changed.

### Production verification — 2026-12-07
- Runtime SHA `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`; migration 0030 applied.
- Authenticated live Admin page now shows all seven Order #1 stages completed. Final stage timestamp agrees with the delivered record (`2026-11-14 18:17:01.772537+00:00`).
- Guarded deployment backup, checksums/gzip, exact MySQL migration plan, ff-only promotion and Passenger restart passed. Rollback retained at `/home/sfkilvrs/3dprinthub-deploy-backups/20261207-185959-phase50-a2u-delivery-reconcile`.
- Customer-side timeline remains a separate read-only verification task; no payment/order/customer data was changed.
## 2026-12-14 — Store ZarinPal online checkout (local tested)
- Added a gated online-payment choice to Store checkout, preserving the existing manual-transfer flow.
- Added callback-token-based ZarinPal start/verify flow, exact amount/currency snapshots, safe provider-data redaction, and idempotent order/invoice/fulfillment completion.
- Added a customer invoice/receipt link after successful payment, a safe gateway-readiness message in SiteSetting Admin, and an operator attention status for ambiguous gateway requests.
- 28 focused existing/new payment tests passed; migration check reported no model drift. Draft [PR #82](https://github.com/farazha2203/3dprinthub/pull/82) is open. No merchant credential, live payment, or Production deployment was performed. See `docs/phases/PHASE50_A3_STORE_ONLINE_PAYMENT.md`.
## 2026-12-14 — Store ZarinPal checkout and Host evidence
- Implemented the Store checkout ZarinPal request/verify flow, callback token, amount/currency snapshot, idempotent fulfillment, safe payload redaction, and operator attention for ambiguous attempts. 28 focused gateway/payment tests passed; draft PR #82 is at `327eb4096c5f44d4d5cca3d1e5d5dd35f0f380c2`.
- cPanel Errors was read after session recovery; latest visible messages were Passenger restart markers without a correlated Admin payment traceback. Previous quota was 99.04%; estimated safe compaction recovered about 31.8 MB, but refreshed account quota remains unavailable and deployment is blocked on the runner reserve check.
- Production source/database and merchant credentials remain unchanged. Live charges/refunds, merge, deployment, browser sandbox UAT and Admin 500 diagnosis remain pending.
## 2026-12-14 — Store payment reconciliation and receipt isolation (local tested)
- Added safe customer and operator Verify-again actions for saved ZarinPal attempts; reconciliation reuses the saved Authority and amount and cannot create a duplicate payment request.
- Kept ambiguous provider results pending and visible for review; the existing idempotent payment completion remains the only path to paid/fulfillment state.
- Prevented manual bank-transfer receipt submission from overwriting or changing a pending/failed Gateway ledger record.
- Full focused payment/checkout regression: 40 tests passed after callback-state, customer ownership, and receipt-review safeguards. No live charge, credential change, Production mutation, or deployment.

## 2026-12-14 — Repair payment and finance Admin list failures (local tested)
- Replaced MySQL timezone-dependent date hierarchies with built-in date-range filters across 13 Admin lists; added regressions for every affected list.
- Fixed the StoreOrder profit display's bound-method signature and ProductionJob profit formatting.
- Confirmed on the live Host, read-only, that `CONVERT_TZ()` for `Asia/Tehran` returns `NULL`; with candidate corrections applied only in memory, all 13 live-data changelists rendered HTTP 200.
- 46 related tests passed on Django 6.0.7. Production source, DB, settings and payment data remain unchanged; rollout is pending PR review and Host rollback gates.


## 2026-12-14 — Admin payment setup read-only review
- Reviewed the authenticated live SiteSetting list and payment tab. Payment settings were already separated into a form tab; the online-payment switch is off. No live settings were changed and no credentials were inspected.
- Updated Draft PR #82 description and phase state to distinguish tested code SHA `2d8ef3b8108e1f68e0907191425b9c7075baf644` from latest docs-only PR head `d474b8bffc2a1291f08bba7b7e5be5bc06d17348`.
- Next: define and implement a separate local Admin onboarding/workflow phase for payment readiness, orders, and product-source separation.


## 2026-12-14 — Admin payment setup read-only review
- Reviewed the authenticated live SiteSetting list and payment tab. Payment settings were already separated into a form tab; the online-payment switch is off. No live settings were changed and no credentials were inspected.
- Updated Draft PR #82 description and phase state to distinguish tested code SHA `2d8ef3b8108e1f68e0907191425b9c7075baf644` from latest docs-only PR head `d474b8bffc2a1291f08bba7b7e5be5bc06d17348`.
- Next: define and implement a separate local Admin onboarding/workflow phase for payment readiness, orders, and product-source separation.


## 2026-12-14 — StorePayment Production 500 remains open
- Reproduced the exact `/admin/store/storepayment/` error in the authenticated browser. Candidate fix remains local to PR #82; no Production mutation occurred.
- Re-ran 46 related regressions, Django check, migration drift and diff hygiene; passed with documented optional warnings.
- Dedicated Host health transport closed; deployment cannot proceed until that project route and fresh rollback capacity are verified.

## 2026-12-14 — Payment Admin reliability hotfix (LOCAL_TESTED)
- Replaced timezone-dependent `date_hierarchy` on affected payment/order/finance/source Admin lists with date filters.
- Fixed two Store Admin profit display render errors under Django 6.
- Added regression coverage for all 13 affected changelist routes and both profit helpers; 6/6 focused Admin tests pass.
- Related Store checkout/provider integration suites pass 46/46 on the isolated payment candidate. No schema or Production state changed.
- Production deployment awaits verified quota reserve and rollback capacity.

## 2026-12-14 — A3 guarded release preparation
- Added a Host identity/SHA-pinned GitHub-only runner for Store.0044 with strict delta, real quota reserve, rollback backup/checksum, no-live-gateway, financial-state preservation, migration and 13-list Admin render gates.
- Runner writes a separately invoked source/schema rollback script and checks backup size and free quota after all rollback artifacts have been created.
- Added offline runner contract assertions and direct RequestFactory rendering for all 13 affected Admin changelists. Combined payment/Admin regressions pass 47/47.
- Production unchanged; merge/release, actual Host reserve probe, deployment, live page verification and Sandbox UAT remain pending. Windows has no WSL distro, so local `bash -n` could not run.

## 2026-12-14 — Phase 50.A.3 deployed and Admin 500s resolved
- Merged PR #82 and deployed exact release SHA `73087f04adff86a07aaaaf84c79cc0c357015227` through the dedicated 3DPrintHub tunnel.
- Passed real 48/32 MiB quota probes and created a verified source/.env/full-MySQL rollback (21,317,527 bytes) at `/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment`.
- Applied Store.0044; empty migration plan, unchanged live order/payment state, callback token uniqueness, 13/13 Admin render smoke and public Home/Store checks all passed.
- Authenticated browser verified StorePayment, Website Payment, Payment Ledger and SiteSetting pages now load. Gateway remains safely disabled because Merchant ID is not configured; Sandbox transaction UAT and live-payment acceptance remain pending.
- Added authenticated ZarinPal Payment Setup page with masked readiness state, setup instructions and Store/service checkout coverage. No credential persistence, Production activation, or live payment was performed. Local focused payment/Admin regression: 42/42 passed.
- Added authenticated ZarinPal Payment Setup page with masked readiness state, setup instructions and Store/service checkout coverage. No credential persistence, Production activation, or live payment was performed. Local focused payment/Admin regression: 42/42 passed.
## 2026-12-15 — Reconcile late verified service payments

- Prevented a late successful ZarinPal Verify from marking a cancelled service order paid or creating a ledger credit. Preserve its provider reference and `verified_order_terminal` state for Finance review; keep the order cancelled and payment pending.
- Added regressions proving the cancelled-order race, temporary Verify retry and rejected Verify behavior. Combined payment/Admin/Store tests pass 52/52; temporary errors do not create premature ledger credits, and rejected Verify creates none. System check, no-migration check, AST syntax and diff hygiene pass.
- No Production configuration/data or real transaction changed.


## 2026-12-15 — Guard service payment settlement against cancellation races

- Added a final Order terminal-state check inside the locked payment settlement transaction. A successful provider Verify racing with cancellation is retained for Finance reconciliation without marking the payment paid or writing a ledger credit.
- Added a regression for cancellation between callback validation and final settlement. Focused payment/Admin/Store suite: 53/53 PASS on Django 6.0.7 with an in-memory SQLite database.


## 2026-12-15 — Reusable ZarinPal adapter and payment race guards

- Extracted the provider contract and ZarinPal HTTP adapter to `shared/payment_gateways/`; the `website.payment_gateways` imports remain backward-compatible. Other Django sites can pass explicit `ZarinPalConfig` without depending on this site's settings.
- Added a reusable integration kit with safe env sample, setup/dependency/infrastructure guide and acceptance matrix.
- Prevented late Verify from overriding a cancelled Payment/Order or creating a ledger credit; block new attempts while provider outcome awaits reconciliation; base stale-attempt expiry on last update rather than creation time.
- Focused ZarinPal/payment/Admin/Store suite: 56/56 PASS on Django 6.0.7 with an in-memory SQLite test database; no real payment or Production mutation.
## 2026-12-15 — Admin-managed ZarinPal settings (Local, not deployed)
- Added a dedicated Admin form for Merchant ID, limits, currency, fee display, Sandbox and gateway enable/default settings; Merchant ID is encrypted at rest and masked in the UI.
- Added server-side maximum payment amount checks for service and Store checkout; fee percentage is informational and does not alter checkout totals.
- Added migration 0031 and focused regressions (65/65 payment/Admin/Store tests pass). Production remains unchanged and Merchant ID is not configured.

## 2026-12-15 — Payment Admin safety follow-up
- Kept Merchant ID entry in Admin UI and blocked enabling live payments from the regular settings form; separate live activation remains a distinct not-yet-implemented gate.
- Store and service payment attempts now persist an AES-GCM encrypted snapshot of Merchant ID, Sandbox mode, and currency. Verify uses that attempt snapshot so later settings edits do not route an in-flight payment to a different merchant/environment.
- Added `website.0032_payment_attempt_gateway_snapshot` and `store.0045_payment_attempt_gateway_snapshot`. Focused Admin/service/store tests: 50/50 PASS; Django check, migration drift and diff hygiene pass. Production unchanged; deployment remains blocked by Host quota.

## 2026-12-15 — Credential rotation and Admin audit
- Credential decrypt supports `SECRET_KEY_FALLBACKS` for controlled Django key rotation; new ciphertext uses the active key. Documented a safe overlap/removal sequence.
- Admin audit now lists only changed configuration fields and records credential replacement/clear without logging its value.
- Regression coverage added. Local verification and PR update follow; Production untouched.
Verification refresh: **51/51** Admin/service/Store focused tests pass after rotation and audit changes; `manage.py check` and migration drift check pass with the existing optional warnings.
## 2026-12-15 — Admin-only ZarinPal integration kit clarification
- Reworked the cross-site adapter example to consume Admin-stored configuration in memory rather than read Merchant ID from environment variables.
- Removed the Merchant ID variable from `.env.example`; described encrypted storage, per-attempt snapshots and separate Live activation requirements.
- Updated PR #84 only; no runtime source or Production settings changed.
## 2026-12-15 — ZarinPal Admin review hardening
- Regular Admin saves now reject Sandbox-off configuration whether or not online payments are enabled; Live requires a separate flow.
- Re-entering the existing Merchant ID re-encrypts it using the current Django key, enabling the documented planned rotation flow while preserving blank-to-keep.
- Added regressions and corrected key-rotation guidance. Pinned Django 6.0.7 verification: Admin 11/11, combined payment/Admin/Provider/Store 60/60, migration drift none, Django check passed with known warnings, and `pip check` clean.
# 2026-12-15 — Final delivery planning and Admin-only payment configuration clarification

- Added a G0-G6 final delivery plan and one actionable next work package, based on current PR, Host and authenticated Admin-route observations.
- Restored the Owner execution precedence section supplied for this project into `AGENTS.md` without replacing the release branch's existing Host and safety rules.
- Clarified in the reusable ZarinPal integration guide that Merchant ID and gateway business settings are entered only in the Admin UI; environment variable names are legacy compatibility information. The Admin setup route is still not deployed.
- No Production, customer, payment or backup data changed. PR #84 remains Draft and deploy remains gated by valid fresh quota and rollback evidence.
## 2026-12-15 — Admin-only gateway setup rule clarified
- Made the reusable ZarinPal adoption guide require an Admin form as the only merchant/business-settings entry path on every site; clarified that `.env` examples do not contain or request Merchant ID.
- Updated Master Mission and final delivery plan to distinguish operator-entered gateway values from the application's infrastructure encryption key. No runtime code, credentials or Production state changed.
## 2026-12-15 — Add CI coverage for Admin-managed ZarinPal candidate
- Added a credential-free Python 3.12/SQLite workflow for encrypted Admin configuration, migration drift, Store/Service callbacks, provider and readiness regressions.
- Identified that the older Phase50.A3 deployment runner only accepts Store.0044 and its old baseline; it cannot safely deploy this Admin candidate. No Production operation performed.
- First CI attempt exposed the Production-default media directory in a receipt-upload test; isolated CI media now points at runner temp storage.
- Final GitHub payment CI passed at candidate SHA `8e2cdb8e`; 78 focused tests, compile, Django check, migration drift, dependency/diff checks, exact deploy-runner contract and Bash syntax. Fresh Host quota remains below deployment reserve.
## 2026-12-15 — Admin-only ZarinPal configuration release gate
- Confirmed the setup form, encrypted Admin credential storage, Store/Service Sandbox checkout path, reusable provider adapter and multi-site adoption guide are in PR #84; merchant/business settings are entered only through Admin, never a project settings file.
- Candidate docs SHA `db06d4a24f392759ef682fbb43e8b4a3ee68893e` passed workflow run `49546301907`; Production remains at `73087f04adff86a07aaaaf84c79cc0c357015227` and does not serve the setup route.
- Fresh UAPI quota is 29,138,944 bytes (27.79 MiB) free, below the runner's 48 MiB gate. No reserve probe, backup deletion or deployment was performed. Preserve all backups; the Admin route and owner credential entry remain pending deployment.
