## 2026-12-15 — Service quote Sandbox acceptance correction
A fresh no-charge run through an isolated SQLite database and a local callback reachable from the checkout browser passed: provider `Status=OK`; server Verify code `100` and reference present; service Payment and Order `paid`; one ledger entry; duplicate callback preserved paid state and ledger count `1`. The earlier `testserver`/expired-Authority result was inconclusive and is superseded, not a confirmed application failure. Production gateway remains disabled; Host quota is still below deploy/rollback reserve. No Production/customer data or the protected Windows Catalog Center was accessed.
## 2026-12-12 — Enamad trust seal on the homepage
Status: LOCAL_TESTED / GITHUB_PENDING / PRODUCTION_PENDING. The exact owner-supplied official Enamad markup is below the Home footer only. The dedicated deployment runner is limited to this template delta, no DB/static/media changes, and quota-safe verified rollback. Close after live Home HTTP/markup verification. See docs/phases/PHASE50_ENAMAD_HOME_EMBED.md.
## 2026-12-08 — Phase50.A2U customer order journey visual completion
- [x] Preserve the existing seven-stage admin-owned workflow and owner-scoped customer actions.
- [x] Add customer progress summary, visually distinct completed/current/pending/skipped states, timestamps and responsive action panel.
- [x] Add regressions for accessible progress, completed journey state and internal-note privacy; focused presentation suite 5/5 PASS.
- [ ] Run full related website regressions and local responsive browser review.
- [ ] Publish exact tested SHA to the A2U release branch, deploy with fresh checksummed rollback, and verify live assets/routes.
- [ ] Verify Order #1 in its rightful customer account session; no ownership bypass.

## 2026-10-13 — Phase50.A2Z public social contact
- [x] Isolate the contact/footer change on the current GitHub A2W Release lineage; preserve canonical dirty WIP.
- [x] Read WhatsApp from SiteSetting; prefer configured Instagram setting/SEO `same_as`, with fallback to the already owner-verified Organization-schema profile; normalize local/international WhatsApp formats.
- [x] Add desktop/mobile header links, clickable Home contact links, and shared footer on Home, Store, customer account, auth, order-detail and password-reset pages.
- [x] Rerun focused regression with standalone customer-page coverage: 8/8; Django system check and no-migration check pass with known warnings.
- [x] Validate A2W deployment-runner contract 7/7, Python compile, Bash syntax and diff hygiene.
- [x] Push the tested commit to GitHub release branch and verify exact target SHA `d196edc6a3dffc54add147a9d4b4c7cf49b62895`.
- [x] Fast-forward deploy from Host SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`; verified full rollback backup, empty migrations, clean runtime, Home/Store social links and all eight service routes.

## 2026-09-21 - Phase50.A.2X Server parity + Hero public-media closure
- [x] Reproduce real #620 case-only REPUBLISH_PARITY_MISMATCH.
- [x] Verify Production exact clean baseline 03042d... through dedicated reverse tunnel.
- [x] Patch material-only parity to case-insensitive semantic equality; retain all other strict parity gates.
- [x] Carry authoritative SEO assignment onto the Production release lineage.
- [x] Focused Server 6/6 + compile/diff/Django/no-drift PASS.
- [x] Commit/push exact hotfix SHA 143848ee... and verify remote equality.
- [x] Fresh Host source/env/MySQL rollback backup 20260921-163018-phase50-a2x-server-parity.
- [x] Explicit fetch + ff-only Production deploy from GitHub.
- [x] Controlled #620 retry: Product #41 / Slider #17 / parity PASS / Product+media HTTP 200.
- [x] Prove #620 160 active Variants are authoritative (64 + six times 16), with stale_active_count=0.
- [x] Isolate Hero #17 stored private-media URL while effective/rendered Product-owned media remains healthy.
- [x] Implement Product-owned Hero URL persistence and local regressions (11/11 + 16/16 PASS).
- [x] Commit/push Hero persistence follow-up `94e53831...` and verify remote equality.
- [x] Fresh Host rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20260921-165608-phase50-a2x-hero-media-minimal` + exact-SHA no-migration deploy.
- [x] Normalize existing Hero #17 stored URL to canonical Product media without re-publishing #620; Hero/Product revisions remain 1.
- [x] Verify Home DOM/browser, Hero media HTTP 200, no imported-models public URL, final clean Host.
- [x] Close A2X as PRODUCTION_VERIFIED.

## 2026-09-20 - A2R payment readiness panel

- [x] Reuse existing gateway status authority and manual-payment singleton.
- [x] Add secret-safe Payment Readiness panel to Admin Command Center.
- [x] Add direct Treasury link to manual-transfer settings.
- [x] Add regression that verifies status and rejects rendering payment destination values.
- [x] Extend A2R CI scope with Command Center tests.
- [x] GitHub CI regression PASS on exact source SHA `22437cbbfe263db9134c74fb1ed65b04eab015f8` (run `35499242459`).
- [x] Canonical Windows Local regression PASS on exact tested source `fef8a27dfb66f367a3b383004e21dc7ca18e4659`.
- [ ] Promote only after gates pass.

## 2026-09-20 - Phase50.A.2S Social + finance reconciliation
- [x] Create isolated A2S branch from accepted A2R.
- [x] Port only final hardened Social services/config/tests from the parallel Social lineage.
- [x] Wire Buffer/Direct provider, secure Buffer key, companion Story and media host into current Qt app without importing unrelated Image/Product changes.
- [x] Social 32/32 + Qt 32/32 + Settings construction 1/1 + compile/diff-check PASS.
- [x] Real Buffer Instagram connection PASS.
- [x] Real Catalog policy-v4 scan: 6 public-ready, zero forbidden-free violations.
- [x] #625 current-ACK Feed + Story duplicate prevention verified; no repost.
- [x] Commit/push exact Social slice at `552fa79289fb051c5672ee3e893b9723979ec67a`.
- [x] Audit StorePayment / Website PaymentLedgerEntry / ProductionJob finance authorities; Production baseline has zero financial rows and no current discrepancy.
- [x] Implement read-only reconciliation command without creating a second ledger.
- [x] Persist manual-payment reviewer evidence through existing StoreOrderEvent / PaymentLedgerEntry metadata.
- [x] Focused 7/7 + adjacent payment/finance 39/39 + check/no-drift/diff-check PASS.
- [x] Commit/push finance + receipt-audit source at `8fabbcd59e1b5526e96833238f4999fffc678aed`.
- [x] Fresh authenticated Production preflight: clean `888af6b4...`, correct MySQL, empty migration plan, Phase30 audit OK.
- [x] Build and Local-test guarded no-migration A2S deploy runner.
- [x] Commit/push exact runner checkpoint `a8baf281f2a60cb4acbf301d9db32ef12a627811` and execute it through the dedicated reverse tunnel.
- [x] Fresh source/.env/MySQL rollback verified before source promotion.
- [x] Production read-only Phase30 + Phase50 finance reconciliation acceptance PASS.
- [x] Home/Store HTTP smoke + final clean Host worktree PASS.
- [x] Mark A2S finance/receipt audit ACCEPTED.

## 2026-09-20 - Phase50.A.2R payment/finance/admin closure

- [x] Audit existing manual-transfer, ZarinPal, ledger, finance dashboard and Admin foundations.
- [x] Confirm \`StorePaymentSettings\` already exists in migration 0037 and is already Admin-registered.
- [x] Isolate A2R WIP/rollback branches from the A2Q Site release.
- [x] Remove payment destination literals from current bootstrap command/tests.
- [x] Make manual-payment command env-only, dry-run by default, explicit apply + activate/deactivate, and value-redacted in output.
- [x] Classify \`StorePaymentSettings\` in Finance Admin navigation.
- [x] Add focused secure-command/navigation regressions.
- [x] Canonical Windows Local compile/check/no-drift/empty-plan + payment/Admin regression 29/29 PASS on tested source `fef8a27dfb66f367a3b383004e21dc7ca18e4659`.
- [x] Prepare Local-tested guarded A2R release runner and release branch from exact tested WIP lineage.
- [x] Commit/push ERR-49-189 resume correction and execute fresh-backup Production resume to exact `888af6b4551b2e6b1e5681aab4c3d9610735474a`.
- [x] Production read-only identity/DB/migration verification PASS after dedicated `127.0.0.1:22024` tunnel recovery.
- [x] Fresh MySQL pre-activation backup verified after quota cleanup (`20260920-163425-phase50-a2r-manual-payment-activation`).
- [x] Approved manual-payment destination stored through authenticated Admin; masked readiness confirms configured + active.
- [x] Payment Readiness + public Production Playwright smoke PASS (Home/Store/Product/Checkout/Admin route).
- [x] Production rollback-only manual-payment UAT PASS: Checkout -> receipt upload -> Admin review -> approval -> DB/inventory/file cleanup.
- [x] Phase50.A.2R ACCEPTED.
- [ ] Continue Instagram/SEO Social changed-revision-only workflow.
- [ ] Reconcile StorePayment / Website PaymentLedgerEntry / finance summary authorities.
- [ ] Close manual receipt audit trail and reporting.
- [ ] ZarinPal config/audit UI and finance reconciliation slices.

## 2026-09-20 - Phase50.A.2Q Hero shadow/cache hardening
- [x] Reverify clean Production baseline `36a69e76...` and public Home 50.9.0 with no current `id="shadow"`.
- [x] Match owner screenshot to the retired Example-4 lower shadow strip rather than slider border.
- [x] Add cache-safe CSS hard-kill for any legacy `#shadow` node and runtime removal before Slicebox initialization.
- [x] Bump Hero CSS/JS cache key to `50.10.0`.
- [x] Preserve 1280px frame, Product SEO/link overlay, arrows/dots and native 3D cuboid transition.
- [x] Django check/no-drift + Hero/Home 19/19 + Node + runner syntax + diff-check PASS.
- [ ] Commit/push exact release and rollback ref; verify live GitHub SHA.
- [ ] Guarded Production deploy through dedicated reverse tunnel with source/env/static rollback.
- [ ] Fresh Chromium desktop/mobile acceptance: no lower dark strip, no legacy shadow DOM, transition/dots/arrows healthy and no overflow/errors.
- [ ] Close release docs and continue A2R payment/finance/admin.

## 2026-09-19 - ERR-49-181 profile-driven parity ownership
- [x] Run first post-A2M controlled #625 retry from a fresh Catalog backup.
- [x] Fail closed on `product.fixed_price expected=1095000 actual=0`; receiver transaction rolled back.
- [x] Identify ownership mismatch: Product.fixed_price=0 is correct for explicit profile-driven pricing.
- [x] Update parity to require zero Product fixed price when sales profiles exist while retaining Profile range/Variant checks.
- [x] Add dedicated regression and guarded no-migration hotfix runner from Production `6f55e034...`.
- [ ] Commit/push exact hotfix and rollback ref.
- [ ] Deploy with verified source/env/MySQL backup.
- [ ] Restore Windows #625 publish linkage from verified pre-attempt Catalog evidence and retry exactly once.
- [ ] Require strict parity, same Site Product #39, current 3 active CC rows, current media and public Browser/API PASS.

## 2026-09-19 - Phase50.A.2N homepage Hero clean-frame closure
- [x] Diagnose owner screenshot with real Production computed styles.
- [x] Prove wrapper/slider border/shadow are zero and identify JS `onReady -> $shadow.show()` as the real source.
- [x] Remove legacy shadow DOM/runtime/CSS while preserving arrows, dots and native Slicebox cuboids.
- [x] Bump Hero CSS/JS cache key to 50.9.0.
- [x] Correct stale 840px test expectation to accepted 1280px Hero frame.
- [x] Focused 32/32 PASS + Node syntax + diff-check.
- [ ] Commit/push exact combined A2M+A2N release and rollback ref.
- [ ] Guarded Production deploy with collectstatic/public marker/no-shadow checks.
- [ ] Chromium desktop/mobile acceptance: no rectangular shadow edge, 3D transition still works, no page errors/overflow regression.

## 2026-09-19 - Phase50.A.2M authoritative full re-publish
- [x] Reproduce #625 / Site #39 false-success update: revision 7 ACK passed while two stale EP49-3F Variants remained active.
- [x] Make explicit Windows sales_profiles_json the sole active commerce matrix; retain historical rows inactive.
- [x] Suppress legacy EP49 regeneration when current Windows profiles exist.
- [x] Extend republish parity to compare total active Variant count, not only current CC rows.
- [x] Verify current ProductImage replacement remains exact to the selected/finalized Windows media set.
- [x] Focused Server 25/25 PASS; Django check/no-drift/diff-check + deploy-runner syntax PASS.
- [ ] Commit/push exact A2M release + rollback ref and verify live GitHub SHA.
- [ ] Guarded no-migration Production deploy from exact 9ce01fdc baseline with source/env/MySQL rollback.
- [ ] Fresh Catalog backup, exact tested Windows runtime, one controlled #625 same-identity re-publish.
- [ ] Require exactly three active CC Variants, zero stale active rows, current weight/material/time/price and exact current media.
- [ ] Desktop/mobile Browser + Variant API acceptance and final documentation closure.
- [ ] Resume Instagram only after Site acceptance; current Buffer Feed/Story still has no successful receipt.

## 2026-09-19 - Canonical media route + manual payment go-live
- [x] Reverify tunnel/Host identity/head/worktree and effective Production MEDIA_ROOT.
- [x] Prove #625 strict DB parity is already PASS and isolate public failure to `/media/p/` HTTP 404.
- [x] Route only canonical public `p/` media in DEBUG=False while private imported working-media remains denied.
- [x] Verify existing bank-transfer checkout/receipt/review flow and Production configuration state.
- [x] Add approved dry-run payment seed + best-effort operator receipt notification to the release lineage.
- [x] Compile/check/no-drift + media/payment/checkout/unified-import 18/18 PASS.
- [ ] Commit/push exact release + rollback branch.
- [ ] Guarded no-migration Production deploy and canonical media HTTP 200 verification.
- [ ] Fresh verified DB rollback -> apply payment settings -> safe read-back.
- [ ] Reconcile #625 Local ACK without another Site import; then real Feed+Story.
- [ ] Retain current/milestone rollback evidence and delete redundant Host deploy backups; measure reclaimed bytes.

## 2026-09-19 - #625 stale Profile range finalization
- [x] Execute one real #625 publish after pricing/Hero deploy; strict parity fails closed only on stale Profile range 705k-825k.
- [x] Prove incoming Filament/Variant facts are fresh because parity reports no Variant/Offer mismatches.
- [x] Extract one reusable `finalize_product_variant_prices()` authority.
- [x] Finalize Profile range immediately after `sync_desktop_profile_matrix` mutates CC-P Variants.
- [x] Exact stale-range regression: 705k-825k -> 1.095m-1.215m PASS.
- [x] Pricing/API + Unified Import E2E 12/12 PASS; compile/check/no-drift PASS.
- [x] Rebase guarded deploy runner on exact Production `8ec35d...`.
- [ ] Commit/push fix + rollback ref.
- [ ] Guarded Production deploy with fresh source/.env/MySQL/static rollback evidence.
- [ ] Re-mark #625 ready, fresh Catalog backup, one changed-condition republish retry.
- [ ] Full Product #39 read-back/browser verification, then real Instagram Feed+Story and Highlight queue.

## 2026-09-19 - Hero frame/mobile image-priority hotfix
- [x] Reverify recovered dedicated tunnel and exact clean Production baseline `ba05c7fc...`.
- [x] Remove visible Slicebox outer border/outline/box-shadow without altering the vendored engine.
- [x] Mobile <=720px: use 4:3 image-priority Hero, hide description/SEO keyword/CTA and keep only compact two-line title overlay.
- [x] Bump Hero CSS cache version to `50.8.0`.
- [x] Extend guarded pricing runner with static rollback backup, collectstatic `umask 022`, CSS SHA parity and public Home/CSS marker checks.
- [x] Combined Hero+pricing gate 16/16 PASS; check/no-drift/runner syntax/diff-check PASS.
- [ ] Commit/push exact combined release SHA.
- [ ] Deploy through authenticated 22024 runner and verify Production desktop/mobile source markers.
- [ ] Continue real #625 republish/read-back and Instagram Feed+Story acceptance.

## 2026-09-19 - ERR-49-174 shared pricing authority
- [x] Reproduce strict #625 price parity failure after media-path recovery.
- [x] Implement Desktop-managed Site formula parity: material + print + supervision + preheat + assembly.
- [x] Map exact Desktop part/support weights, print time, support multiplier and assembly fee into Variants.
- [x] Make managed `CC-P...` Variants authoritative for Product public range when present.
- [x] Targeted pricing/mapping/API tests 5/5 PASS; compile/check/no-migration-drift PASS.
- [x] Create rollback branch `backup/pre-phase50-a2l-pricing-engine-20260919 @ ba05c7fc...`.
- [ ] Commit/push exact Server pricing candidate.
- [x] Add guarded pricing deploy runner with baseline/live-GitHub/MySQL/readiness/no-drift/source+env+DB backup/runtime authority gates; Bash syntax/diff-check PASS.
- [ ] Commit/push deploy runner.
- [ ] Restore/verify dedicated tunnel and Production baseline.
- [ ] Execute runner for exact GitHub SHA; require verified source/.env/MySQL rollback backup + ff-only deploy.
- [ ] Real #625 republish after Windows owner-default PLA repair; require strict range parity/read-back.

## 2026-09-19 - ERR-49-173 #625 republish/media-path closure
- [x] Reproduce the owner's failed #625 resend from real Catalog receipts: three FTP PASS / receiver rollback attempts with MySQL `Data too long for column 'image'`.
- [x] Prove the path boundary: real main path 98 chars, Gallery path 106 chars, persisted ImageField max 100.
- [x] Implement compact content-addressed `p/<desktop-id>/<sha12>/<seo-basename>` storage with explicit model max-length guard and collision fail-closed behavior.
- [x] Preserve exact SEO basename and idempotent same-byte reuse; no migration/schema change.
- [x] Focused unified-import/Profile/Hero 18/18 PASS; compile/check/no-drift PASS.
- [x] Add guarded Production hotfix runner from exact baseline `c04539a...`.
- [ ] Commit/push exact hotfix and rollback branch; verify live GitHub SHA.
- [ ] Deploy through dedicated reverse tunnel; require clean worktree and public Product #39 smoke.
- [ ] Take fresh Production MySQL/Product #39 media rollback backup.
- [ ] Official Windows pipeline: #625 mark-ready/publish once; require strict parity ACK, Product #39 identity retained, SEO basename/SHA/price/Profile/Variant read-back PASS.
- [ ] Buffer Instagram Post+Story only after the verified new Site ACK; primary Product image first, tracked Product link, SEO caption/ALT/hashtags and nationwide-Iran shipping copy.
- [ ] Close docs and relaunch exact tested Windows runtime.

## 2026-09-19 - Phase50.A.2L site-priority release
- [x] Recover and authenticate dedicated reverse tunnel `22024`; verify Host identity, clean Production baseline and watchdog cron.
- [x] Build Production-based release containing only Example-4 Slicebox Hero + Product Admin 504 fix.
- [x] Local syntax/check/no-drift and focused Hero/Admin 25/25 regression PASS.
- [x] Add guarded no-migration deploy runner with source/.env/static rollback evidence and Production HTTP/runtime gates.
- [x] Commit/push exact release `28cac45...` and verify live GitHub SHA.
- [x] Deploy ff-only from GitHub through the dedicated reverse tunnel; backup/readiness/no-migration/static-wrapper gates PASS.
- [x] Detect ERR-49-170 in real Chromium: nested Slicebox vendor assets 404 because new public directories inherited `0700`.
- [x] Add repository-owned static permission prevention + dedicated guarded hotfix runner.
- [x] Push/deploy ERR-49-170 static permission hotfix; Production is clean at `16e24292...`.
- [x] Verify nested Slicebox assets HTTP/MIME, runtime `ready=1` and real desktop Example-4 transition.
- [x] Detect ERR-49-171 external first-slide mobile collapse and implement Product-backed-first + 16:9 reserved sizing.
- [x] Enlarge Slicebox to 1280px wrapper, expose Product SEO title/description/focus keyword/schema, and make image + full Product caption link to Product detail.
- [x] Reproduce ERR-49-172 on real #625 -> Site #39; prove ACK was partial and Product media filenames churned.
- [x] Implement transactional complete Republish parity + SEO filename-preserving content-addressed Product media + manufacturer preservation.
- [x] Focused regression 37/37 PASS; compile/check/no-drift PASS.
- [ ] Commit/push exact A2L closure candidate and verify live GitHub SHA.
- [ ] Guarded no-migration Host deploy from exact GitHub SHA through reverse tunnel.
- [ ] Chromium desktop/mobile verify enlarged Hero, nonzero mobile height, Product SEO copy and real Product navigation.
- [ ] Fresh Local Catalog backup + Production MySQL/Product-media backup, then controlled #625 same-identity republish.
- [ ] Read back Product #39 media names/SHA, price range, active variants, material/brand/manufacturer/color/weights/time and public page before clearing closure.

## 2026-09-16 - Phase50.A.2J standalone Hero acceptance
- [x] Recover and verify the dedicated 3DPrintHub reverse tunnel/watchdog path.
- [x] Keep the client-facing Store empty: Product/Variant/ProductImage = `0/0/0`.
- [x] Replace the public top Hero with standalone A2J CSS/JS; no legacy A2I/Phase49 Hero JS is loaded.
- [x] Fix ERR-49-147 by bounding Persian Hero description persistence to the real model max length and using explicit short Seeder copy.
- [x] Focused 29/29 and broad Hero 90/90 tests PASS; compile/check/no-model-drift/diff-check PASS.
- [x] Production source/GitHub release exact at `859b9e77...`; MySQL identity correct; migration plan empty; Host clean.
- [x] Verified rollback root `/home/sfkilvrs/3dprinthub-deploy-backups/20260916-030333-phase50-a2j-description-seed` including source bundles, MySQL gzip and Hero JSON checksums.
- [x] Seed exactly assets `119,120,135,136` in order `10,20,30,40` with safe `/#order` targets.
- [x] Browser desktop: four slides, real five-cuboid preserve-3d transition, slide change and overlay cleanup, no broken images/errors.
- [x] Browser mobile 390px: four slides, zero cuboids, fallback transition, no overflow/errors.
- [x] Store `/store/` HTTP 200 and empty after Hero release.
- [ ] Re-verify canonical Windows Catalog Center branch/head/SQLite backup/receiver readiness.
- [ ] Relaunch the exact tested Windows runtime so the owner can intentionally resend Products/images to the empty Store.
- [ ] Run one controlled resend/update from Windows after owner selects a Product; require strict ACK/public media/Store verification before widening.

## 2026-09-15 - Host transport recovery
- [x] Restore dedicated 3DPrintHub reverse tunnel and verify Windows `127.0.0.1:22024` listening.
- [x] Verify authenticated Host bridge identity/base.
- [x] Verify one-minute cPanel watchdog cron entry is present and uses `flock` + repository bootstrap.
- [ ] Deploy current GitHub handoff head through the reverse tunnel.
- [ ] Create fresh MySQL/media reset backup, execute eligible Store reset, and complete Production browser QA.

## 2026-09-15 - Client handoff transport blocker
- [x] Push application candidate and dedicated guarded deploy runner.
- [x] Prove Local Hero 50.3.0 in Chromium and Store Reset regression gates.
- [x] Diagnose reverse tunnel: Host bridge state exists; authorized-key fingerprint matches; Windows loopback 22024 closed.
- [x] Prove watchdog/cron stopped updating and FTPS has no command channel.
- [x] Prove stored FTP credential is not accepted by cPanel API and no `.cpanel.yml`/GitHub auto-deploy exists.
- [ ] Restore only 3DPrintHub cPanel watchdog/bootstrap execution.
- [ ] Run guarded GitHub deploy, verified reset backup, Store Reset and Production browser acceptance.

## 2026-09-15 - Client handoff deploy runner checkpoint
- [x] Push application candidate `dd1e770...` to canonical branch.
- [x] Browser-verify Local Hero 50.3.0: 1440x823 full-bleed, real temporary 3D cuboids, mobile fallback.
- [x] Add dedicated exact-baseline handoff deploy runner.
- [x] Runner bash syntax, diff-check and secret scan PASS.
- [ ] Commit/push runner and require GitHub checks green.
- [ ] Restore PrintHubTunnel only; verify Host branch/HEAD/worktree/MySQL/readiness.
- [ ] Run guarded GitHub deploy, create verified MySQL/media reset backup, reset Store if eligible, then Production browser acceptance.

## 2026-09-15 - Client handoff delivery gate
- [x] Re-read repository rules/state/errors/paths/active Phase from source of truth.
- [x] Preserve the existing dirty worktree and inspect Store Reset, Hero, publish/Instagram and timeout-reconciliation deltas instead of resetting them.
- [x] Complete fail-closed Store Reset API that preserves source assets/master data/Portfolio/Hero/history and refuses protected/manual/inventory-conflicted state.
- [x] Add repository-owned Store Reset backup-manifest/media helper with exact MySQL identity and checksum boundaries.
- [x] Upgrade Home Hero candidate to full-screen native 3D cuboids with random horizontal/vertical transitions and mobile/reduced-motion fallback.
- [x] Verify Site→Instagram order remains Site publish/public URL first, Instagram second; no social post without configured Professional credentials.
- [x] Local gates: 8/8 Store Reset+Hero, 57/57 broader Qt/Publish/Instagram/SiteConnection, compile, Node syntax, Django check, no drift, empty migration plan, diff-check PASS.
- [ ] Commit/push exact candidate and verify live GitHub SHA.
- [ ] Re-establish authorized reverse Host transport and verify Host root/branch/HEAD/worktree/MySQL/readiness read-only.
- [ ] Deploy only the GitHub candidate with fresh source/env/static rollback evidence.
- [ ] Generate fresh real MySQL gzip + Store Reset manifest/media backup and verify hashes/counts.
- [ ] Run Production reset only if preflight is eligible; verify Store Product/Variant/Image count reaches zero and protected/master/source/Hero data is unchanged.
- [ ] Browser-verify Production Hero desktop 3D transition, mobile fallback and public Home/Store HTTP after reset.
- [ ] Update final docs with deployed SHA, backup root, reset counts and browser acceptance before client handoff.

## 2026-09-14 - ERR-49-144 GitHub CI correction follow-up
- [x] Runtime/docs commit `1a5ba6a...` pushed and remote verified.
- [x] Fresh checksum-identical Catalog backup created and SQLite integrity/count parity verified.
- [x] Pushed Qt runtime launched successfully; startup structural contract PASS and DB post-launch quick check PASS.
- [x] Three GitHub workflows PASS on `1a5ba6a...`.
- [x] Diagnose Qt6 CI failure as stale three-column test expectation, not runtime regression.
- [x] Update parity test to the accepted four compact columns.
- [x] Run exact failed CI foundation/parity suite locally: 23/23 PASS.
- [ ] Push corrective test/docs checkpoint and require GitHub Qt6 CI PASS.
- [ ] After green CI, preserve the currently running owner foreground app for visual acceptance.

## 2026-09-14 - ERR-49-144 Published/gallery regression
- [x] Preserve `workflow_status=uploaded` Products in the Published lifecycle even when Local edits set `needs_update=1`.
- [x] Preserve republish discoverability through the existing Work Queue at the same time.
- [x] Count/render actual locally-displayable Product media instead of raw source URL count.
- [x] Reuse legacy numbered local WebPs read-only without weakening strict publish media mapping.
- [x] Disable mutating controls for legacy display-only files that lack trustworthy source URL identity.
- [x] Restore a compact four-column Product image gallery.
- [x] Verify real Catalog: Published=19; #33=16 real files; #34=25; #63/#628/#634=2 each.
- [x] Run focused + adjacent Qt/Crawl/Publish regression: 77/77 PASS.
- [ ] Commit/push exact isolated delta and verify live GitHub SHA.
- [ ] Create fresh Catalog rollback backup and relaunch the pushed Qt runtime for owner foreground acceptance.

## 2026-09-14 - Product #303 bounded sales candidate
- [x] Audit all approved non-uploaded candidates on a copied Catalog DB.
- [x] Identify #303 as the only candidate with no operator-only missing facts.
- [x] Preview keyword backfill from existing finalized image metadata on copied DB + copied Product folder.
- [x] Preview Content/Images finalization, media gate and publish gate PASS.
- [ ] Create fresh canonical Catalog + Product-media rollback backup.
- [ ] Apply the same StageCore repair to canonical #303 and verify no unrelated Product changed.
- [ ] Mark ready, receiver/FTP/Bridge gate, publish exactly #303, then strict public Variant/orderability/cart acceptance.

## 2026-09-14 - Sales expansion checkpoint: Product #62 accepted
- [x] Repair Catalog #62 with one canonical factual Profile using the mature CommerceCore ledger path.
- [x] Preserve existing Host/Site identity: asset 140 / Product 18.
- [x] Create fresh Catalog + Production MySQL rollback backups before writes.
- [x] Republish #62 through Batch 8.5 -> FTP -> Bridge; strict visibility/orderability/public-media checks PASS.
- [x] Real Chromium Cart acceptance: Variant 884, 500,000 Toman, quantity 1; POST intercepted before server.
- [x] Confirm current orderable Production set: Site Products 16, 17, 18.
- [ ] Deploy GitHub-approved `07772ca...` stale-public lifecycle fix through an authorized Host execution path.
- [ ] Republish #84; keep Product 19 inactive/noindex while selected black-matte stock remains zero.
- [ ] Audit the next factual ready subset; do not guess #43 Material/Color/image metadata.

## 2026-09-14 - ERR-49-138 stale-public gate
- [x] Prove #18/#19 active but 0 orderable Variants on Production.
- [x] Add committed deactivation/noindex path for already-public non-orderable Products.
- [x] Importer reports `publish_incomplete` and excludes non-visible Product from published count.
- [x] 19 focused E2E/visibility/Variant tests + no-drift PASS.
- [x] Commit/push ERR-49-138 source from exact `70a74e6...` baseline to GitHub (`07772ca...`).
- [x] Repair #62 with factual fixed-price/PLA-white/Profile data and republish; Chromium Cart acceptance PASS.
- [ ] Deploy `07772ca...` to Production through an authorized Host mutation path.
- [ ] Republish #84 fail-closed; keep off Store until selected black-matte inventory is real.

## 2026-09-14 - Active sales gate: ERR-49-135 real orderability
- [x] #628/#634 strict ACK + live customer Cart acceptance.
- [x] Detect #62/#84 false-positive visibility: public but no orderable Variant.
- [x] Local contract fix: canonical Profile required before FTP + shared Store orderability + visibility orderable gate.
- [x] Local compile/tests/check/no-drift/runner syntax gates PASS.
- [x] Commit/push exact orderability hotfix and verify GitHub head/CI.
- [x] Guarded no-migration Production deploy from exact `6569e5a...` to `70a74e6...`.
- [x] Backup Catalog and repair/re-publish #62 same identity; live Cart PASS.
- [ ] Repair/republish #84 only when lifecycle fix is live; current selected black-matte stock is zero.
- [ ] Keep #43 blocked until factual Material/Color and current image metadata are complete.

## 2026-09-14 - Sales launch gate passed
- [x] Deploy owner-license Host parity at `6569e5a...`.
- [x] Fresh Catalog backup before bounded retry.
- [x] Publish exactly #628/#634: strict ACK/public media/Product visibility PASS.
- [x] Real browser Variant/price/Cart wiring PASS with POST intercepted before server.
- [ ] Audit remaining ready #43/#62/#84 against current factual gates.
- [ ] Publish only passing subset, then verify strict ACK/public pages/media/cart before any larger batch.

## 2026-09-14 - Active sales-unblock gate: ERR-49-131 owner-license Host parity

The first bounded two-Product publish exposed a contract mismatch, not a legal-status rewrite requirement. Project owner policy already marks every reviewed Catalog source/license stage through explicit `source_license_owner_approved`; Windows readiness/export honors it, while the Host importer/conversion/visibility path ignored it and returned `review_required` for #628/#634. Local hotfix preserves raw license evidence and honors the separate owner approval at every Host gate. Automated Site/Catalog/no-drift/deploy-runner gates PASS. Next: GitHub-first no-migration Production promotion from `44a7be9...`, then retry only #628/#634 from a fresh checksum Catalog backup. Broader Product publishing remains bounded until both receive strict Store-visible ACK and live cart verification.

## 2026-09-14 - Controlled Product gate PASS; bounded publishing unlocked

Production is now exact clean `44a7be9...` with the ERR-49-125 Product-owned public-media fix and A2I seven-slice Hero deployed through verified backup/ff-only/collectstatic/restart gates. Desktop/mobile Hero browser QA, public Bridge/media, strict stored ACK for Windows Product #63 -> Site Product #15, canonical Variant 618 selector and intercepted no-write Cart POST all PASS. The one-Product prerequisite that blocked broader publishing is closed. Next: publish only a bounded small set of factually ready Products with the same strict ACK/public-media/cart verification, while continuing Phase50 finance/payment/admin work.
## 2026-09-14 - A2I + Bridge public-media combined Production gate

The A2I 3D Hero is already committed/pushed at `b1bbdee...`, while Production remains clean at A2H source `443d1b70...`. The pending ERR-49-125 Bridge public-media fix and A2I static assets must move together because the old Bridge-only runner forbids collectstatic. A new combined fail-closed runner is Local-tested: exact baseline/live target/ff-only guards, MySQL/readiness/empty-plan checks, verified source/env/static backup, collectstatic with hash equality, Passenger restart, authenticated Product #15/Hero public-media verification and live A2I static/Home markers. No migration or DB write is allowed. Next: commit/push -> GitHub-first deploy -> Production browser Hero + Product #63 selector/cart/strict ACK -> bounded bulk only after PASS.
## 2026-09-13 - A2G Bridge media hotfix deployment gate

A dedicated fail-closed Production runner is Local-tested for the ERR-49-125 public-media serializer fix. It requires exact clean Host baseline `443d1b70...`, live target equality and ff-only ancestry, forbids migration/dependency/settings drift, creates verified source/environment rollback evidence, performs no DB migration/write or collectstatic, restarts Passenger and verifies Product #15/Hero use only Product-owned public WebPs. Next: commit/push -> guarded Host deploy -> Product #63 selector/cart/strict ACK -> bounded multi-product publish.

## 2026-09-13 - A2G controlled Product acceptance: public Bridge media hotfix

Product #63 reached Production with valid Product-owned WebP gallery files, but the unified Bridge read contract still serialized ImportedPrintAsset working-media URLs. A narrow no-migration fix now maps imported image identity to Product-owned public gallery media and applies the same rule to Hero selected media. Local focused regression is green and the fix is on live GitHub at `d830a9af05d768f9b81568a0665a74f59e864a34`. Next: guarded no-migration Host promotion -> authenticated Bridge/public HTTP verification -> Product #63 guided cart + strict ACK. Bulk remains blocked until that acceptance passes.
## 2026-09-13 - Active gate: Phase50.A.2H Storefront Showcase Polish

A2G remains Production-verified at `d7cf71d...`; A2H is the Local-tested visual follow-up. It improves Hero product staging, selected-Variant price presentation and the first-visit theme chooser without changing commerce authority or introducing a migration. Local Django/no-drift, Node 8/8, Playwright responsive and real Home desktop/tablet/mobile gates PASS. Next: dedicated no-migration GitHub-first deploy and Production verification, then the already-required one-Product end-to-end publish acceptance before bulk.

## 2026-09-13 - Reverse management + A2G Production gate complete

Reverse Host management is E2E verified and active: authenticated Windows loopback `127.0.0.1:22024` reaches the Host-only bridge `127.0.0.1:22224`, with Host source restricted to `89.39.208.237/32`. Exact Production/Local/GitHub source at acceptance is `d7cf71dceca95e191a118336c7004683083278ee`. The repository read-only Production audit, MySQL identity, Store 0036-0042 + Website 0024 recorder state, empty migration plan, receiver readiness, public Bridge and A2G static HTTP gates all PASS.

Phase50.A.2G is now `PRODUCTION_VERIFIED`. Next is exactly one controlled Product Windows-to-Production acceptance with finalized SEO WebPs, strict ACK, canonical Product/Profile/Variant, public media/page and guided cart verification. Bulk Product publication remains blocked until that one Product passes. The tunnel changes transport only; development remains Local -> tests -> GitHub -> Host ff-only -> Production verify.

## 2026-09-13 - Operations gate: 3DPrintHub reverse Host management

Adopt the repository-published Asal reverse-management standard for this shared cPanel Host: loopback authenticated command bridge on Host `127.0.0.1:22224`, outbound Host SSH/443 to the verified Windows public endpoint, and Windows loopback operator port `22024`. Windows side is prepared and source-restricted for declared Host IP `89.39.208.237/32`; Repository operations implementation `180fe16c0e296156ef38ffc00a042c329318ff7c` is on live GitHub. Host onboarding/E2E identity proof is next. This is transport only; normal Local test -> GitHub -> Host ff-only deploy -> Production verify remains mandatory.
## 2026-09-12 - Active gate: Phase50.A.2G Publish-ready Media + Professional Order Wizard

A2F is Production verified at `7d0b3df...`. A2G closes the final pre-bulk Product-publication boundary: only current finalized SEO WebP files may enter a Product Batch, exact media bytes/names survive Windows-to-Host, identical re-import is idempotent, and changed media advances visual revision only once. The Storefront wizard is responsive across desktop/tablet/mobile with progress, guidance, keyboard/touch support and canonical Variant fallback.

Local gates pass: Catalog 10/10, Django 16/16, Node 8/8, Playwright responsive suite, compile/check/no-migration-drift/diff-check and A2G Host-runner syntax/no-migrate/exact-delta contract. Exact runtime `e76e555...` passed the canonical checksum-backed Windows gate and Catalog Center launched. Host source has since advanced to `a320a0d...`; public Home/Store/new JS/CSS are HTTP 200. Next: complete reverse-tunnel E2E + authenticated Host worktree/Bridge/readiness acceptance, then publish one controlled Product and verify Product/Profile/Variant/WebP/public page/strict ACK before bounded bulk.

## 2026-09-12 — Phase50.A.2F PRODUCTION VERIFIED

Status: `PRODUCTION_VERIFIED`.

Production deployment completed successfully from recovered baseline `e12fdaf281f7e08013e54c7cf936f8275127ab2b` to exact GitHub commit `7d0b3df03c3657106ebaf86d5f9123ba262495a5` using `scripts/host/phase50_a2f_storefront_production_deploy.sh`.

Verified Host evidence: MySQL `sfkilvrs_EmiAdmin_3dprinthub`; required Store 0036–0042 + Website 0024 migrations present; migration plan empty before and after promotion; publish-readiness ready=true with no blockers; verified source/.env/static backup at `/home/sfkilvrs/3dprinthub-deploy-backups/20260912-182234-phase50-a2f-storefront`; ff-only Git promotion; collectstatic; Passenger restart; Home/Store/Bridge health/readiness/new JS/new CSS all HTTP 200; final Host worktree clean.

Guided customer ordering is now live on Production: size → color → compatible material → print quality → canonical ProductVariant → server-authoritative price/stock/weight/time → cart. Native Variant select remains fallback.

Next exact acceptance: one controlled Product publish from Windows Catalog Center to the now-ready receiver, verify Product/Profile/Variant/images/public Store/strict ACK, then enable bounded multi-product publish. In parallel continue Phase50 finance/payment/admin work after this Product-publish acceptance.
- 2026-09-12 A2F deploy follow-up: fix/test ERR-49-115 root-document allowlist, push a new exact GitHub target, then retry the no-migration guarded Host deploy from unchanged `e12fdaf...` baseline.
## 2026-09-12 — Production recovery verified; 2F deployment is the active gate

Live Bridge/readiness evidence supersedes the older partial-0039 roadmap state: Production MySQL is ready, Store 0036–0042 and Website 0024 are applied, receiver schema/storage prerequisites pass with no blockers, and Production source is `e12fdaf...`. Do not rerun 53G.

Phase50.A.2F is Local-tested and GitHub-tested at `38458ce...`; next is the repository-owned no-migration deploy gate. The deployment must start from exact clean Host baseline `e12fdaf...`, fetch the live branch explicitly to `FETCH_HEAD`, make verified source/env/static backups, prove no migration/requirements/settings delta, ff-only promote, collectstatic/restart and verify public Store + Bridge + new guided JS/CSS. After Production verification, continue Phase50 commerce/finance work.

## 2026-09-12 — Active Local gate: Phase50.A.2F Guided Storefront Configurator

Phase50 customer ordering now advances from the internal Profile Matrix toward a four-step guided Storefront flow: size → color → compatible material → print quality. Canonical ProductVariant, server price, stock, weight/time and native fallback remain authoritative. Local Node/Django/Playwright gates pass and no migration is introduced.

Immediate sequence: commit/push exact Local delta; run canonical Windows Catalog Center Local gate on the clean GitHub HEAD; re-audit actual Host/partial MySQL state; complete 3I.53G recovery before any normal Production deployment. Finance/ZarinPal/Torob work remains after the current commerce/receiver safety gates.
## 2026-09-02 — Phase49.3I.53G recover partial MySQL migration 0039

Status: `IMPLEMENTED + REAL MYSQL PROBE PASS / HOST PARTIAL-STATE RECOVERY NEXT`.

Production source is `5f6c13ab...`. Website 0024 and Store 0037/0038 are applied. Store 0039 stopped on duplicate `ProductVariant.support_weight_grams`; 0040–0042 remain pending.

Root cause is confirmed in Repository history: 0033 already creates ProductVariant support weight; 0039 incorrectly attempted a second AddField. 0039 is corrected to AlterField for that existing ProductVariant column and idempotent AddFieldIfMissing for the truly new columns.

Recovery is encoded in `scripts/host/phase49_3i53_partial_0039_resume.sh`: exact recorder/schema forensics → reverify old rollback sets → fresh backup of current partial DB → ff-only source fix → exact 0039–0042 plan → migrate → readiness → static/restart/public verification.

Evidence: Variant/Profile `33664796042` PASS; Product Admin + real MySQL focused recovery probe `33666085743` PASS; Single Active AI `33666085841` PASS; tested recovery code `66e940e6e659f86e3783d78d091b3ff00acbf5aa`.

Next: run 53G recovery on Host. If physical partial state differs from the observed failure boundary, stop and inspect; no fake migration.

## 2026-09-02 — Phase49.3I.53F post-merge dependency/startup recovery

Status: `IMPLEMENTED + CI PASS / PRODUCTION RESUME NEXT`.

Production source is already at `b372586a...`, but DB remains unchanged because the deploy stopped at post-merge Django startup on missing `httpx==0.28.1`.

Recovery now:
- makes Site AI provider/content transport imports lazy;
- preserves mature AIProviderClient patchability;
- proves Django bootstrap does not require httpx;
- adds target dependency install/verify to normal deployment;
- adds a dedicated post-merge resume runner that reuses/re-verifies the valid rollback backup, then installs exact dependency, takes a fresh DB backup, verifies the exact migration plan and completes migration/static/restart/readiness.

Evidence: `ccd1b98997a8dd0c8389ccbe2b6c78b83dd7f176`; Product Admin `33663316332` PASS; Single Active AI `33663316324` PASS.

Next: execute post-merge resume from Host HEAD `b372586a...`; do not rerun the original baseline deploy runner.

## 2026-09-02 — Phase49.3I.53E backup helper import-boundary fix

Status: `IMPLEMENTED + CI PASS / PRODUCTION DEPLOY RETRY NEXT`.

Second deploy attempt stopped safely before source promotion because the extracted backup helper could not import `config` from outside the repository. The helper now receives and validates the exact Production project root and prepends it to Python import paths before Django setup.

Production remains on `198fa8e41ea4f4d87eb287ba69c91076acc78d62`.

Evidence: `2016b84ee1b053e792ceb44ede516b3d7a2dea7e`; Product Admin CI `33661199115` PASS; Single Active AI `33661199159` PASS.

Next: fresh timestamped backup and deploy retry against the current live GitHub target.

## 2026-09-02 — Phase49.3I.53D verified MySQL backup streaming fix

Status: `IMPLEMENTED + CI PASS / PRODUCTION DEPLOY RETRY NEXT`.

The first audited deploy stopped safely before source promotion because the MySQL file had a `.gz` suffix but raw mysqldump contents. The backup boundary has been corrected with a repository helper that pipes mysqldump output through the actual gzip encoder and verifies gzip magic/header before the existing `gzip -t` + SHA256 gate.

Production remains at `198fa8e41ea4f4d87eb287ba69c91076acc78d62`; no migration or restart occurred.

Final fix `3b6254bf7700bb26b4af63d21e31e56e7700877c`; Product Admin/backup CI `33659707983` PASS; Single Active AI `33659707957` PASS.

Next: fresh timestamped backup + controlled deploy retry. Do not reuse the invalid 20260902-203857 MySQL artifact.

## 2026-09-02 — Phase49.3I.53C audited Production receiver deployment

Status: `DEPLOY RUNNER READY + CI PASS / PRODUCTION EXECUTION NEXT`.

Host audit proved the exact Production baseline and pending receiver migration chain. A repository-owned deployment runner now enforces verified backups, exact migration-file/plan gates, ff-only promotion, migration, collectstatic, Passenger restart and authenticated receiver/public HTTP verification.

Current Host DB state: Store 0036 + Website 0023 applied; Store 0037–0042 + Website 0024 pending. Active Material/PrintQuality prerequisites and storage/token/disk/backup tooling are ready.

Evidence: read-only Host audit PASS from owner output; deploy runner `5c5f087ae26e78c106984cf3c92e9b322537f203`; Product Admin/audit CI `33658713537` PASS; Single Active AI `33658713594` PASS.

Next: execute deploy runner from GitHub. After receiver PASS, publish exactly one controlled Product from Catalog Center and verify site Product/image/ACK before bulk enablement.

## 2026-09-02 — Phase49.3I.53 Site publish receiver + Host deployment gate

Status: `IMPLEMENTED + SITE/WINDOWS CI PASS / HOST READ-ONLY AUDIT NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- added authenticated receiver-readiness endpoint for Desktop Product publish;
- checks required Store/Website migration state, schema, token presence, pending/media storage and Product-import prerequisites;
- Desktop publish fails closed before FTP when the live Site receiver is not ready;
- Bridge health and publish readiness are separate operator states;
- old Site without the new endpoint is shown as Bridge-connected but publish-blocked;
- added repository-owned Production read-only audit with no source/DB/runtime mutation;
- reviewed the pending Production migration chain 0036..0042 + website.0024; no new 3I.53 migration.

Evidence: Site `33652584032` PASS; Variant/Profile `33652583964` PASS; Host-audit contract `33652996666` PASS; final Qt `33653229142` PASS; final Single Active AI `33653229219` PASS; final Portable `33653229400` PASS with 235 regressions; artifact `9855771656`; EXE SHA256 `a6bebd3c10a56aac1c65a58d5ffb1029382e98c7b0782a4b034a315e60c2f1ed`.

Next: read-only Production audit, then fresh verified backups, then controlled ff-only deploy/migration/collectstatic/restart/receiver+Product verification. Production remains untouched until audit evidence is reviewed.

## 2026-09-02 — Phase49.3I.52G adaptive Product recovery

Status: `IMPLEMENTED + WINDOWS QT/PARITY PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- discovery success is separate from full Product data/image success;
- redacted per-method acquisition tracing + Qt log-folder access;
- factual Product quality gates for meaningful title/data and real local image evidence;
- ordered failover across distinct mature receive methods;
- successful method becomes preferred for following Products;
- all-method exhaustion or invalid Product identity stops the batch and leaves later rows untouched;
- partial-success batches with a later circuit break are reported failed;
- permanent Crawl bulk recovery opts into adaptive failover while preserving mature safe merge behavior.

Evidence: runtime `bf1fafdb38233a23e13a5715ffac72f772412005`; Qt `33644903042` PASS; dedicated suite 27 PASS; Single Active AI `33644902970` PASS; Portable `33644902962` PASS; 235 portable regressions; artifact `9852476786`; SHA256 `f3e0bce9e5d3b40317b5fd37cff8a5fc6ff1d5a2cef6f5b1bf84dc6f6699c310`.

Next: owner Local 2–5 Product real-source QA and log inspection if a live failure remains. Production stays blocked.

## 2026-09-02 — Phase49.3I.52F bulk incomplete Product recovery

Status: `IMPLEMENTED + WINDOWS QT/PARITY PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- restored the mature previous-version bulk refetch intent inside Qt permanent Crawl inventory;
- `انتخاب ناقص‌ها` selects loaded rows missing Product/data/image evidence;
- image target selector supports 5/10/20;
- `بازیابی دیتا + عکس` reuses complete local evidence first and force-refetches only incomplete Products;
- safe refetch preserves operator Persian content, pricing, approval and publish decisions;
- orphan collected-ledger identities can be explicitly rebuilt from their Product URL;
- URL slug gives a readable temporary Product identity before full receive;
- queue actions are split across two rows and `بازگردانی به صف` is distinct from data recovery.

Evidence: runtime `cf73f841418aac2eec1b78e0dbd682ceb2d3fef5`; Qt `33637452385` PASS; Single Active AI `33637452588` PASS; Portable `33637452243` PASS; 227 release regressions; artifact `9849484898`; SHA256 `f0150359fd36c7ead84599ccd0b799797ed48e85e4c6eac1d191abc3f0315a64`.

Next: owner Local sync/gate, then select incomplete permanent Crawl rows and recover 5/10 images in one batch. Production remains blocked.

## 2026-09-02 — Phase49.3I.52E Crawl preview + historical refetch image parity

Status: `IMPLEMENTED + WINDOWS QT/PARITY PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- include mature `<id>_refresh_latest`, `<id>_refetch_*`, and `<id>_bulk_refetch_*` image folders in read-only Crawl image resolution;
- preserve exact Product/local_dir authority and do not move media;
- recover MakerWorld lazy listing thumbnails from srcset, picture source, data-src/data-original/data-lazy-src and CSS background-image;
- allow same Search rerun to backfill candidate Preview without duplicating Crawl identity;
- keep local image counts factual: only real local files produce `N عکس دارد`;
- expose `Phase49.3I.52E` in Qt shell.

Evidence: runtime `016e84ab98d2e5577633833cbc87cb96824dbbf0`; Qt `33632062812` PASS; Single Active AI `33632062877` PASS; Portable `33632062880` PASS; 223 portable regressions; artifact `9847317893`; SHA256 `f9bcfc0770a38b0c8eabc9f2deab7c05b2c4d8b577fd25eb540ea9b65f7dc970`.

Next: owner Local sync/gate, then permanent inventory + same-search Preview backfill foreground QA. Production remains blocked.

## 2026-09-02 — Phase49.3I.52D legacy image-path parity + numeric control repair

Status: `IMPLEMENTED + WINDOWS QT/PARITY PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- verified the mature Catalog download layout from the retained Tk runtime instead of inventing a new path;
- canonical downloaded images remain under `D:\projects\3dprinthub-catalog-manager\collected\<source>\<external_id>\images`;
- Qt Crawl inventory now reads that mature folder directly even when an old Crawl row is not yet linked to a Product id;
- finalized `seo_images` are preferred before original `images`;
- legacy source-code casing differences no longer hide matching Product rows;
- actual local image count is shown as `N عکس دارد` for unlinked candidates too;
- live single-candidate review exposes real downloaded files from the mature collected tree;
- old retained `D:\projects\3dprinthub_catalog_center\collected` is a read-only secondary compatibility fallback only;
- Product/price/SEO/publish state is not mutated by this image lookup;
- Crawl `requested` and per-Product image-count spinboxes are LTR, centered, width-bounded and padded to prevent Windows RTL arrow/text overlap;
- control grid spacing is explicit.

Evidence:
- exact runtime `a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`;
- Qt `33628825851` PASS;
- dedicated 3I.52C/52D 13-test suite PASS;
- Single Active AI `33628825772` PASS;
- Windows Portable `33628825715` PASS with 221 release regressions;
- artifact `9846044486`;
- EXE SHA256 `c08aa1e9d12926203cb59c580aab6c606c2b0e259ad83df37aa3b3abec86c22a`;
- rollback `backup/pre-phase49-3i52d-legacy-image-path-layout-20260902` → `28b51d2f95b272d3bf6311fb02f55a7a4fa808e4`.

Immediate next:
1. owner Local clean ff-only sync;
2. canonical Local gate + foreground Qt launch;
3. verify the exact owner screenshot area now displays mature downloaded images/counts;
4. verify the 100/5 spinboxes are visually separated from arrow controls;
5. if any one external id still misses, inspect that exact DB/local_dir/collected identity read-only before any further change;
6. Production stays blocked.

## 2026-09-02 — Phase49.3I.52C Crawl visual review + bulk transfer recovery

Status: `IMPLEMENTED + WINDOWS QT/PARITY PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- Preview-first Product cards in the current Crawl Search workspace;
- stable candidate thumbnail reuse and visible image-count state;
- per-Product image progress during full receive;
- selected collected Product local image review strip with real local files and explicit counts;
- compact receive/bulk action labels with full tooltips;
- Qt shell phase identity updated from stale 3I.48 to current 3I.52C;
- new Search clears prior live Search cards;
- explicit multi-select/select-all/clear/bulk add/reject in current Search and persistent Crawl inventory;
- successful bulk transfer navigates to Products and preserves existing collected identity;
- safe Product source-data/more-images recovery that preserves operator/business-owned fields;
- shorter task-oriented Crawl bulk actions and explicit selected-count feedback;
- dedicated 3I.52C regressions;
- Portable CI dependency correction after ERR-49-097.

Evidence:
- final runtime/CI checkpoint `f43c7aa464948832ba349543f94c94498490ab25`;
- Qt `33625988684` PASS;
- Single Active AI `33625988674` PASS;
- Windows Portable `33625988663` PASS, 218 release regressions;
- artifact id `9844889166`, EXE SHA256 `cd54431bd29bad76990c17eb818671e3f32c4d53a244cdc07132f5d93a532f4b`;
- pre-phase rollback `backup/pre-phase49-3i52c-crawl-review-recovery-20260902` → `dfc883cc6ac68c49c589c0d5a6007d50a9a4719c`.

Immediate next:
1. owner clean ff-only Local pull;
2. canonical `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` / runner `49.3I.52.2` with exact final GitHub head and `-LaunchApp`;
3. foreground QA with one bounded MakerWorld Search: Preview image/title, 3/5→5/5 progress, image-count labels, multi-select transfer and Products navigation;
4. verify persistent Crawl inventory thumbnails/multi-select;
5. verify Product `دریافت داده و عکس بیشتر از لینک محصول` without operator price/content/publish clobber;
6. only after owner acceptance start the normal Host read-only audit/backups. Production remains blocked.

## 2026-09-02 — Phase49.3I.52 Site fallback authoring + Shared AI + bidirectional Product sync

Status: `IMPLEMENTED + WINDOWS QT CI PASS + SITE/ADMIN CI PASS + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- canonical Site Product authoring when Windows Catalog Center is unavailable;
- same Product/Profile/Variant pricing authority on Site and Desktop;
- root `ai/` shared policy/playbook with environment-only Host secrets, exact-model Product safety, Persian Structured probe, verified-free-first and bounded low-cost fallback;
- Site AI Preview → explicit Apply, limited to Product content/SEO;
- Bridge source identity + category + pricing/Profile payload parity and bounded Product pagination;
- explicit Windows `دریافت تغییرات سایت` Product pull;
- Site-only non-publishable Local mirrors;
- dirty-Local/newer-Site conflict protection;
- pre-publish Site revision verification that fails closed on mismatch or Bridge verification failure;
- mature Batch/FTP/Bridge/public verification path retained after the guard;
- owner Local gate upgraded to `49.3I.52.1`.

Evidence:
- tested source `6d19bed7659b9ca4cd54ff1ffd1323ec423bea6a`;
- Qt full parity `33619876564` PASS;
- Windows Portable `33619876411` PASS;
- Single Active AI `33619876317` PASS;
- Product Admin/Bridge/migration `33619558467` PASS on runtime-equivalent `d6450ca2...`;
- Variant/Profile Matrix `33619558562` PASS;
- rollback `backup/pre-phase49-3i52b-bidirectional-site-sync-20260902` → `48290db4...`.

Immediate next:
1. owner Local 3I.52 checksum-backed gate + foreground QA;
2. if PASS, read-only Host audit of actual root/HEAD/worktree/Python/Django/MySQL/migrations/disk/backup tools;
3. fresh source + environment + MySQL backups with non-empty/checksum verification;
4. deploy only the owner-approved GitHub commit;
5. apply only the migration plan proven by the live Host audit;
6. Production verify Admin, Bridge, Product page, pricing/Profile and AI environment boundary.

Production remains blocked until Local acceptance and Host audit.

## 2026-09-02 — Phase49.3I.51 Windows + Site finalization

Status: `IMPLEMENTED + WINDOWS CI PASS + SITE CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- final Product image/source-link/Crawl Source-detection/live-result parity;
- explicit source-missing default Profile with owner fallback production facts;
- PLA/PETG-family fallback Filament matching;
- four-part Filament registry workspace with managed Material/Brand/Color identities;
- optional descriptions and Material reference price/kg;
- registry rename propagation/collision protection;
- selected and full Site Filament reconciliation over the mature authenticated Bridge, including inactive offers;
- persistent Site FilamentBrand + Material/Filament descriptions;
- task-focused Django Admin parity while preserving Material production rates;
- additive Django migration candidates `website.0024` and `store.0042`;
- canonical owner gate upgraded to `49.3I.51.1`.

Evidence:
- Windows Qt `33611776817` PASS;
- Windows Portable `33611776806` PASS;
- Single Active AI `33611776891` PASS;
- final Site/Admin/Bridge `33611936196` PASS on `8f01ea264dea2771cf1eb2f592be794d0dc95bbf`;
- final Single Active AI `33611936216` PASS;
- rollback branch verified identical to pre-phase `191e8ef83f9a804805dda4cdd3df66b8224264d6`.

Immediate next:
1. owner Local 3I.51 gate + foreground QA;
2. if PASS, read-only Host audit of root/HEAD/worktree/Python/Django/MySQL/migration state/disk/backup tools;
3. fresh source + environment + MySQL backup with checksum/non-empty verification;
4. deploy only the owner-approved GitHub commit;
5. apply only the verified migration chain;
6. Production runtime/Admin/Bridge/Product verification;
7. then continue visual/accessibility/typography polish and remaining stability work.

Production remains blocked until Local acceptance and Host audit.

## 2026-09-02 — Phase49.3I.49 site publish + Slider/Admin parity

Status: `IMPLEMENTED + WINDOWS CI PASS + ADMIN CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Completed:
- explicit Product multi-select ready-for-publish gate;
- selected-ready-only bulk publish;
- mature Batch8.5/FTP/Bridge/public-HTTP verification retained;
- successful publish automatically enters the existing Published lifecycle workspace;
- failed/skipped Products remain outside Published with diagnostics;
- full existing Slider composition/SEO/motion/timing fields round-trip Desktop ↔ Site;
- HomepageHeroSlide and ProductCatalogProfile Admin organized by operator task, with sync diagnostics collapsed;
- Local gate expanded through 3I.49.

Evidence:
- exact final Windows Qt CI `33596830380` PASS on `f9f89643de883ff549a9c0089235e43f061c5d4d`;
- exact final Single Active AI/no-migration CI `33596830268` PASS;
- Admin/Bridge CI `33596562467` PASS on `16cf7cfaf6be3e8594435e3489cb0615624fcb00`;
- the only later delta from `16cf7c...` to `f9f896...` is the repository-owned Local gate.

Owner acceptance next:
1. clean ff-only pull on `D:\projects\3DPrintHub`;
2. checksum-backed Local gate + foreground launch;
3. verify multi-select Ready state, blocked-Gate explanation and Published workspace transition;
4. verify Slider controls are present in Qt and, after a later approved site deploy, in Django Admin;
5. no Production publish/deploy until explicit owner acceptance and the normal Host audit/backup sequence.

No new Django migration or secret-store contract is introduced by 3I.49.

# ROADMAP

## 2026-09-01 — Phase49.3I.47 owner rerun + professional commerce design-system track

Status: `PS5.1 GATE FIXED + EXACT WINDOWS CI PASS / OWNER LOCAL RERUN NEXT / PRODUCTION NOT DEPLOYED`.

Immediate accepted source checkpoint:
- `36a710953276aae99fa668f477ad5569f8dc23ba`;
- runner `49.3I.47.2`;
- `33511403943` Qt6 Full Parity Windows PASS;
- `33511403901` Single Active AI PASS;
- explicit Windows PowerShell 5.1 ASCII/parser guard PASS.

Owner acceptance still required:
- lifecycle Product tabs and local thumbnail fallback;
- sequential multi-select full-content AI;
- every image final SEO metadata + numbered WebP identity;
- Acquisition workspaces with gallery/details views;
- Profile/Pricing full-height tabs.

Professional commerce architecture is now registered in:
`docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`.

Source-guided next design slices after owner acceptance:
1. Persian typography/font-runtime and packaging audit; solve the Qt/system-font experience without committing licensed font binaries;
2. shared visual tokens/components and accessibility states for Catalog Center;
3. Admin design-system consolidation;
4. Storefront IA for discovery → technical fit → price/quote → trust → variant/custom order → CTA;
5. Product-detail technical/trust hierarchy and responsive intermediate-width QA;
6. performance-safe optional 3D preview only where it materially improves product evaluation;
7. SEO/accessibility/performance regression gates;
8. remaining Catalog stability work: worker/read connection discipline, serialized/batched writes, bulk discovery persistence, slow-query/health auditing and resume/soak testing.

Guardrails:
- Django remains authoritative; book examples do not imply framework migration;
- no visual phase may change pricing/business authority implicitly;
- critical SEO/Product text remains server-rendered/crawlable;
- no Production deployment before owner Local approval and the normal Host read-only audit/backup/deploy chain.


Updated: 2026-09-01

## Current Windows/Desktop track — Phase49.3I.47

Status: `IMPLEMENTED + WINDOWS CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Current code checkpoint: `9984e3bb9ab5ff293ad275ecbe86dba3a96db4b1`.
Canonical phase: `docs/phases/PHASE49_3I47_QT_WORKSPACE_IMAGE_BULK_AI_SITE_IA.md`.
Rollback: `backup/pre-phase49-3i47-owner-workspace-20260901` → `ecfd9260c168140757781bb672eb57c77bcc4ee3`.

### Completed in 49.3I.46
- Product Gallery bounded SQL paging: initial 50 + incremental fetch.
- Product Table/Detail bounded SQL paging: initial 20 + incremental fetch.
- Crawl inventory bounded paging: initial 100 + incremental fetch.
- lightweight Product list projection, SQL-backed search/sort/filter and planner indexes.
- mature pre-Qt acquisition methods restored through headless Core/runtime.

### Completed in 49.3I.47
- Products reorganized into active, sent/published, archived and rejected/deleted lifecycle workspaces.
- legacy/local Product thumbnail fallback for old records without modern URL mapping.
- Product cards expose description excerpt + image count.
- sequential multi-select `AI تکمیل همه موارد` through one shared AICore and shared single-Product finalization path.
- every selected Product image receives consistent SEO metadata and unique numbered WebP filenames (`-01`, `-02`, `-03`, ...).
- Add Product/Crawl split into focused inventory/receive/history workspaces.
- Crawl inventory gains Windows-like gallery/image and details/table views with Product preview facts.
- Profile/Pricing split into three full-height task tabs with production/filament rows no longer clipped by nested scrolling.
- Django Admin adopts shared accessible task tabs for Product sales/source/SEO, pricing, material/color rates, site settings and quotes.
- Storefront Product information adopts progressive accessible tabs while preserving existing Variant/Profile/pricing authority.

### Verification
Qt/Desktop on `9984e3bb9ab5ff293ad275ecbe86dba3a96db4b1`:
- `33506242569` — `qt6-full-parity-windows` — PASS.
- `33506242669` — `phase49-3i17` — PASS.

Admin on `ef215ba09044cd421302f9057bf3c1565b99ef1e`:
- `33505851712` — `product-admin-workspace` — PASS.
- `33505851749` — `phase49-3i17` — PASS.

Storefront on `f4beec484f060063d00de4a5753a135a020cfea1`:
- `33506122579` — `phase50-variant2-gallery` — PASS.
- `33506122534` — `phase49-3i17` — PASS.

## Immediate acceptance gate
1. Owner clean ff-only pull on `D:\projects\3DPrintHub` to the final docs HEAD.
2. Run repository-owned `RUN_PHASE49_3I42C_LOCAL_GATE.ps1 -ExpectedHead <final-head> -LaunchApp`; runner version is `49.3I.47.1` and backs up/checksums the real Catalog SQLite before QA.
3. Verify four Product lifecycle tabs, old thumbnails, card description/image count and sequential Bulk AI on disposable Products.
4. Verify one disposable Product with at least three images produces consistent SEO metadata and distinct numbered SEO files for every image.
5. Verify Add Product/Crawl three workspaces plus Gallery/Details inventory views and bounded scroll continuation.
6. Verify Profile/Pricing three full-height tabs and all production/filament rows.
7. Record owner Local foreground evidence.
8. Do not deploy Production from this gate.

## Next engineering slice after owner acceptance
- remaining Catalog stability work: worker/read connection discipline, serialized/batched writes, bulk discovery persistence, query auditor/slow-query health and resume/soak testing;
- Phase42D visual/accessibility polish based on real owner QA;
- owner File Library constituent design books have now been reviewed directly; apply grounded refinements through `docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`;
- only later evaluate 42E default-launcher/package cutover.

## Web / Admin track
Current Admin/Storefront information architecture is implemented and CI-tested but not Production-deployed. Any later Host work must start with read-only verification of root/branch/HEAD/worktree/live SHA/Python/Django/MySQL/migration state, followed by exact migration plan, fresh backups/checksums and deploy only from the owner-approved GitHub commit.

Last verified Production application commit remains `c283864290f9c989a9fcdf24ee8eef519560e917`.
Last verified Production migration evidence remains only `store.0034` and `store.0035`; no later migration is assumed applied.

Historical roadmap checkpoints remain available in Git history and dedicated `docs/phases/` documents.

## 2026-09-14 - Phase50.A.2I Slicebox-inspired 3D Hero

Status: `LOCAL_TESTED / GITHUB PROMOTION NEXT`. The existing managed Django Hero now has an optional dependency-free seven-slice 3D transition inspired by Codrops Slicebox. Existing SSR content, Product links, timing, arrows, dots, keyboard/swipe and mobile/reduced-motion fallback remain authoritative. Focused Hero/Public-Media regression 30/30 PASS and real Playwright desktop/mobile QA PASS. No migration, dependency or commerce-authority change. Next: commit/push the reviewed A2I delta, then combine it with the already-tested A2G Bridge public-media fix for guarded Production deployment and Product #63 final cart/ACK acceptance.

## 2026-09-14 - Manual publication simplification checkpoint
- [x] Give every active Local Filament one 1000 g roll of stock.
- [x] Remove zero purchase/sale/service pricing from active Local Filaments using owner overrides + existing Material reference authority.
- [x] Ensure every Local Product has a canonical Sales Profile.
- [x] Preselect every unique active Filament identity in every Product Profile.
- [x] Preserve existing factual Profile rows; use fallback production facts only where Profile/production data was absent.
- [x] Mark previously uploaded Products for same-identity republish instead of duplicate publication.
- [x] Focused Filament/Profile tests 34/34 + Qt verification PASS; relaunch Windows Catalog Center.
- [ ] Owner manually adjusts Product dimensions/finalizes required stages and publishes selected Products from Windows.
- [ ] Continue the separate Store Reset feature before claiming the Production Store is empty; do not conflate that pending source work with this Local data policy.

## 2026-09-23 - Phase50.A2R Product motion media release
- [x] Windows Catalog/Product video acquisition and social manifest tested and GitHub-updated through `03808add...`.
- [x] Verify real Product #536 motion media in canonical Catalog SQLite.
- [x] Audit actual Production Host/HEAD/worktree/runtime through dedicated 3DPrintHub router.
- [x] Build selective Server release from exact Production SHA `e03bdd2b...`; do not merge divergent Windows WIP wholesale.
- [x] Server focused/related Local release regression 12/12 + check/no-drift/compile/diff-check PASS.
- [x] Add quota-aware guarded no-migration deploy runner with scoped runtime/env + full MySQL rollback evidence.
- [ ] Commit/push release candidate and prove Local=Remote.
- [ ] Guarded GitHub-first Production deploy + public/readiness verification.
- [ ] Same-identity Product #536 republish with public Product video HTTP verification and image/variant/pricing parity preserved.
- [ ] Duplicate-safe Instagram Feed/Story acceptance only after Site receipt and only if current revision has no existing social receipt.

## 2026-10-08 — Phase50.A2T Google Search release

Status: `PRODUCTION VERIFIED / CRAWL ENABLED / SEARCH CONSOLE SUBMISSION NEXT`.

- [x] Verify current Host baseline, clean worktree, MySQL identity and empty migration plan.
- [x] Harden robots output and preserve private/transactional disallows.
- [x] Add Home to current root sitemap and keep retired catalog routes out.
- [x] Add Store Product image sitemap without private model-file leakage.
- [x] Make global crawl toggle also control rendered public meta robots.
- [x] Canonicalize/noindex Store query/filter/sort duplicates.
- [x] Harden ProductGroup/Product variant schema and direct variant preselection.
- [x] Remove zero-price Offers, unknown-as-free shipping, unverified return-policy markup and obsolete SearchAction.
- [x] Pass focused/current related Local release gates.
- [x] Commit/push exact GitHub release and prove Local=Remote.
- [x] Create verified source/environment/MySQL rollback and deploy ff-only from GitHub.
- [x] Create second verified rollback immediately before enabling public crawling.
- [x] Enable `SEOSettings.allow_search_indexing` on Production.
- [x] Verify Production robots/sitemaps/canonicals/meta robots/Product JSON-LD/direct variant behavior.
- [ ] Verify/connect Google Search Console property ownership.
- [ ] Submit `/sitemap.xml` and optionally `/sitemap-images.xml` in Search Console.
- [ ] URL Inspection: Home, Store, representative Product and direct variant.
- [ ] Record indexing/merchant enhancement findings; fix only evidence-backed issues.


### 2026-10-08 — A2T external Google ownership gate
- [x] Reverify clean release checkout, GitHub equality and healthy dedicated Host tunnel.
- [x] Reverify Production runtime HEAD/worktree after crawl enable.
- [x] Check public HTML meta verification evidence.
- [x] Query both authoritative DNS servers for Search Console TXT ownership evidence.
- [x] Check verified public document root for Google HTML ownership file.
- [ ] Connect/verify authenticated Search Console property for `3dprinthub.ir` or its approved URL-prefix property.
- [ ] Submit `/sitemap.xml`; submit image sitemap separately only if useful after property access.
- [ ] URL Inspection for Home, Store, representative Product and direct Variant URL.
- [ ] Record Page Indexing / Product enhancement findings and create only evidence-backed fixes.


### 2026-10-08 — A2T auth-boundary verification
- [x] Recheck whether existing Production Google OAuth credentials can authorize Search Console.
- [x] Confirm existing OAuth is Django-allauth sign-in only with `profile` + `email` scopes.
- [x] Confirm no Search Console-specific credential/session is available in the verified project execution context.
- [ ] Obtain authenticated Search Console property access/ownership.
- [ ] Only then submit sitemap and run URL Inspection; do not start a successor phase while this predecessor gate remains unfinished.

### 2026-10-08 — REQ-50-039 Product rich-result follow-up
- [x] Reproduce owner-reported six Product snippets errors from Search Console evidence.
- [x] Read-only verify all six current ProductGroup, Variant Offer price and canonical URL representations.
- [x] Align variant-family Schema with Google's documented ProductGroup/hasVariant model and avoid fabricated values.
- [x] Local focused + storefront/Search Console regression 41/41 PASS; no migration drift.
- [ ] Promote exact reviewed SHA to GitHub release and deploy with rollback from dedicated 3DPrintHub tunnel.
- [ ] Verify public JSON-LD for all six URL paths and cache/bot-visible behavior.
- [ ] Request re-crawl/Validate Fix in owner's authenticated Google Search Console; only Google can close the external enhancement status.

### REQ-50-039 closure — 2026-10-08
- [x] 41/41 Local regression gates, syntax and no-migration-drift checks.
- [x] Exact SHA commit/push; audited documentation delta; verified 3DPrintHub-only tunnel.
- [x] Source and MySQL checksum-verified pre-deploy rollback.
- [x] GitHub-only exact SHA Production deploy `8e9f395b93f6a31802b951a71fcabbc8171985af`; clean Host.
- [x] Public smoke all six affected Products with individual nonzero variant Offers, no invalid ProductGroup AggregateOffer; independently rechecked 6/6.
- [ ] Owner's authenticated Search Console URL Inspection/Rich Results live test and `Validate Fix`, then Google re-crawl confirmation.
- [ ] Increase 2,000MB cPanel account quota or undertake separately authorized retention-aware cleanup; quota report remains ~98%.


## REQ-50-040 — Google default product Offer parity (2026-10-09)
Status: LOCAL_IMPLEMENTED / RELEASE_GATE_PENDING.
- Deterministic first orderable filament -> sales/print profile -> color, not lowest price; public price comes from the existing variant calculator.
- Base Product page price and ProductGroup Variant Offer share the same amount, correct Toman/IRR units; user selected variants override the default.
- Relevant local regressions, exact GitHub release, rollback + Production SEO verification required before PRODUCTION_VERIFIED.
- cPanel storage quota requires read-only available-space and integrity-checked backup gate before source promotion; do not delete retained backup/customer data.

REQ-50-040 CLOSEOUT 2026-10-09: PRODUCTION_VERIFIED at runtime SHA 2b567c9485ec5b2950d2c2644eb8d19ab425fdea, 41/41 regression PASS and six/six independent public Offer parity smoke PASS. Only Search Console external revalidation pending; ongoing Host quota risk ~99%.

### REQ-50-041 — Homepage Hero invalid Product snippet closure
Status: LOCAL_IMPLEMENTED / RELEASE_GATE_PENDING.
Root cause: six homepage Slicebox promotional HTML cards advertised incomplete Product microdata; previous Store ProductGroup/Offer fix did not cover the homepage.
Preserve 3D slider and active slide membership/media/SEO/copy/links and real Store commerce. Patch only Hero microdata markers and obsolete SSR regression; assert Homepage zero Product rich-result items while each of six Store pages keeps valid JSON-LD priced Offers.
Required: focused/full related local tests, checks/no migration drift, commit/push GitHub exact SHA, cPanel account quota (> safe scoped backup reserve), fresh checksum-verified scoped source/env/full MySQL rollback, exact-SHA Host deploy and public six-link/six-Offer smoke. Search Console Live Test/Validate Fix is external final acceptance.

REQ-50-041 CLOSEOUT 2026-10-09: **PRODUCTION_VERIFIED**, exact runtime `c4cf19504081b8ccc9ed9cbeed392d44745a24ba`; root homepage Hero six incomplete Product scopes removed; 53/53 Local Hero/Store regressions PASS, public Homepage 0 Product microdata and all 6 Store ProductGroup links live PASS. Source/env/full DB scoped rollback checksums verified; ERR-50-048 transient immediate Passenger response handled with independent post-stabilization read-only smoke (no redeploy). Outstanding external owner Search Console Live Test/Validate Fix. Host 1994/2000 MB quota remains urgent.

## 2026-10-09 — Phase50.A2U SEO technical audit and category quality
Status: LOCAL_TESTED / GITHUB_RELEASE_NEXT / PRODUCTION_BLOCKED_BY_4_MB_CPANEl_HEADROOM. Full plan and live audit in docs/phases/PHASE50_A2U_SEO_CATEGORY_INDEXABILITY_AUDIT.md.
- [x] Read root AGENTS and full relevant current docs / prior errors, verify local/release and Host.
- [x] Crawl all 89 sitemap URLs; 89/89 HTTP 200; identify 26 empty categories, 25 missing meta descriptions, 8 duplicate snippets, 42 missing OG images and Home Twitter gap.
- [x] Apply unique Category meta/OG fallback without changing editorial DB fields.
- [x] Keep empty category URLs accessible but noindex, and remove empty categories from sitemap, automatically restore with real public Product.
- [x] PASS focused 29/29 and broad 62/62 Django regressions, compile, check, zero migration drift and diff.
- [ ] Commit/push exact isolated tested code/docs to GitHub.
- [ ] Raise cPanel quota / verify fresh full MySQL backup reserve before any Host deploy (current 1996/2000 MB).
- [ ] Exact-GitHub SHA guarded deploy then independent full live crawl and Search Console URL Inspection.
- [ ] Get Search Console Performance/Page Indexing data and measured Lighthouse/CrUX CWV for real SEO competitiveness, not invented scores.
- [ ] Select genuine share images for 42 pages, product editorial/content review.
Parallel earlier Phase50.A2R Video/Site/Instagram acceptance remains pending as documented; do not post duplicate Feed/Story or republish a Product without exact Site receipt and approval gates.

A2U GITHUB_UPDATED checkpoint 2026-10-09: tested exact source SHA `6751ab85350683e080bfd54b19cb7d4224d72d55` pushed to GitHub release branch (Local=GitHub, clean), 62/62 regression PASS. Production unchanged at c4cf1950 because official account quota 1996/2000 MB; no database/source rollback capacity for a safe Host deploy. Update prior unchecked GitHub task to PASS by this later closure checkpoint; remaining blocked gate is Host capacity and fresh protected rollback, then SEO live re-crawl/owner Search Console. Do not delete protected backups.

Phase50.A2U owner-approved quota recovery checkpoint 2026-10-09: four verified identical historical media archives hardlink-deduplicated safely; two old trashed Phase48 backup dirs removed under owner authority. Exact old unique MySQL backup histories, current media, accepted backup and latest Oct9 rollback retained. Physical disk freed >200,000 KiB; official cPanel StatsBar shows delayed 1996/2000MB while temporary 24MiB fsynced write reserve PASS. Dedicated fresh guarded A2U deployment runner + offline parser/safety tests LOCAL_TESTED, pending GitHub SHA release, Host exact fast-forward and final SEO smoke. See ERR-50-050 / docs/HOST_CONSTRAINTS.md. Do NOT delete live Product images to free space.
## 2026-10-10 — Phase50.A2V Isfahan Persian SEO release
Status: IN_PROGRESS / Local gates PASS; GitHub and Production gates pending. See `docs/phases/PHASE50_A2V_ISFAHAN_SEO_RELEASE.md`.
- [x] Persian, factual Isfahan service landing and internal Home link.
- [x] Canonical, title/description, Service+City schema, sitemap inclusion.
- [x] Per-page OG/Twitter metadata; Persian fallback snippets for three English-slug categories.
- [x] Related regression 39/39; guarded deploy contract 4/4; no migrations.
- [ ] Commit/push tested branch and verify exact remote SHA.
- [ ] Fresh rollback/quota gates and deploy exact SHA through dedicated tunnel.
- [ ] Verify production sitemap/pages and document runtime SHA/backup.
- [ ] Owner Search Console sitemap submission/URL inspection; Google appearance is not guaranteed.
- [ ] Separate Iran Post API/tariff/credential verification and end-to-end shipping acceptance.
## 2026-10-10 — Phase50.A2V runtime deployed
Status: PRODUCTION_VERIFIED (runtime scope; external Google acceptance pending).
- [x] Local SEO regression 39/39; deploy runner test 5/5; Django check/no migration/compile/Bash syntax/diff check pass.
- [x] GitHub runtime SHA `dc229de53db652ffe76464431c7271e5fbc25fae` verified exact.
- [x] Dedicated tunnel deploy; Host clean at exact SHA; verified source/env/MySQL/rollback backup; no migration.
- [x] Production Home, Isfahan landing, robots and sitemap HTTP 200; independent 64/64 sitemap SEO smoke PASS.
- [ ] Owner authenticated Search Console: submit `/sitemap.xml`, URL Inspection for homepage and Isfahan service page, request indexing and observe indexing status.
- [ ] Separate Iran Post: obtain official API/merchant contract, sandbox credentials, current rate/fee terms; implement and test only against verified contract.

## 2026-10-10 — Phase50.A2W service discovery SEO
Status: PRODUCTION_VERIFIED at exact runtime SHA `5a1a6ea08abf6400661fbeb80dec03446500e158`; external Search Console URL review pending. See `docs/phases/PHASE50_A2W_SERVICE_SEO.md`.
- [x] Distinct Persian, factual metadata and practical intake details on seven existing service pages; preserve custom admin copy.
- [x] Add design-from-idea and jig/fixture/mold-prototype pages, request-form prefills, internal links and sitemap discovery.
- [x] Add factual Service JSON-LD and verified Instagram profile identity only.
- [x] 22 focused tests, Django check, no-migration check, compile and diff hygiene pass.
- [x] Push exact tested SHA and verify GitHub.
- [x] Fresh Host quota, tunnel, MySQL and full rollback gates; guarded deploy and production page/sitemap smoke; 66/66 sitemap-wide crawl PASS.
- [ ] Owner Search Console URL inspection/request crawling for new URLs; indexing/rank not guaranteed.

## 2026-10-10 — Home Hero raw template note hotfix
Status: PRODUCTION_VERIFIED at runtime SHA `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`. Removed only the leaked note. Do not modify Hero media selection, product image/gallery workflows or structured-data policy.
- [x] Focused six-slide rendered-HTML regression 8/8; runner contract 4/4, Django/no-migration checks, Bash syntax and diff hygiene pass.
- [x] Push exact tested SHA and verify GitHub; fresh dedicated Host quota, backup and rollback gates passed.
- [x] Live Home HTTP 200; zero note occurrences; six Hero slides and six images.

## 2026-10-10 — Phase50.A2X Studio prop discovery
Status: PRODUCTION_VERIFIED within A2Y at runtime SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`. Adds the Persian studio-prop page and hashtags/technical-notes search synonyms. Do not bulk-tag products. Public service pages now omit equipment/model specifications per owner confidentiality direction. Instagram API boundaries and known Buffer/Meta implementation are recorded in A2X/A2Y phase docs; no post/token test was performed for this website change.

## 2026-10-10 — Phase50.A2Y service verticals
Status: PRODUCTION_VERIFIED at exact runtime SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`. Adds pages for custom figures, rare automotive parts, rare motorcycle parts, rare appliance parts and architectural maquettes; strengthens the studio-props page with article H2s and matching catalog cards. Figure matching includes genuine general-section products without bulk retagging. Public equipment/model specifications were removed; tests and production smoke reject their presence. Home, Isfahan navigation and sitemap expose all six verticals. Local regressions PASS; exact GitHub deploy, fresh rollback and all-eight-URL public smoke PASS. No DB mutation, migration, Instagram publication or Search Console change. Owner URL Inspection/request indexing remains the next SEO operation; no ranking/indexing guarantee.
## 2026-10-13 Footer and customer feedback correction
- Status: `PRODUCTION_VERIFIED` at runtime SHA `dd1d679a9033146849283a7851dceaa6396fa695`; the existing single footer is restyled with scoped dark/high-contrast CSS; empty feedback is suppressed; populated reviews remain before footer; public smoke passed.
## 2026-10-13 — Social links footer-only
- Status: `PRODUCTION_VERIFIED` at runtime SHA `90011a529c74875faeebdefd583781645939cddb`; header shortcuts removed while Home contact cards and shared-footer links remain; public smoke passed.
## 2026-10-13 — Original footer A / PRODUCTION_VERIFIED
Owner-designated contact/map A is the shared footer; dark B removed. Map at top, address and branded WhatsApp/Instagram icons beneath it. Home, Store and customer page shells share it once; header social links absent; empty reviews hidden. Runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50; release/phase50-a2w-service-seo-20261010. Local and live/browser verification passed; versioned CSS resolves cache. Rollback /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo.
## 2026-11-07 — Service Order #1 admin 500
- [x] Read-only reproduce the exact Host failure and identify missing `pathlib.Path` import.
- [x] Implement isolated model import and focused attachment extension regressions; Local 2/2 PASS.
- [x] Confirm Django checks, no migration drift, Python compile, runner syntax, and diff hygiene.
- [ ] Commit/push the exact tested release descendant to GitHub A2W.
- [ ] Run guarded no-migration/no-DB-write deployment with verified source/environment rollback backup.
- [ ] Verify order #1 attachment gallery rendering and the authenticated admin detail URL; update status with exact SHA and backup evidence.

## 2026-11-09 — Website service order financial cycle
- [x] Audit live DB without personal data (Order 1, draft Quote 1, Payments 0) and identify catalog-dependent quote pricing bug.
- [x] Develop order-level cash-receipt/settlement and financial overview using ledger-backed Payment.
- [x] Add immutable quote pricing snapshot (schema migration 0025); no historical repricing/backfill.
- [x] Prevent manual 'paid' status and changes to agreed quote/paid receipt amounts; reject duplicate cross-order bank references.
- [x] Initial focused + website regression 65/65 pass.
- [x] Integrate exact Production branch head `29495708...` by non-destructive merge `b60203b0`; 69/69 post-merge tests PASS.
- [ ] Verify Host account quota, fresh MySQL/env/source backups/rollback, guard exact migration plan and deploy with production UI tests.
- [ ] Add formal credit-note, refund, disputed payment reversal and adjustment approval (separate phase).

## 2026-11-07 — Order #1 protected uploaded-image preview
- [x] Verify upload records and physical files on Host read-only; identify restricted `/media/orders/` namespace.
- [x] Implement protected owner/staff preview route and update admin gallery/thumbnail URLs.
- [x] Test owner and staff access, deny another customer, verify admin gallery uses protected URLs; 5/5 Local tests pass.
- [x] Run Django check, migration drift, Python compile, Bash syntax and diff hygiene.
- [x] Commit/push runtime successor `505c3a46eaf03b31440152b15850620ee77541e6` to GitHub A2W and promote with verified source/environment backup.
- [x] Read-only Host probe confirms 4/4 protected photo URLs return valid JPEGs and four gallery cards render (eight href/src URL occurrences).
- [ ] Correct the deploy-runner gallery occurrence assertion and promote its guard/docs-only successor from exact Host baseline `505c3a46eaf03b31440152b15850620ee77541e6`.
- [ ] Verify all four photos in authenticated admin browser and close docs with final SHA/backup evidence.
- [x] Browser refresh verified the dedicated Order gallery now uses secure URLs; identified remaining inline/current-file links.
- [x] Route inline thumbnail and current-file widget through protected preview; focused tests now cover 6 cases.
- [x] Commit/push and guarded no-database-write Host deploy from exact baseline `17d60f732797751e3ea09fa3e132e8682b9786e0`; code runtime `a8796c465e8139ee89e0f109350211e70bab1611` passes.
- [x] Refresh authenticated admin order page; all four 720x1280 photos decode, all 20 references use protected URLs, and zero `/media/orders/` references remain.
- [ ] Promote documentation closeout from exact runtime baseline and record final current branch/SHA.

## 2026-11-09 — Quote print time basis (owner's pricing defect)
- [x] Verify production finance hotfix `3b6a74a7`: backup, smoke, migration and real order #1 admin GET pass without data mutation.
- [x] Inspect anonymous monetary facts for order #1: quantity four, 200 print minutes; existing pricing treats that as a per-unit print duration.
- [x] Add explicit `per_piece` versus `batch` mode with default preserving legacy calculations, admin label and public quote explanation.
- [x] Block publication of mutable draft quote prices; include time basis in immutable sent/accepted price agreement.
- [x] Add additive `website.0026_quote_print_time_scope` and tests; 80/80 regressions PASS.
- [x] Push dedicated time-basis branch `df1be383` and release through full source/.env/MySQL checksum-backed SHA-pinned runner; Migration 0026 PASS, Home/Store HTTP 200.
- [x] Verify real order #1 stays at `per_piece` / 805000 Toman, batch 325000 Toman is computed in memory only; Private Quote detail GET 200, draft amount is not shown and 0 payment/ledger records remain.
- [ ] Product owner decides whether order #1 actual 200-minute slicer estimate describes each piece or the entire job before any price/discount change.

## 2026-11-10 — Service Order sales, receipts and dispatch
- [x] Audit current production service Order/Quote and finance vs Store: separate delivery models and missing POS/cash methods; 112 active priced, stocked Offers, 5 active shipping methods.
- [x] Reuse Catalog-managed Offer per gram, time, supervision, preheat and assembly with frozen Quote snapshot. Preserve old quote prices and offered material stock gates.
- [x] Add staff cash/POS methods, unique cash submission idempotency, mixed partial receipts, customer partial bank-transfer receipts with row-locked accounting.
- [x] Add audited shipping/delivery on service Orders from same Store ShippingMethods, no handoff before full verified settlement.
- [x] Add additive website.0027; 22 focused tests pass (initial broad regression 95/95 before fractional rounding tests).
- [ ] Full 96-case+ regression, Django/schema drift and exact parity tests; commit/push isolated branch.
- [ ] SHA-pinned Production migration runner with fresh full MySQL/env/source backup + post-restart read-only Order #1/UI/public smoke.
- [ ] Extend finished-Store-Product Variant price/inventory quotation, refunds/credit notes in separate designed phase.

- [x] Service-order integrated candidate broad regression **97/97 PASS** after Decimal Desktop total-rounding parity and courier address checks; no migration drift, Python compile, Bash and diff checks PASS.
- [ ] GitHub commit/push + guarded Production approval/rollout of Website 0027 from verified clean host `df1be383`; record exact verified backup and source SHA, then read-only Admin Order #1 and public HTTP acceptance.

## 2026-11-10 — Service credit notes and confirmed refunds
- [x] Isolated branch for immutable credit note, approved overpayment refund requests, payout proof and idempotent debit ledger, manual cash/POS/bank audits.
- [x] Net money and adjusted Quote due reflected in customer/admin views and Delivery/Payment guards.
- [x] Finance reconciliation audits debit/credit separately and corrects office-reviewed bank entry audit source and queryset mutation issue.
- [x] New additive Website.0028 migration and guarded full source/.env/MySQL backup-aware deploy runner authored.
- [x] Focused local 29/29 tests including refund finance ledger and store reconciliation PASS.
- [x] Broad final **129/129** QA regression PASS, Bash syntax, migration drift, Python compile, diff lint clean.
- [ ] Freeze tested SHA, push isolated branch; guarded Host release and independent read-only acceptance.
- [ ] Implement external PSP refund API, human second approval and RMA/StoreOrder credits as separate scope after review.

## 2026-11-10 — ProductVariant Store RMA and actual refund accounting
- [x] Discover existing StoreOrderItem variant/price snapshots, checkout reservation, variant stock and InventoryMovement; avoid duplicate catalog or accounting engines.
- [x] Add quantity-scoped ReturnRequest to actual sold line and customer return form; prevent cross-order, overclaim and double returns.
- [x] Add operator-reviewed physical inspection and immutable restock to original tracked variant capped by historical sale movements, including rejected/defective items.
- [x] Add request vs confirmed external payout with unique receipt and StoreReturnRefundLedger debit; don't alter original StorePayment.
- [x] Add customer/admin RMA states, immutable proofs, account event logs and finance/stock reconciliation; protect unpaid shipping and gateway manual approval.
- [x] 42/42 targeted RMA + old checkout + finance recon tests PASS.
- [ ] Finish broad targeted regression, pin release SHA; full backup + guarded Host Store.0043 migration, verify live unchanged data and public/private pages.
- [ ] In separate phases: PSP automated refunds, operator dual approval, shipping label reverse logistics, replacement inventory reservations, legal tax credit notes and apportioned affiliate commissions.

## 2026-11-10 — Store ProductVariant RMA publication closed
- [x] Tested isolated new Store RMA extension: 42/42 focused, 176/176 full relevant release regression PASS (pre-existing legacy pricing/page tests separately reproduced on base).
- [x] Published exact SHA `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a` and only Store.0043 migration via SHA-pinned dedicated reverse Host runner, before/after variant stock/Store money fingerprint unchanged.
- [x] Verified complete source/env/SQL rollback `20261110-144004-store-variant-rma`, independent live RMA Admin 200/finance reconcile PASS/public smoke, zero real money, stock or RMA events mutated.
- [ ] Evaluate legal Store tax credit notes, two-person approval and automated PSP refunds/label printing only as separately controlled projects.

## 2026-12-07 Phase50 A2S order admin media thumbnails
- [x] Isolated candidate from exact verified Production source without staging canonical WIP.
- [x] Align staff file-preview authorization with Admin's `view_order` / `change_order` contract after reproducing 404 for change-only staff; preserve customer ownership enforcement.
- [x] Reproduced oversized previews with four failing focused regression tests.
- [x] Bound image previews while preserving private/secure preview routes; capped gallery height.
- [x] Combined media permission + thumbnail regressions 9/9, Django check and `git diff --check` passed.
- [x] Push the scoped implementation and permission-fix commits plus documentation closeout on `codex/phase50-a2s-order-admin-thumbnails-release`; draft PR #68 is GitHub-mergeable (recheck current head/file count after each push).
- [ ] GitHub CI has no status/workflow run for this SHA; deployment and Production verification remain pending.
- [ ] Resolve cPanel capacity gate: fresh usage 1,998.25/2,000 MB, deployment-backups 545.81 MB, `.trash` 72.37 MB, MySQL 43.84/43.84 MB. Do not deploy without a fresh verified full rollback.
- [x] Remove the two owner-authorized obsolete rollback directories after exact path verification; retain the newer complete rollback. Recheck quota and exact Host baseline before guarded deploy and Production smoke.
## 2026-12-07 — Phase50 A2S order media visibility + watchdog persistence
- [x] Reverify exact Host branch/SHA/database/order upload inventory read-only through the dedicated 3DPrintHub gateway.
- [x] Reproduce the stale watchdog log and add regression coverage for inherited cron `flock` fd 3.
- [x] Close fd 3 on detached bridge and reverse-SSH launchers; Local watchdog contract 3/3 PASS.
- [x] Confirm order preview/thumbnail regressions 9/9 and deploy-runner safety contract 5/5 PASS.
- [x] Finish Local Django check (known warnings only), no-migration check, runner syntax and documentation review.
- [ ] Update draft PR #68 with the exact tested candidate; verify target ancestry and GitHub checks.
- [ ] After target is merged, recheck cPanel headroom and create/verify full rollback; deploy only with exact Host baseline and a clean tree.
- [ ] Verify change-only staff image preview, Order #1 admin gallery, Passenger restart, clean Host SHA, and watchdog log advancement. Keep phase `ACCEPTED` pending owner-facing acceptance.


## 2026-12-07 — Phase50.A.2U Order journey wizard
- Status: `LOCAL_TESTED`; not yet on GitHub or Production.
- Seven numbered stages are seeded for historical/new orders; legacy mapping is conservative (accepted quote proves only quote approval; only explicit `done` closes all stages). Admin can edit, request customer action, advance, skip with reason, or override with an audit event. Customer sees public stage details and can answer only the active requested action.
- Extra-payment actions remain blocked until a ledger-backed adjustment/allocation flow exists; quote snapshots and payment capacity cannot be changed by journey edits.
- Final local verification passed: 41 website/focused journey tests, migration drift check, Django system check, compile and diff hygiene.
- Production gap confirmed: baseline Host revision `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4` has no journey code and is migrated only through 0028.
- Next: scoped review -> commit/push -> fresh Host quota/backup/rollback gate -> exact GitHub deploy -> migration 0029 -> admin/customer verification. Production remains unchanged until those gates pass.


## Phase50.A2U order journey release gate

Status: LOCAL_TESTED; GitHub PR #70 remains draft and Production is unchanged. Before deploy, merge only against the preserved a547a Production baseline, refresh cPanel free-space evidence (currently 65.64 MB), and create a fresh checksum-verified source, environment, and MySQL backup. Verify migration 0029 and the seven seeded stages for order #1, then verify the admin wizard page live.

### Phase50.A2U Order journey - 2026-12-07
Status: `PRODUCTION_VERIFIED` at `c65aef33a2903c6f555a5a00cbe8684fc9130ce5`. Order #1's admin page visibly renders the seven-stage wizard (2 complete, 1 current, 4 pending); migration 0029 is applied, migration plan empty, Passenger restarted, and rollback package retained with verified checksums. Next: verify customer-side timeline/actions. Additional-payment journey actions stay blocked until ledger allocation exists.


## 2026-12-07 — Phase50.A2U delivery record reconciliation
- [x] Reproduce the live mismatch: Order #1 has a delivered ServiceOrderDelivery record but wizard stages 3–7 remained open.
- [x] Add delivery-aware runtime mapping and an idempotent audited data migration for delivered, non-cancelled orders.
- [x] Preserve cancellation precedence and quote/payment/Order data; use the authoritative delivered timestamp only for the final stage.
- [x] 43/43 focused/relevant website tests; runner safety contract, Python compile, Django checks, migration drift and Bash syntax PASS.
- [ ] Merge the isolated correction to the A2U release branch and deploy migration 0030 from exact Host baseline `c65aef33a2903c6f555a5a00cbe8684fc9130ce5` with fresh checksummed rollback.
- [ ] Verify Order #1 admin stage states/timestamp live; then separately verify customer-facing progress.

### Phase50.A2U delivered-order correction closeout — 2026-12-07
- [x] Merge and deploy the exact GitHub release SHA `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`; apply migration 0030 with verified rollback and exact Host identity.
- [x] Verify the live authenticated Admin order form after reload: all seven steps completed, matching the authoritative delivery record and timestamp.
- [ ] Verify customer-owned timeline read-only; payment actions remain blocked until ledger allocation exists.
## 2026-12-14 — Store online payment and financial completion
- [x] Add an environment and SiteSetting gated ZarinPal option to Store checkout while preserving bank transfer.
- [x] Add per-payment callback token, store the exact provider amount/currency snapshot, verify callback server-to-server, and finalize invoice/inventory/production once.
- [x] Show secret-safe gateway readiness in SiteSetting Admin and flag ambiguous gateway attempts in the payment queue.
- [x] Add local mocked checkout, callback, idempotency, and Admin changelist regression coverage.
- [x] Publish isolated implementation for review in draft [PR #82](https://github.com/farazha2203/3dprinthub/pull/82); merge remains pending.
- [ ] Add operator reconciliation and clear customer recovery for provider request/verification timeouts; keep ambiguous requests blocked from duplicate initiation.
- [ ] Diagnose the Production 500s from a fresh correlated Host exception; local Admin GET smoke does not reproduce them.
- [ ] Browser QA on desktop/mobile and RTL; validate sandbox callback against the merchant sandbox account.
- [ ] Deploy through the dedicated tunnel only after approved GitHub commit; verify Production and keep real-money activation off until owner-authorized live UAT.
## 2026-12-14 — Phase50.A.3 Store online payment and Admin 500 work
- [x] Add Store checkout ZarinPal path with existing manual payment preserved and server-side verification/idempotent fulfillment; draft PR #82 at `327eb4096c5f44d4d5cca3d1e5d5dd35f0f380c2`.
- [x] Add secret-safe gateway readiness and operator attention visibility for ambiguous requests.
- [ ] Review/merge PR after exact-source review and available CI evidence.
- [x] Implement operator reconciliation and safe customer recovery for request/verification timeouts; expanded local suite includes customer recovery and receipt state checks.
- [ ] Capture fresh correlated exceptions for reported Production Admin 500s and fix the root cause locally.
- [ ] Authenticated desktop/mobile RTL browser QA and ZarinPal sandbox UAT.
- [ ] Refresh cPanel account quota; proceed only if exact guarded deploy reserve and rollback requirements pass.
- [ ] Deploy approved GitHub SHA through the dedicated tunnel, verify migrations/runtime/checkout receipt cycle; keep live-money activation gated on separate explicit authorization.
## 2026-12-14 — Phase 50.A.3 Store payment and Admin workflow
- [x] Add gated Store ZarinPal checkout with server-side verification, idempotent fulfillment, invoice/receipt and preserved manual transfer.
- [x] Add customer/operator Verify-again for saved attempts, isolate manual receipts from Gateway entries, and gate late verified callbacks on the locked order/payment state; focused regression 40/40 PASS.
- [x] Reproduce and identify Admin 500 causes: MySQL timezone conversion fails without Asia/Tehran timezone data; StoreOrder profit method has a bound-signature bug; ProductionJob profit uses a numeric format on escaped text.
- [x] Add local correction and regression for 13 affected date-filter lists and both profit display bugs; 46 related tests PASS and read-only Host in-memory simulation renders all 13 lists HTTP 200.
- [x] Commit/push the Admin correction at `2d8ef3b8108e1f68e0907191425b9c7075baf644`; latest docs-only PR #82 head `d474b8bffc2a1291f08bba7b7e5be5bc06d17348` is Draft/Open/MERGEABLE, no CI checks; PR body clarifies both SHAs.
- [x] Authenticated Production read-only review of SiteSetting list and payment tab; confirmed existing payment switch is off, made no edits.
- [x] Reopened owner URL `/admin/store/storepayment/`; HTTP 500 persists because candidate fix is not deployed; isolated 46-test suite passes.
- [ ] Recover the dedicated Host tunnel/quota gate, then deploy the reviewed GitHub candidate and verify each reported 500 route.
- [ ] Scope and implement the next local Admin onboarding/operations workflow phase (payment setup, orders and separate imported/manual products).
- [ ] Complete responsive RTL browser QA and ZarinPal sandbox UAT.
- [ ] Refresh cPanel quota/rollback reserve through the dedicated tunnel.
- [ ] Only after Host gates pass, deploy approved GitHub commit and verify payment Admin, customer order, receipt and gateway readiness. Real-money/live merchant activation requires separate authorization.

## 2026-12-14 — Payment Admin reliability and ZarinPal setup
- [x] Prove Store product Sandbox checkout, real callback Verify, paid receipt/order, exactly-once fulfillment event and idempotent repeated callback in isolated in-memory SQLite (2026-12-15; no Production data).
- [x] Verify service quote Sandbox callback using a fresh reachable local target and Authority; Verify code 100, paid Payment/Order, exactly one ledger entry and duplicate callback idempotency.
- [ ] Refresh Host quota to the documented deploy/rollback reserve before any release; preserve existing rollback artifacts.
- [ ] Keep Production gateway disabled until Store and service acceptance are complete and live activation is separately authorized.
- [x] Add authenticated, secret-safe Payment Setup page and SiteSetting shortcut; display Store/service coverage and separate server/site readiness gates (Local 42 focused regressions pass).
- [ ] Enter Merchant ID through protected Host Environment (owner action); Sandbox E2E all the way through callback, verify, receipt/ledger and fulfillment.
- [x] Reproduce the live Admin HTTP 500 and confirm the MySQL timezone-table/date-hierarchy root cause.
- [x] Implement the no-schema Admin correction; add changelist render coverage for 13 payment/order/finance/source lists and two profit display regressions.
- [x] Audit the credential contract and masked live state. Site switch is on, but the environment gateway and merchant credential are unset; Sandbox remains on.
- [x] Publish/review and deploy the minimal no-migration Admin hotfix through the dedicated route; Production runtime is `73087f04adff86a07aaaaf84c79cc0c357015227`.
- [x] Resolve deploy quota/rollback gates and verify all 13 affected Admin changelists plus owner-reported payment routes in Production.
- [x] Verify direct provider Sandbox request connectivity with a disposable UUID under temporary settings; no app or Production business state changed.
- [ ] Set the owner-provided Merchant ID through a masked Host secret channel and complete Sandbox checkout, callback, receipt/ledger and exactly-once fulfillment UAT against an isolated test target.
- [ ] Inspect any other reported 500 pages after their exact URLs are supplied; the eight verified finance/payment pages currently load.
- [ ] Do not enable live charges until separately authorized live-merchant UAT.

**2026-12-14 release-preparation update:** Scoped A3 deploy runner and rollback contract are implemented and covered by an offline self-test. A direct `RequestFactory` regression renders all 13 affected changelists. Combined payment/Admin tests pass 47/47. PR #82 remains Draft until this tested delta is pushed/reviewed. Dedicated tunnel is healthy; live cPanel reserve/backup proof is still required before promotion. No Production mutation has occurred.

**2026-12-14 Production closeout:** PR #82 merged and A3 deployed at `73087f04adff86a07aaaaf84c79cc0c357015227`. Real quota reserves, complete rollback, Store.0044, unchanged financial states, 13 Admin renders and authenticated checks of the four reported Admin routes passed. Remaining phase work is masked Merchant ID configuration and provider Sandbox UAT; live charges remain disabled. Diagnose further reported 500s from exact URLs only.
## 2026-12-15 — Service payment callback safety

- Phase30 late-callback case: IMPLEMENTED / LOCAL_TESTED. Cancelled service orders stay cancelled after a late successful Verify; the provider reference is retained for Finance reconciliation, Payment stays pending, and no ledger credit is written.
- Combined payment/Admin/Store regressions: 52/52 PASS, including temporary Verify retry and rejected Verify without ledger credit. Production gateway remains disabled. Host quota is below the deploy reserve, so deployment remains BLOCKED pending capacity/rollback proof.
- Remaining: provider timeout/amount/currency and concurrent callback matrix; full service and Store production/quality/delivery acceptance.


## 2026-12-15 — Payment settlement race follow-up

- [x] Recheck cancelled/refunded Order state within the final service-payment settlement transaction, retain provider reference for Finance reconciliation, avoid ledger credit, and return a reconciliation outcome to the customer callback.
- [x] Regression reproduces cancellation between callback validation and settlement. Combined payment/Admin/Store tests: 53/53 PASS on Django 6.0.7 with an in-memory SQLite database.
- [ ] Continue remaining provider callback/concurrency and full order-fulfillment acceptance. Production gateway stays disabled pending capacity, rollback, protected configuration, and authorized activation gates.


## 2026-12-15 — Reusable ZarinPal capability and settlement race closure

- [x] Extract provider contracts/client to shared Python module while preserving Website import compatibility.
- [x] Add an explicit config entry point reusable by another Django project; add docs kit, blank env template and acceptance CSV.
- [x] Cover cancelled Order after Verify, cancelled Payment during Verify, TTL against active Verify, pending reconciliation hold and no duplicate charge/ledger.
- [x] Focused payment/Admin/Store suite: 56/56 PASS on Django 6.0.7 with in-memory SQLite.
- [ ] Verify current vendor contract in official docs and merchant panel before each new deployment; official docs were not machine-readable in the 2026-12-15 check.
- [ ] Continue target-DB concurrency, complete Store/service fulfilment, G0-G6 acceptance, capacity/rollback and release verification. Keep live gateway disabled.

## 2026-12-15 — Admin-entered ZarinPal configuration
- [x] Add an authenticated Admin setup form matching the owner-provided gateway fields; store the Merchant ID encrypted at rest and never render its raw value.
- [x] Validate required credential/limits/mode, support blank-preserve and explicit clear, retain manual payment paths, and enforce configured maximums in checkout services.
- [x] Keep Sandbox as default; document that fee percent is currently informational and does not change customer totals.
- [x] Focused payment/Admin/Store regressions: 65/65; Django check, migration drift, dependency and diff checks pass (existing optional dependency warnings remain).
- [ ] Push/review PR #84; deploy only after fresh Host quota and rollback reserves pass; configure the Merchant ID after the Admin page is deployed; perform isolated Sandbox UAT before separate live-activation authorization.

## 2026-12-15 — ZarinPal settings and attempt isolation
- [x] Enter Merchant ID through Admin UI, encrypt at rest, mask in UI; no file-based Merchant ID entry.
- [x] Refuse enabling live payments in the normal settings form; keep actual live activation as an independent future approval/acceptance gate.
- [x] Snapshot Merchant ID, Sandbox mode and currency per Store/service payment attempt using authenticated encryption; Verify uses that snapshot.
- [x] Focused tests 50/50 PASS and migration drift check clean.
- [ ] Deploy migrations and UI after Host quota/rollback reserve is sufficient; Production settings remain unchanged.
- [ ] Run fresh Sandbox UAT using credential entered in Admin, then build separately authorized Live activation workflow.
## 2026-12-15 — Admin-only credential setup and reusable integration kit
- [x] Correct cross-site guide to pass Admin-stored/decrypted Merchant ID to the shared adapter in memory; remove Merchant ID from `.env.example`.
- [x] Record exact current Production/Admin-route and GitHub PR evidence; no credential entry or Production mutation.
- [ ] Get an exact fresh cPanel quota report using a valid authenticated read-only route; do not bypass TLS or delete backups.
- [ ] Complete required review and deploy PR #84 with verified rollback capacity; enter Merchant ID from Admin only after deployment.
- [ ] Run Admin-configured Sandbox UAT for both Store and service payments; implement and verify separate Live activation workflow before customer real payments.
- [ ] Continue remaining payment security/concurrency gates and G0-G6 acceptance.
## 2026-12-15 — Payment review hardening follow-up
- [x] Make normal Admin settings reject Sandbox-off even when online payments remain disabled.
- [x] Allow safe Admin re-entry of the same Merchant ID to re-encrypt SiteSetting under a rotated current `SECRET_KEY`; preserve encrypted pending-attempt snapshot compatibility.
- [x] Add focused regressions for disabled-Live configuration rejection and same-credential key rotation.
- [x] Run pinned-version regressions: Admin 11/11 and combined payment/Admin/Provider/Store 60/60; Django check, migration drift and pip dependency checks pass with known warnings.
- [ ] Update PR #84 review evidence and finish remaining independent payment/security review.
- [ ] Keep merge/deploy gated by fresh quota/rollback evidence; enter Merchant ID only via Admin after rollout and run Sandbox UAT before Live workflow acceptance.

## 2026-12-15 — Final delivery route
- [x] Add one G0-G6 plan and an actionable next work package; reconcile current PR #84, PR #80, Host SHA and live Admin route evidence.
- [ ] G0: finish the current Local/GitHub/Production WIP and lineage manifest while preserving the canonical dirty workspace and protected Qt application.
- [ ] G1: obtain fresh account quota and rollback evidence through valid cPanel authentication; filesystem `df` is not quota evidence.
- [ ] G2/G3: complete Admin navigation/setup, all reported HTTP 500 routes, customer/admin order journeys and actual browser QA.
- [ ] G4: ship the Admin-managed gateway settings, verify sandbox receipt/ledger/fulfillment for Store and Service; keep Live gated on independent authorization.
- [ ] G5/G6: perform current SEO/performance/security acceptance and close the evidence-backed release matrix.
- Active plan: `docs/FINAL_DELIVERY_PLAN.md`; immediate work package: `docs/NEXT_WORK_PACKAGE.md`.
## 2026-12-15 — ZarinPal configuration must be Admin-entered
- Candidate Admin route remains `/admin/website/sitesetting/payment-setup/` in PR #84; current Production does not serve it yet. Merchant ID and all gateway business fields must be entered only from the authorized Admin form, stored encrypted, and never requested in project files.
- Shared adoption guide now requires each future website to implement the same Admin-entry and encrypted-storage boundary before using the shared provider. PR #80 was closed to avoid reverting current main instructions; its four docs were selectively carried to PR #86 on `main`, review/CI pending.
## 2026-12-15 — CI and deployment gate for Admin-managed ZarinPal
- Added a credential-free CI workflow for candidate Admin/provider/Store/Service regressions; GitHub execution pending.
- The older Phase50.A3 runner accepts only the 0044 Store callback-token migration and its pinned historical baseline; it cannot deploy website.0031/0032 or store.0045. Prepare a new exact-delta runner only after candidate CI and fresh quota evidence.
- Updated evidence: PR #84 head `8e2cdb8e64b1d005583b520ec7e33954f27e3a34`, payment-admin CI PASS (78 tests/checks plus deploy-runner allowlist/migration contract and Bash syntax). PR is ready for review; Sourcery skipped due diff size, scoped independent review found no issues, GitHub approval still pending.
- Dedicated Host route and fresh Quota UAPI pass read-only identity; 2,068,000,768/2,097,152,000 bytes used (~27.8 MiB free), below the 48 MiB gate. Production remains at `73087f04adff86a07aaaaf84c79cc0c357015227`; no deploy or setting change.
- A candidate-specific, exact-delta deploy runner and offline safety-contract test are pushed and CI-verified. It fails closed below fresh quota/reserve. Schema rollback is forward-compatible: revert source only and retain additive columns/DB values. Runner has not been executed on Host.
## 2026-12-15 — Admin-only ZarinPal setup and reusable integration kit
- [x] Add an Admin form matching the gateway configuration fields; encrypt Merchant ID at rest; keep Sandbox on and prevent ordinary Admin Live activation.
- [x] Provide a reusable ZarinPal provider adapter, site-adoption guide, configuration-field mapping and acceptance matrix for future sites.
- [x] Verify Store and Service no-charge Sandbox checkout, server Verify, receipt/ledger, idempotency and Store fulfillment in isolated local test data.
- [x] Push the exact Candidate/docs update and pass CI on `db06d4a24f392759ef682fbb43e8b4a3ee68893e`.
- [ ] Deploy the Admin form from GitHub after independent PR review and Host UAPI quota exceeds the guarded 48 MiB reserve; current free quota is 27.79 MiB. Keep backups and Production unchanged until then.
- [ ] Verify the Admin route live, let the owner enter Merchant ID there, and perform fresh Admin-credential Sandbox UAT. Keep real payments disabled until the separate live-activation process is accepted.
