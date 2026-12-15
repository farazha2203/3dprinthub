## 2026-12-15 — Service quote Sandbox acceptance correction
A fresh no-charge run through an isolated SQLite database and a local callback reachable from the checkout browser passed: provider `Status=OK`; server Verify code `100` and reference present; service Payment and Order `paid`; one ledger entry; duplicate callback preserved paid state and ledger count `1`. The earlier `testserver`/expired-Authority result was inconclusive and is superseded, not a confirmed application failure. Production gateway remains disabled; Host quota is still below deploy/rollback reserve. No Production/customer data or the protected Windows Catalog Center was accessed.
## 2026-12-14 — Owner: finish ZarinPal online sales and fix remaining Admin errors
Status: `ADMIN_500_REPAIR_PRODUCTION_VERIFIED / STORE_SANDBOX_E2E_PASS / SERVICE_SANDBOX_E2E_PASS / PRODUCTION_GATEWAY_DISABLED`.

Owner requests online ZarinPal checkout, payment receipt and completion of the sale cycle, and reports more Admin 500s. The known finance/payment 500 routes are repaired in Production at `73087f04adff86a07aaaaf84c79cc0c357015227`; eight authenticated finance/payment Admin pages currently load. Isolated no-charge Store Sandbox checkout, callback, real provider Verify, paid receipt/order, single fulfillment event, and duplicate-callback idempotency passed. The service quote Sandbox passed on a fresh isolated SQLite database with a reachable local callback: Verify code 100, paid Payment/Order, one ledger entry and idempotent duplicate callback. An earlier testserver/expired-Authority attempt was inconclusive and is superseded. No Production state, real payment, owner-supplied Merchant ID, or protected Windows Catalog Center path/runtime/data was changed; the Sandbox used a disposable UUID only. Host quota is below safe deploy/rollback reserve; gateway is disabled and Merchant ID unset. Other reported 500s require their exact URLs.

## 2026-12-12 — Owner: place official Enamad seal on homepage
Owner supplied the exact Enamad anchor/image code and asks it to be placed unchanged on 3dprinthub.ir homepage. Add it below the Home footer, keep the official remote logo and record code intact, publish through the dedicated GitHub-first Host route, and verify the live rendered Home. Do not alter the official snippet. No database, media, or social change.
## 2026-12-08 — Finish and publish the customer order wizard
Status: `LOCAL_TESTED / GITHUB_PENDING / PRODUCTION_PENDING`. Owner requested the seven-stage customer order workflow be visibly wizard-like, well designed, and published. Admin owns progression; the customer sees completed/current/waiting/pending states and can only submit the action requested for the active stage. Existing journey logic is already live; this follow-up polishes the customer detail surface only. Focused web tests 44/44 and runner contract 3/3 pass. Customer Order #1 browser UAT remains restricted to its rightful owner session; no ownership bypass or live order mutation.

## 2026-10-13 — Public Instagram/WhatsApp visibility and shared site footer
Status: `PRODUCTION_VERIFIED` at `d196edc6a3dffc54add147a9d4b4c7cf49b62895`. Owner reports that the site's Instagram and WhatsApp were missing from desktop/mobile Home and that the header/footer were inconsistent across pages. A2Z reads existing `SiteSetting` values, renders desktop/mobile links, makes WhatsApp actionable via a normalized `wa.me` URL, and provides a shared footer for Home, Store, customer-account, auth, order-detail, and password-reset pages. The verified Instagram profile falls back to the existing Organization schema identity if contact settings are blank. Guarded Release deployment and live Home/Store verification passed. No Instagram post/Story, credential, Search Console, catalog, order, or DB data change is included.

## 2026-09-21 - Owner: continue A2X Hero #17 closure
Status: `A2X PRODUCTION_VERIFIED / CLOSED`.

Product #620 remains successfully published as Site Product #41 / Slider #17 without any additional re-publish. Hero #17 now stores canonical Product-owned `/media/p/620/...` media, revisions remain 1, and Home/Slider passed real browser acceptance with no private imported-media URL or broken image. A2X is closed; continue only with the next explicitly approved Phase50 slice.

## 2026-09-21 - Owner incident history: Product #620 publish failure
Status: `CLOSED BY A2X`.

The failed attempt was caused only by Local material labels `pla/petg` differing in letter case from canonical Store `PLA/PETG`. The Server parity fix was deployed with all non-material checks still strict, and a new controlled batch successfully published #620 as Product #41 / Slider #17. No further retry is pending for this incident.

## 2026-09-20 - Owner: finish A2S finance reconciliation and receipt audit
Status: `FINANCE/RECEIPT ACCEPTED / PRODUCTION VERIFIED @ a8baf281`.

The requested A2S finance/receipt slice is complete. The read-only reconciliation command and reviewer audit evidence are live on Production at `a8baf281f2a60cb4acbf301d9db32ef12a627811`; no second financial ledger or migration was introduced. Store Admin approval records reviewer through the existing order event; Website manual-payment approval records reviewer source/id in the existing immutable payment-ledger metadata. Production finance authorities are currently empty, both Phase30 and Phase50 reconciliation audits pass, and no corrective financial write was needed.

## 2026-09-20 - Owner: continue after A2R through Social, reconciliation and receipt audit
Status: `A2R ACCEPTED / A2S SOCIAL LOCAL_TESTED`.

Owner sequence is now: Instagram/SEO Social -> financial reconciliation -> receipt audit. Social work must preserve Site-first publication, Feed+Story, ALT/UTM/SEO, no unsupported free claims, and duplicate prevention; #625 revision 8 must not be reposted. Finance work must reconcile existing authorities rather than create a second ledger.

## 2026-09-20 - Owner: restore tunnel and continue A2R through Production
Status: `A2R RELEASE LOCAL_TESTED / AUTHENTICATED PRODUCTION PREFLIGHT PASS / GITHUB DEPLOY NEXT`.

Owner requested restoration of the dedicated 3DPrintHub tunnel followed by Production read-only verification, rollback backup, GitHub deployment, Payment Readiness/browser smoke, A2R closure, then Instagram/SEO Social + financial reconciliation + receipt audit. Tunnel Health and read-only Production identity/DB/migration gates now PASS. A guarded no-migration/no-payment-write A2R release runner is Local-tested; exact GitHub release SHA and rollback-backed deployment are next.

## 2026-09-20 - Continue remaining phases: payment, finance and Admin
Status: \`A2R WIP SOURCE IMPLEMENTED / LOCAL TEST NEXT\`.

Owner requested continuation after Hero/Instagram work. A2R reuses the existing Store manual-payment, Website/ZarinPal payment ledger and Business Finance foundations. First slice hardens manual-payment configuration and Admin discoverability without introducing a new DB authority or touching Production.

## 2026-09-20 - Owner: remove remaining lower slider line and publish remaining phases
Status: A2Q HERO LOCAL_TESTED / DEPLOY NEXT.

Owner screenshot marks the dark horizontal band below the Home Slicebox and requests immediate Site + Instagram SEO + remaining Phase50 delivery. Current server HTML already has no shadow node, so A2Q adds a cache-safe compatibility kill for any legacy #shadow presentation and bumps Hero assets to 50.10.0 before Production browser verification. Instagram Product publication is already externally proven on #625 revision 8 and must not be duplicated; subsequent SEO v4 work is on the Windows lineage.

## 2026-09-19 - Owner: same-identity resend must fully replace Product-owned state
Status: `PHASE50.A.2M LOCAL_TESTED / PRODUCTION NEXT`.

When a Product already published from Windows is changed and sent again, keep the existing Site Product identity but replace all Windows-owned current fields/settings: selected/finalized images, active profile matrix, weight, material/brand/color, pricing inputs/range, dimensions, stock and related publish-owned metadata. Old Variant/media state must not remain active beside the new revision. Historical rows may remain only as inactive rollback/order evidence. ACK must fail closed if any stale active Product state survives.

## 2026-09-19 - Owner: finish Product upload, enable card transfer, reclaim Host backup space
Status: `LOCAL_TESTED / GITHUB+DEPLOY NEXT`.

Owner requires Product upload to become usable now, verifies the sales/card-transfer path, and requests removal of unnecessary Host backups. Real #625 proves the receiver/Product parity path is healthy; the remaining blocker is canonical public `/media/p/` routing. Manual card-transfer checkout + receipt + admin review already exist; Production currently lacks the singleton payment configuration, so the approved settings are applied only after the route release is deployed and a fresh verified DB backup exists. Backup cleanup must retain the newest rollback plus selected milestone/recovery evidence and must report exact reclaimed space; Product media, private media, pending imports, database and environment files are never cleanup targets.

## 2026-09-19 - Owner: remove Hero frame line and prioritize mobile image
Status: `LOCAL_TESTED / COMMIT+DEPLOY NEXT`.

Owner screenshot shows an unwanted thin outer frame around the top Slicebox and an over-large mobile caption covering too much of the Product image. Required correction: no visible outer border/outline around the Hero; mobile must prioritize the Product image. Accepted implementation keeps only the short Product title overlay on mobile, hides long description/focus keyword/CTA there, and gives the image a taller 4:3 stage. Desktop Product SEO copy and Product-detail navigation remain intact.

## 2026-09-19 - Owner: finish #625 today with one pricing authority before Instagram
Status: `SERVER LOCAL_TESTED / COMMIT+DEPLOY NEXT`.

Owner requires the real #625 resend to update all Product facts and then proceed to Instagram Feed + Story. Strict parity exposed a true pricing divergence rather than accepting partial state. Server must therefore compute Desktop-managed Product pricing from the same sales-profile inputs/formula as Windows before the real republish is attempted. No parity weakening or manual price override is acceptable.

## 2026-09-19 - Owner real acceptance: #625 changes + Instagram must actually publish
Status: `ROOT_CAUSE_FIXED_LOCAL / GITHUB+DEPLOY+REAL_REPUBLISH NEXT`.

Owner confirms Product #625 is the real acceptance Product: a Screenshot was added and the Product was resent, but Site changes did not update and the combined Site->Instagram action failed. Real receipts show the Site import itself failed three times on an overlong persisted image path, so Instagram had no valid new public ACK to consume.

Acceptance is now explicit: resend #625 through the official Windows pipeline, keep the same Site Product identity, update current Product media/SEO/price/weight/material/color/Profile/Variant facts, preserve exact SEO image basenames and verify public bytes. Only then publish Instagram feed + companion Story. Instagram feed must keep Product primary image first, use verified current Product media only, include semantic caption, per-image ALT, relevant limited hashtags, tracked Product purchase URL and explicit nationwide shipping across Iran; no invented facts or unsupported tagging.

## 2026-09-19 - Owner request: larger Hero, homepage Product SEO/link and complete Republish
Status: `LOCAL_TESTED / DEPLOY+REAL_REPUBLISH NEXT`.

Owner requires the new Slicebox to be materially larger, remove the excessive empty visual gap, show SEO-relevant Product copy on the homepage, and navigate to Product detail when the Product is clicked. Same-identity resend from the Windows app must update the existing Site Product rather than creating a second identity and must synchronize/verify images, SEO image names, price inputs/range, weights, materials, brand/manufacturer, colors, dimensions, print time, Profiles/Variants and SEO/content. A publish may not be reported successful merely because the Product URL is HTTP 200.

Real acceptance candidate is Catalog #625 -> Site Product #39. After deploying the receiver fix with fresh rollback evidence, take fresh Local Catalog + Production MySQL/Product-media backups and re-publish this exact identity once; require read-back parity and public browser verification.

## 2026-09-19 - Owner priority: publish the site now through the permanent reverse tunnel
Status: `LOCAL_TESTED / DEPLOY NEXT`.

Owner requires the homepage top slider to use the requested Tympanus Slicebox Example-4 presentation and requires the Product edit 504 to be fixed before more social publishing. Host access must use only the dedicated 3DPrintHub reverse tunnel, never cPanel edits or another project's tunnel. The release is intentionally narrow: Example-4 Hero plus Product Admin Variant-inline removal, with no schema/payment/Windows workflow expansion. Local regression is green; GitHub-first guarded deployment and Production verification are next.

## 2026-09-16 - Owner request: fully replace top Hero and make Windows republish-ready
Status: `HERO PRODUCTION_VERIFIED / STORE EMPTY / WINDOWS REPUBLISH READINESS NEXT`.

The public top Hero is now the standalone A2J Slicebox-style runtime rather than the old engine plus an added effect. Acceptance on Production requires exactly four safe source-backed slides, no legacy Hero JS, real desktop 3D cuboids, mobile fallback with no overflow, no broken images/errors and no Product-detail CTA while the Store is intentionally empty. All of those gates now PASS on Production source `859b9e77...`.

The empty Store is deliberate and must remain empty until the owner intentionally sends Products/images from the Windows Catalog Center. The next request gate is therefore the Windows operator path: verify the canonical Windows repo/Catalog DB/backups/receiver readiness, relaunch the exact tested Qt runtime, and prove a controlled same-identity resend/update before widening publication. Do not deploy the broader canonical/A3/payment branch merely to satisfy the Windows runtime request.

## 2026-09-15 - Owner client-handoff request: empty Store, finish prior app changes, replace stale Hero and publish
Status: `LOCAL_IMPLEMENTED + TESTED / GITHUB+PRODUCTION NEXT`.

Owner requires the client-facing site to stop showing the old Product catalog, all previously requested Windows publishing changes to be checked rather than assumed, and the visibly stale top slider to be replaced with the professional 3D implementation before handoff. Accepted execution order is GitHub-first and rollback-safe: deploy the tested source, create and verify fresh Production source/environment/static/MySQL/Product-media backups, run exact reset preflight, remove only eligible imported Store Products, preserve source assets/master data/Portfolio/Hero/history, then verify an empty Store plus the new live Hero in a real browser. Site→Instagram remains Site-first and cannot be claimed live until Professional Instagram credentials are configured.

## 2026-09-14 - Owner request: restore Published Products and real Product images in the Windows app
Status: `LOCAL_TESTED / COMMIT+PUSH+FOREGROUND ACCEPTANCE NEXT`.

Owner requires the `Sent / Published` workspace to continue showing Products already sent to the Site even when they have new Local edits, and Product image galleries must show the real downloaded/finalized files rather than dozens of broken placeholders generated from historical source URLs. The gallery should be compact and usable. The accepted implementation keeps dirty published Products visible while separately queueing republish, displays factual local files including legacy numbered media, protects unmapped compatibility files from mutation, and preserves the strict modern SEO/publish media contract. Real Catalog evidence and 77/77 related regressions PASS.

## 2026-09-14 - Owner sales-start request: expand only genuinely orderable Products
Owner requested that products/site stay current and sales begin immediately. Current accepted sales set is Site Product #16 (#628), #17 (#634), and #18 (#62). Continue widening only after strict Profile/media/license/orderability/Cart gates; do not expose Product #19 (#84) as sellable while its selected black-matte inventory is zero, and do not guess missing facts for #43.

## 2026-09-14 - Immediate sales truth
Owner wants current Products/site and immediate selling. The implementation must prefer a smaller actually-orderable catalog over public Products whose Cart is disabled. #62 is eligible for factual repair; #84 stays off Store until its selected black-matte filament has real stock; #43 remains blocked on factual Material/Color.

## 2026-09-14 - Start selling with current Products/site kept live and trustworthy
Owner priority is immediate sales start with Products and site kept current. Execution rule: widen publication only when Product pages, media, canonical Profile/Variant mapping, price and real customer Cart are all verified. #628/#634 are accepted sales-ready; #62/#84 require Profile repair + republish after ERR-49-135; #43 must not be completed by guessing missing Material/Color.

## 2026-09-14 - Start real sales publication
Owner requested direct continuation toward selling. Implemented bounded production publication after the owner-license parity hotfix: #628 and #634 are now publicly orderable and browser-verified. Remaining explicitly ready candidates are #43/#62/#84 and must still pass fresh factual stage/media/readiness gates before publication; do not widen beyond the passing subset automatically.

## 2026-09-14 - Start selling with bounded real Product publication
Status: `IN_PROGRESS / OWNER-LICENSE HOST PARITY LOCAL_TESTED`.
Owner requested continued development through direct Host access so the site can start selling. The current bounded publication blocker is ERR-49-131: Host must honor the repository's existing explicit owner source/license approval without falsifying source license evidence. Hotfix is Local-tested; next is guarded GitHub-first Production deployment and exact retry of Products #628/#634 before widening the sellable catalog.

## 2026-09-14 - Professional 3D slider + Product site-send issue Production-verified
Status: `TECHNICAL_GATE_PASS`.
The owner-reported regressions around the old/unprofessional slider and Product site-send path are now verified on Production: the managed Home Hero uses the new seven-slice A2I 3D transition on desktop with safe mobile fallback, and the controlled Product #63 is published as Site Product #15 with strict ACK, public Product-owned WebP media, canonical Variant selection and working Cart form wiring. No uncontrolled bulk publish has been started.
## 2026-09-14 - Continue current 3DPrintHub development from repository truth
Status: `IN_PROGRESS`.
The active requested continuation is to finish the professional 3D Hero/public Product publishing path from the verified repository state, not from chat memory. The immediate delivery gate is the combined A2I Hero + ERR-49-125 Bridge public-media Production promotion followed by Product #63 selector/cart/strict-ACK acceptance before any bounded bulk publication.
## 2026-09-13 - Controlled Product publish acceptance follow-up
Owner requested uninterrupted continuation through the first real Product acceptance. Product #63 is the controlled candidate. Current blocking defect is narrowed to Bridge public-media serialization; Local fix is tested and must be GitHub-deployed/Production-verified before final selector/cart/ACK acceptance. Multi-product publish remains intentionally locked until this Product passes end to end.
## REQ-50-032 - Professional Storefront product showcase and selected-price hierarchy
Date: 2026-09-13
Status: `LOCAL_TESTED / GITHUB+PRODUCTION NEXT`.

Acceptance: Home Hero must prioritize the Product image and keep editorial copy spatially clear across desktop/tablet/mobile; selected configurator price must be visually unambiguous while remaining sourced from the canonical real ProductVariant; the one-time theme chooser must not obscure the Product by default but must remain keyboard-accessible and retain existing choices/persistence. No pricing/business/migration authority may move into presentation JS/CSS. Local responsive/browser gates PASS; Production remains on the prior verified source until guarded GitHub-first deployment.

## 2026-09-13 - REQ-50-031/030 verification checkpoint
Reverse management transport is E2E verified and active at Windows loopback `22024` -> Host bridge `22224`; authenticated Production identity/worktree/audit pass at `d7cf71d...`. Phase50.A.2G is Production verified. Remaining request acceptance is one controlled real Product Windows-to-Site publish with strict ACK, finalized SEO WebP, Product/Profile/Variant, public page/media and cart verification.

## REQ-50-031 - Direct shared-Host management through proven reverse tunnel transport
Date: 2026-09-13
Status: `E2E_VERIFIED / ACTIVE OPERATIONS TRANSPORT`.

Required behavior: reuse the proven Asal shared-cPanel pattern instead of requiring inbound Host SSH. Host runs an authenticated loopback-only command bridge, opens outbound SSH/443 to the owner Windows PC, and exposes only project loopback `22024`. 3DPrintHub uses `PrintHubTunnel`, Host bridge `22224`, Windows public endpoint `37.255.236.184:443`, and Host source restriction `89.39.208.237/32`. Secrets stay outside Git/chat and transport never bypasses GitHub-first deploy, backup/rollback, migration or Production verification gates.

## REQ-50-030 - Publish-ready Product media + professional responsive ordering wizard
Date: 2026-09-12
Status: `PRODUCTION_VERIFIED / ONE CONTROLLED PRODUCT ACCEPTANCE NEXT`.

Acceptance: only finalized current SEO WebP media can become Ready; exact WebP filename/bytes must survive Windows-to-Batch-to-Host; changed explicit media refreshes the existing Site identity while identical bytes remain idempotent; desktop_product_id identity is stable from first import; customer ordering remains size -> color -> compatible material -> print quality with professional progress/guidance, keyboard/touch accessibility, mobile/tablet/desktop responsiveness and native canonical Variant fallback. Server price/stock/weight/time remain authoritative.

Local evidence: Catalog 10/10 PASS; Django 16/16 PASS; Node 8/8 PASS; Playwright responsive suite PASS; compile/check/no migration drift/diff check PASS; A2G deploy runner syntax/no-migrate/exact-delta PASS. Production is verified at `d7cf71d...`; authenticated audit/readiness/public A2G gates PASS. One controlled Product acceptance is required before bulk publication.

## REQ-50-029 — Customer guided Product configurator`r`nDate: 2026-09-12`r`nStatus: `PRODUCTION_VERIFIED`.

Required behavior:
- customer chooses size → color → compatible material → print quality instead of reasoning about internal Profile/Variant rows;
- each next choice is restricted only by valid upstream choices;
- changing upstream state clears incompatible downstream state;
- unavailable combinations cannot enable cart;
- duplicate combinations require an explicit canonical final Variant instead of silently choosing the wrong brand/profile;
- server/API price, stock, material, quality, weight and print time remain authoritative;
- native Variant selector remains usable when JavaScript/API enhancement fails;
- mobile layout remains usable without horizontal overflow;
- no new migration or parallel commerce model.

Local acceptance: Node 8/8, Django 15/15 and Playwright desktop/mobile/cart/fallback/stock/ambiguity/>100 PASS; no migration drift.
Production pre-deploy acceptance: live Bridge/readiness on 2026-09-12 reports MySQL ready with Store 0036–0042 + Website 0024 applied and no blockers; canonical Windows gate on 38458ce... passed 139 + 34 + 68 tests. Deployment is intentionally no-migration from verified Host baseline e12fdaf....
## REQ-49-097 — Recover Production safely from a partially executed MySQL 0039
Date: 2026-09-02  
Status: `IMPLEMENTED + REAL MYSQL PROBE PASS / HOST EXECUTION NEXT`.

Required behavior after the Production 1060 duplicate-column stop:
- do not fake migration 0039;
- do not blindly rerun old 0039;
- do not restore the whole DB unless current partial state cannot be reconciled safely;
- first verify migration recorder and exact physical columns;
- preserve the two valid pre-migration rollback dumps;
- create a fresh backup of the CURRENT partial DB before repair;
- correct historical duplicate ownership of ProductVariant support weight;
- safely reuse already-created prefix columns if the Host matches the observed failure boundary;
- apply only the exact remaining 0039–0042 plan;
- require receiver readiness, collectstatic, restart and public/Bridge verification before Product publishing.

Verification: `66e940e6e659f86e3783d78d091b3ff00acbf5aa`; Product Admin/MySQL `33666085743` PASS; Single Active AI `33666085841` PASS.

## REQ-49-096 — Resume Production safely after source promotion but before migrations
Date: 2026-09-02  
Status: `IMPLEMENTED + CI PASS / HOST RESUME NEXT`.

Required behavior:
- recognize that Production source already moved to `b372586a...`;
- do not pretend the old `198fa8e...` deploy baseline is still checked out;
- preserve/reverify the valid pre-migration rollback backup;
- restore ordinary Django startup even when optional AI transport is unavailable;
- install exactly the dependency declared by target requirements;
- take a fresh DB backup before migration;
- require the exact pending migration plan;
- then migrate, collectstatic, restart and verify receiver/public endpoints;
- no bulk Product publish until one end-to-end Product succeeds.

Verification: `ccd1b98997a8dd0c8389ccbe2b6c78b83dd7f176`; Product Admin `33663316332` PASS; Single Active AI `33663316324` PASS.

## REQ-49-095 — Backup helper must work before source promotion from an external backup directory
Date: 2026-09-02  
Status: `IMPLEMENTED + CI PASS / DEPLOY RETRY NEXT`.

Required behavior:
- backup helper remains outside the live repository before ff-only promotion;
- Django settings import must not depend on script location or shell cwd;
- exact Production project root is explicit and validated;
- no source promotion until MySQL backup is real gzip + checksum verified.

Verification: `2016b84ee1b053e792ceb44ede516b3d7a2dea7e`; Product Admin `33661199115` PASS; Single Active AI `33661199159` PASS.

## REQ-49-094 — Production receiver deploy must stop unless MySQL backup is a real verified gzip
Date: 2026-09-02  
Status: `IMPLEMENTED + CI PASS / DEPLOY RETRY NEXT`.

Accepted behavior:
- no source promotion before a valid MySQL rollback artifact exists;
- backup suffix alone is insufficient;
- mysqldump bytes must pass through a real gzip encoder;
- gzip magic, dump signature, full `gzip -t` and SHA256 must all pass;
- partial/invalid backup stops deployment;
- failed backup evidence is retained rather than silently reused;
- retry uses a new timestamped backup directory.

Verification: `3b6254bf7700bb26b4af63d21e31e56e7700877c`; Product Admin CI `33659707983` PASS; Single Active AI `33659707957` PASS.

## REQ-49-093 — Make the Site/Host ready to receive Products from Catalog Center
Date: 2026-09-02  
Status: `IMPLEMENTED + CI PASS / HOST READ-ONLY AUDIT NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- move focus from the now-usable Windows Crawl/Product repair to the Site and Host;
- make the website receiver reliable enough that selected ready Products can be sent from Catalog Center;
- do not upload a Product into a Host that is missing migrations/schema/storage/prerequisites;
- keep the mature Batch/FTP/Bridge/public-verification workflow rather than inventing a second publishing system.

Acceptance implemented:
- authenticated live receiver-readiness endpoint;
- Desktop checks receiver before any FTP;
- exact blockers include migration/schema/storage/token/prerequisite state;
- Bridge connectivity remains separately visible;
- repository-owned Host read-only audit verifies real Production before deploy;
- current pending migration chain is explicitly known but not assumed applied;
- no Production change before fresh audit/backups.

Evidence: Site `33652584032`, Variant/Profile `33652583964`, Host-audit contract `33652996666`, Qt `33653229142`, Single Active AI `33653229219`, Portable `33653229400` PASS. Final code checkpoint `62ce5c3393a888cc1a027e4ca6bbb88f189bc845`.

## REQ-49-086 — Adaptive Product recovery + visible acquisition diagnostics
Date: 2026-09-02  
Status: `IMPLEMENTED + WINDOWS CI/PORTABLE PASS / OWNER LOCAL REAL-SOURCE QA NEXT`.

Acceptance implemented:
- discovering a Crawl URL/Preview does not claim full Product success;
- runtime logs method, source/external id, Product data/image evidence, failure reason and method transition;
- unusable Product data or no local image moves to another distinct mature method;
- aliases are not counted as fake additional retries;
- a successful method becomes first choice for later Products in that batch;
- after all real methods fail, later selected rows stay untouched instead of all becoming failed;
- invalid Product identities stop similarly;
- operator content/pricing/publish and mature Source Refresh contracts are preserved.

Verification: `bf1fafdb38233a23e13a5715ffac72f772412005`; Qt `33644903042`, Single Active AI `33644902970`, Portable `33644902962` PASS; dedicated 27-test suite and 235 portable regressions PASS.

## REQ-49-092 — Bulk recover incomplete Crawl Product data and images
Date: 2026-09-02  
Status: `IMPLEMENTED + GITHUB CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- select many incomplete permanent Crawl rows at once;
- choose 5 or 10 Product images;
- use already-available DB/local images when sufficient;
- otherwise revisit the Product URL and recover title, description and images;
- do not require manually opening every Product URL;
- previously-collected-but-broken identities must be repairable without being permanently skipped by the terminal ledger.

Acceptance implemented:
- `انتخاب ناقص‌ها`;
- 5/10/20 image target;
- `بازیابی دیتا + عکس`;
- local reuse before network;
- forced explicit recovery bypasses terminal skip only for the operator-requested recovery action;
- existing Product refetch uses safe mature merge;
- URL-slug readable title fallback.

Verification: runtime `cf73f841418aac2eec1b78e0dbd682ceb2d3fef5`; Qt `33637452385` PASS; Portable `33637452243` PASS; 227 regressions.

## REQ-49-091 — Permanent Crawl inventory must show recent and historical images consistently
Date: 2026-09-02  
Status: `IMPLEMENTED + GITHUB CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner evidence:
- permanent inventory shows images for some rows but not many recent rows and some historical rows;
- recent `new` identities need visual listing Preview before full receive;
- historical rows with already-downloaded files must reuse every mature storage variant.

Acceptance implemented:
- exact and mature refetch/source-refresh folders are resolved read-only;
- lazy MakerWorld listing image attributes are captured for Preview;
- same Search can be rerun to backfill empty Preview evidence without duplicate identities;
- local image count remains based on real files.

Verification: runtime `016e84ab98d2e5577633833cbc87cb96824dbbf0`; Qt `33632062812` PASS; Portable `33632062880` PASS; 223 regressions.

## REQ-49-090 — Show already-downloaded Crawl images and repair overlapped numeric inputs
Date: 2026-09-02  
Status: `IMPLEMENTED + GITHUB CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- in Add Products / Crawl, show images that were already downloaded by the previous Catalog Center instead of reporting no Preview;
- reuse the previous program's real storage path rather than download the same images again;
- show `N عکس دارد` below each item;
- fix the overlapping requested-count and per-Product image-count numeric controls.

Acceptance implemented:
- verified mature image storage under `D:\projects\3dprinthub-catalog-manager\collected\<source>\<external_id>\images`;
- Qt reads mature local images directly even when the Crawl row is not linked to a Product id;
- `seo_images` is preferred when available;
- legacy source-code casing no longer hides matching Product rows;
- real local image count is visible in Crawl cards/table and single-item live review;
- no image re-download or destructive data move is needed;
- numeric spinboxes are LTR, centered, width-bounded and safely padded from arrow buttons.

Verification:
`a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`; Qt `33628825851` PASS; Single Active AI `33628825772` PASS; Portable `33628825715` PASS with 221 release tests.

## REQ-49-089 — Restore visual Crawl review, multi-select transfer and safe Product image/data recovery
Date: 2026-09-02  
Status: `GITHUB_UPDATED + WINDOWS CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- Crawl/Add Product must show Product images instead of text-only identities;
- every card must expose how many images are available/saved;
- while collecting a Product the operator must see image progress such as 3/5, 4/5, 5/5 and then move to the next Product;
- each new Search must clear the prior Search result area and show only the current Search candidates;
- multiple candidates must be selectable together for add/reject operations;
- selected collected Products must actually route into the Products workspace;
- persistent Crawl inventory must remain visual, not hide older products or thumbnails;
- Product editing must include an explicit action to fetch more source data/images from the Product link;
- source recovery must not overwrite operator-owned Persian content, price or publish state;
- controls must be task-focused and readable rather than a dense row of long labels;
- the app must visibly identify the current 3I.52C shell instead of showing the stale 3I.48 phase footer.

Acceptance implemented:
- current-search icon/card gallery with stable Preview thumbnails and image-count copy;
- selected collected Product exposes its real local image strip plus total/local-displayable image counts;
- long receive actions use compact labels with explanatory tooltips;
- new Search clears prior live cards;
- per-image acquisition progress callback;
- explicit MultiSelection + select-all/clear + selected-count state in current Search and persistent inventory;
- bulk selected transfer returns Product ids and navigates to Products;
- persistent inventory reuses candidate/legacy Preview title and thumbnail;
- Product image/source stage exposes `دریافت داده و عکس بیشتر از لینک محصول`;
- safe recovery updates source data/images and preserves operator title/description/final price/sale approval/publish decision.

Verification:
- Qt6 run `33625988684` PASS;
- Single Active AI `33625988674` PASS;
- Windows Portable `33625988663` PASS after correcting its Qt dependency boundary;
- portable regression gate 218 tests PASS;
- final runtime/CI checkpoint `f43c7aa464948832ba349543f94c94498490ab25`;
- Production untouched.

Owner Local foreground acceptance is still required before this request can be marked ACCEPTED.

## REQ-49-088 — Site fallback Product authoring, shared low-cost Persian AI and safe bidirectional Windows sync
Date: 2026-09-02  
Status: `IMPLEMENTED + GITHUB CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- the Site must remain operable when the Windows application is unavailable;
- Product can be added/edited directly on Site, including the same pricing/Profile/Variant authority;
- Host gets the same Product AI method with a cheap/free Persian-capable model policy;
- AI implementation experience is collected under a root `ai/` folder for controlled reuse in other projects;
- later Windows work must reconcile Site edits rather than overwrite them.

Acceptance implemented:
- Site Admin reuses canonical Product/ProductCatalogProfile/ProductVariant, not a duplicate commerce store;
- shared Host AI reuses mature Structured + semantic validation, prefers a verified exact free Persian Structured model, then a bounded low-cost fallback;
- variable OpenRouter routers are not accepted as the final Product model;
- AI is Preview-before-Apply and cannot mutate operator-owned price/stock/material/color/license/factual production data/publish state;
- Host keys remain environment-only;
- Windows can explicitly pull Site Product changes through Bridge;
- newer Site revisions overwrite only clean Local mirrors; dirty Local edits produce an explicit conflict;
- Site-only Products are mirrored as non-publishable Local records until source identity is established;
- republish verifies the live Site revision before Batch packaging and fails closed on mismatch;
- full Pricing/Profile payload needed for this contract round-trips through Bridge.

Evidence:
`33619876564`, `33619876411`, `33619876317`, `33619558467`, `33619558562` PASS. Tested source: `6d19bed7659b9ca4cd54ff1ffd1323ec423bea6a`.

Cross-project note:
`ai/README.md` and `ai/PLAYBOOK_FA.md` are the canonical reusable policy/playbook. Other repositories must still be updated only after reading and verifying that repository's own `AGENTS.md`, architecture, secrets and tests; this change does not silently modify unrelated repositories.

## REQ-49-087 — Finalize Windows Product/Crawl/Profile/Filament parity and matching Site Filament management
Date: 2026-09-02  
Status: `IMPLEMENTED + WINDOWS/SITE CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`.

Owner request:
- keep the mature Windows Catalog workflow but finish the Product image/source/Crawl usability gaps;
- pasted MakerWorld links must not run under a stale GrabCAD Source;
- create a usable default Profile when source weight/time/dimensions/material evidence is incomplete;
- default production fallback is 100 g model + 50 g support + 60 minutes;
- match all active PLA/PETG-family Filaments for that fallback instead of one hard-coded offer;
- manage Filaments, Materials, Brands and Colors as separate reusable entities;
- Brand/Material/Color must be selected from managed registries inside Filament edit;
- add optional descriptions and Material reference price/kg;
- keep Site Admin concepts aligned with Windows;
- reuse the existing authenticated Filament Bridge rather than create a new sync architecture;
- keep pricing authority and Production safety unchanged.

Acceptance:
- Product source-page action and larger image review remain available;
- multi-image selection/bulk actions remain intact;
- MakerWorld URL auto-selects MakerWorld and live receive/discovery results are visible;
- explicit `پیش‌فرض` Profile is created only when source facts cannot create a usable source-grounded Profile;
- all active PLA/PETG-family Filaments are included, unrelated materials excluded;
- registry rename propagates to assigned Filaments or fails before mutation on collision;
- Filament descriptions survive list/edit round-trip;
- selected/full Site Sync uses the mature Bridge and does not require FTP credentials;
- full reconciliation can deactivate Site rows that are inactive locally;
- Site persists FilamentBrand and optional descriptions;
- Material Admin keeps price/kg and production rates;
- Windows Qt, Bridge/Admin, migration-drift, Single Active AI and portable gates pass;
- Production stays untouched until owner Local acceptance and Host audit.

Verification:
`33611776817`, `33611776806`, `33611776891`, `33611936196`, `33611936216` PASS.

## REQ-49-086 — Multi-product ready/publish workflow and site-equivalent Slider/Admin controls
Status: `IMPLEMENTED / GITHUB CI TESTED / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`

Owner request:
- from Products, select several Products at once;
- give only complete Products an explicit `آماده انتشار` state;
- publish multiple selected-ready Products in one operation;
- after a verified successful site publish, move them automatically into the existing Published area;
- keep failures outside Published and show the reason;
- expose site-relevant software/Product/Profile/Slider controls in Django Admin;
- make Slider controls on Site equivalent to the mature Windows controls;
- apply the project’s registered UI/UX book-derived task-first/progressive-disclosure rules to the Admin layout without inventing a second settings model.

Acceptance:
- factual Stage readiness is checked before `upload_ready=1`;
- publish uses the existing Batch8.5 → FTP → Bridge → public HTTP verification path;
- only strict ACK + Store visibility/public verification can produce `workflow_status=uploaded`;
- Gallery/Table visibly distinguish ready vs published;
- successful Products appear under `ارسال / منتشرشده`;
- ProductCatalogProfile and HomepageHeroSlide share the existing persistent Slider fields and optimistic revisions;
- Slider media/composition/responsive/motion/SEO fields round-trip in both directions;
- secrets are not copied into the web Admin;
- no duplicate Product/Slider database is created;
- Windows Qt, Django Admin, no-migration and launcher regressions pass before Local QA.

Verification:
`33596830380` PASS; `33596830268` PASS; `33596562467` PASS.

## 2026-09-01 — Professional specialist store + owner Local 3I.47 failure

Owner requirements:
- 3DPrintHub must present as a professional specialist 3D-printing store, not a generic template;
- use the owner's `webdesign1` / File Library design references for architecture, Persian typography, layout, spacing, effects, responsive behavior and SEO;
- prioritize sales confidence, technical product evaluation, material/size/production clarity and a strong custom-order path;
- keep Product/Admin/Catalog management task-oriented, tabbed and readable rather than long scroll/control walls;
- use 3D only when it improves product understanding and never at the cost of initial performance;
- preserve current Django/business/pricing authority; framework-specific book examples are reference patterns, not migration instructions.

Owner Local evidence:
- Phase49.3I.47 pull to `946b8594...` was clean;
- Local gate then stopped before tests with Windows PowerShell 5.1 `ParserError` on one non-ASCII runner label;
- requested outcome is a corrected, tested GitHub runner before rerunning Local acceptance.

Repository response:
- ERR-49-088 ASCII/PS5.1 runner repair implemented and Windows CI tested;
- professional source-grounded design standard registered in `docs/PROFESSIONAL_COMMERCE_DESIGN_ARCHITECTURE.md`;
- Production remains blocked pending owner Local acceptance.

# PROJECT REQUESTS

## REQ-49-085 — Fast progressive Product/Crawl loading + full pre-Qt acquisition controls
Date: 2026-09-01  
Status: `IMPLEMENTED + WINDOWS CI PASS / OWNER LOCAL QA NEXT`

Owner requires:
- Product Gallery to open quickly with roughly 5 columns × 10 rows, then load more while scrolling;
- Windows-style detail/table view to load about 20 rows first and append later rows;
- Crawl inventory to progressively expose all records actually present in SQLite rather than hiding or dropping old collected items;
- new Qt acquisition page to retain the working options/actions from the versions before the visual rewrite;
- database access to become genuinely lighter/faster rather than loading all data and merely hiding it;
- bulk/selection/archive/reject/restore behavior to keep working with the paged UI.

Implemented at code checkpoint `a659155da4a4a41e01e926b2ac1263a1756c24e6`; Windows runs `33500317538`, `33500317554`, `33500317788` PASS. Production untouched.


## REQ-50-028 — Qt Product AI semantic repair, final SEO WebP, persistent Crawl inventory and lifecycle UX
Status: `IMPLEMENTED / WINDOWS CI + PORTABLE PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`

Acceptance:
- OpenRouter exact selected models may use either verified strict Schema or verified JSON mode; JSON-mode Product output must still satisfy the exact local schema;
- transient TLS/connect failure receives only bounded retry with no infinite loop or silent model switch;
- obvious semantic translation failures are rejected before persistence;
- `AI همه مراحل محتوایی` can deliberately repair previously finalized AI-owned content without changing operator-owned price/Profile/Filament/license/publish state;
- final selected images use physical SEO WebP filenames and metadata, not just database-only SEO labels;
- Product list visibly distinguishes lifecycle and SEO readiness;
- Products support multi-select archive, reversible reject and restore;
- all existing persistent Crawl identities are visible from Qt and support selected add/reject/restore;
- rejected Product/Crawl identities remain durable so routine crawling does not silently re-add them;
- Stage 6 numeric inputs are easy to type directly;
- all version/manifest/launcher contracts agree on 8.9.10;
- Windows Qt, Single Active AI, modern acquisition and portable build gates pass before owner Local QA.

Verification:
`33488996741`, `33488996767`, `33488996802`, `33489296415`, `33489296349` PASS.

Remaining acceptance:
owner Local foreground QA on the final documentation HEAD. Production remains untouched.


## REQ-49-084 — Product AI must survive blocked Link acquisition and prove generated data was actually applied
Status: `IMPLEMENTED / GITHUB WINDOWS CI+PORTABLE PASS / OWNER LOCAL FOREGROUND RETEST NEXT`.

Acceptance:
- a MakerWorld 403 in Link mode must not make every OpenRouter model appear broken;
- the failed direct HTTP request must not be repeated unchanged;
- if the Product already has valid crawled/saved source facts, AI continues with those facts and visibly states that Link fell back to saved data;
- if no usable saved facts exist, stop with a clear source-data error instead of a Provider/model error;
- Stage AI does not call source/Provider when the scoped stage is locked or has no AI-owned work;
- AI never says a field changed merely because `update_product` was called; persisted SQLite values are re-read and verified;
- operator-owned Filament/material/color/price/stock/publish choices remain untouched;
- variable `openrouter/auto*` routers, including `openrouter/auto-beta`, cannot be Product defaults;
- exact Product-safe models remain usable.

Evidence: code `0c67fa30493d100b99ec37314586e0491ecbcda5`; runs `33409112402`, `33409112322`, `33409112381`, `33409112367` PASS.
Production/Host remain untouched.

## REQ-49-082 — Product-safe OpenRouter model selection and strict Structured output
Status: `IMPLEMENTED / GITHUB CI PASS / OWNER LOCAL RETEST NEXT`.

Acceptance:
- “connected” must not imply Product suitability;
- Product AI only accepts text-capable OpenRouter models with verified native Structured JSON support;
- media/music/audio/video/image/embedding/rerank/moderation models are not shown in Product-oriented filters;
- Tools-only models do not receive JSON✓;
- coding-specialist models are rejected for Product Persian translation/SEO;
- OpenRouter Product Structured calls use strict JSON Schema and require compatible endpoints;
- no prompt-only JSON fallback is allowed for OpenRouter Product work;
- selected model identity remains exact and no hidden cross-model fallback is introduced;
- live free/Persian/cost information remains visible;
- active model capability is stored as non-secret metadata so ordinary Product execution does not need a hidden model scan;
- existing fail-closed Product title/SEO validation remains authoritative.

Evidence: code `0421bccff040ced53513625af95d05e0c8c27a9a`; runs `33399095190`, `33399095198`, `33399095224` PASS.


## REQ-49-042C3 — Restore Add Product/Crawl legacy workflow and production-grade AI Provider diagnostics
Status: `IMPLEMENTED / GITHUB CI PASS / OWNER LOCAL FOREGROUND QA NEXT`.

Acceptance now implemented:
- visible Add Product/Crawl route with Automatic, Search/Listing, Category URL, Site Crawl and Direct Product modes;
- Classic repeated-Search continuation preserved alongside Hybrid structured-first acquisition;
- Product/image limits, source/query/start URL, retry/reset/progress and rich Product receive;
- live model list including free models, internal Persian suitability label, structured capability hint and Provider price metadata;
- filters for recommended, all, free, Persian and Structured/JSON models;
- real Persian structured Product probe keeps the exact selected Provider/Model;
- stage/all-content AI execution shows estimated cost before approval;
- AI/Crawl failures surface diagnostic dialogs with copyable details;
- no hidden model scan inside simple connection test;
- one shared Single Active AI authority remains intact.

Evidence:
- source checkpoint `ba3d1358d91aa78719f618630c290abf97ee8427`;
- Qt/Crawl/AI run `33394215803` PASS;
- Single Active AI run `33394215742` PASS;
- Production/Host/Django migration untouched.


## REQ-49-080 — Preserve the old Search-Link crawler and expose a stronger acquisition engine in Qt
Status: **IMPLEMENTED + WINDOWS_CI_TESTED / OWNER_LOCAL_FOREGROUND_QA_NEXT**

Requested:
- keep the mature old workflow where the operator gives a main Search/Listing link and later runs continue farther from that same link;
- do not lose the old browser crawler while modernizing the application;
- add a stronger/faster method when available;
- move crawling/scraping/data receive into the new Qt application with visible controls;
- apply useful techniques from the supplied scraping/GUI/FastAPI references without breaking the proven database/business contracts.

Delivered:
- `Classic` strategy preserves Search-Link + browser continuation and permanent terminal-identity skip;
- `Hybrid` strategy prefers robots-aware pooled HTTP/Sitemap + incremental freshness/unseen discovery and only falls back to Playwright when structured/static acquisition is insufficient;
- single Product direct receive and batch Listing receive;
- rich Product facts: source title/description, author, license, category/tags/specs/snapshot and bounded selected images;
- Product count + image count controls;
- start/progress/safe-stop/reset-failed/recent-run UI;
- Qt worker execution rather than blocking the event loop;
- the same Catalog SQLite, crawl ledger, 3I.43–45 transport/intelligence and source-specific fallbacks remain authoritative.

Code checkpoint: `3f7038b52723aa2b70cd12d4c1a617c50d0ad4d8`.

The first owner Local gate reached the Playwright smoke only after repo/backup/dependency guards passed; its failure was ERR-49-081 PowerShell probe quoting, not a crawler failure. A repository-owned corrected Local gate is now available.

Safety:
public/respectful acquisition only; robots and Retry-After remain enforced; no CAPTCHA/auth bypass, proxy evasion or live-site stress benchmark; Production/Host/Django migrations untouched.


## REQ-49-079 — Restore mature Catalog Center capabilities in the Qt application
Status: **IMPLEMENTED + WINDOWS_CI_TESTED / OWNER_LOCAL_QA_NEXT**

Requested:
- Filament add/edit;
- Product descriptions and sorting;
- image size/dimensions/SEO metadata;
- Persian + source/English titles;
- site category dropdown;
- red/pending/green stage readiness;
- Profile builder for multiple production weights/times/support × many Filaments/colors/prices per size;
- full Content/SEO;
- Source/License/Specs;
- homepage slider controls;
- mature Product AI source-mode actions;
- AI Provider/Model/key/test/default settings including AvalAI and Gemini;
- Site connection settings.

Result:
all requested surfaces above are implemented on the Qt shared-kernel path and pass Windows CI `33369749205` at code checkpoint `c3b0105eaa6c6141eb6d6d8463a96d547101564c`. Dedicated Single Active AI `33369749123` also passes.

Still separate:
Phase42C live Scan/Crawl/Acquisition controls and Phase42E packaging/default-launcher cutover remain open. Production is untouched.


## REQ-49-079 — Full Legacy capability parity on Qt6 through an object-oriented application kernel
Status: `IN_PROGRESS / 42B1 GITHUB+WINDOWS CI PASS / OWNER LOCAL QA NEXT / PRODUCTION NOT TOUCHED`

Owner acceptance/feedback:
- Qt6 shell, menus and overall presentation direction are accepted;
- the text-only Qt Product list and read-only Wizard are not sufficient;
- all mature Catalog Center capabilities must be migrated rather than discarded;
- Products must again have folder/card-style image presentation and direct edit flow;
- every major subsystem must expose one reusable object-oriented Core/Engine owned by the application kernel;
- AI in particular must have one shared engine object used by every caller, not separate per-screen AI implementations;
- current mature Stage workflows, locks, history, image pipeline, Filament/pricing/Profile logic, crawl/discovery and publish contracts must be wrapped/reused rather than rewritten in parallel.

42B1 implementation:
- ApplicationKernel/CoreRegistry;
- Product/Image/Filament/Acquisition/Publish/AI cores;
- Qt Product gallery + local image preview;
- real Stage-1 title/category edit + explicit unlock;
- Stage-3 local image gallery;
- Qt CI `33319343447` PASS;
- Single Active AI `33319343464` PASS.

Next acceptance target is 42B2 Stage-2 full operator parity.


## REQ-49-078 — Apply new GUI/FastAPI/web-scraping books to the application and acquisition stack
Status: `IMPLEMENTED THROUGH 3I.45 + QT42C / WINDOWS CI TESTED / OWNER LOCAL FOREGROUND QA NEXT`

Requested:
- deeply review the newly supplied books;
- update development methods and commands using current best practices;
- improve speed, stability, quality and maintainability;
- improve web discovery/crawling/data extraction;
- update database structures where useful;
- keep a strong, comprehensive, wizard-driven desktop application.

Applied now:
- knowledge index for GUI/FastAPI/scraping;
- current official-doc verification for version-sensitive techniques;
- Phase49.3I.45 incremental Sitemap intelligence;
- Catalog discovery metadata ledger;
- freshness/unseen prioritization;
- preserved public/respectful acquisition policy;
- Qt42C Classic old Search-Link continuation + stronger Hybrid structured-first acquisition;
- rich Product receive, visible progress/safe stop, bounded image count and persistent continuation/queue state.

Not interpreted as permission to:
- replace Django Production with FastAPI without an explicit architecture gate;
- bypass CAPTCHA/authentication/access controls;
- use proxy evasion;
- stress-test third-party websites;
- deploy before Local acceptance.


## REQ-49-077 — Modern comprehensive wizard desktop application from purchased Qt references
Status: `IN_PROGRESS / FOUNDATION WINDOWS CI TESTED / OWNER LOCAL PREVIEW NEXT`

Requested:
- study and apply the two purchased PyQt5 GUI references;
- upgrade the desktop application architecture, interaction patterns and visual quality;
- provide strong wizard flows, complete menus, explicit routes and predictable actions;
- add reusable patterns that reduce ad-hoc UI errors and blocking behavior;
- keep the application comprehensive rather than hiding capability behind ambiguous controls.

Implementation direction:
- source concepts are applied through current PySide6/Qt6;
- legacy mature business logic is reused rather than rewritten;
- parallel Qt preview first, cutover only after side-by-side acceptance;
- full migration is split into 42A–42E and cannot be called complete at foundation stage.

References summarized in `docs/references/PYTHON_QT_GUI_REFERENCE_NOTES.md`.


## REQ-49-076 — Central reusable Filament library and clear multi-select
Status: `IMPLEMENTED / GITHUB_UPDATED / OWNER LOCAL TEST NEXT / PRODUCTION NOT DEPLOYED`

Requested behavior:
- maintain roughly any number of Filaments globally rather than redefining them per Product;
- group by Filament/material type (PLA, PETG, etc.);
- select one or many with a visible checklist, with a separate box showing Product selections;
- no Ctrl/Shift dependency;
- remember/reuse manufacturer, brand and material values;
- allow normal Filament management from the main application;
- sync newly created/updated Filaments to Site with roll weight, stock and operational rates;
- keep Product-specific fixed pricing Product-owned;
- when a Product is duplicated by a path that copies its persisted Product fields, its saved Filament selection can rehydrate from the same Product-owned selection JSON.

Implementation: Phase49.3I.41. No new migration; local/Site verification is required before Production.


## REQ-49-075 — last Stage-2 fixes before website
Status: `IMPLEMENTED ON GITHUB / QUICK LOCAL RETEST NEXT / PRODUCTION NOT DEPLOYED`

Requested acceptance:
- a newly saved Filament immediately appears in the list and is selected;
- selected Filament edit uses the final live-rate editor;
- price preview uses the currently authoritative Filament facts and does not show zeros when rates are present;
- a newly selected Filament can be previewed before explicit Product registration, but attachment to Product remains an explicit action;
- range and formula modes must not be conflated;
- once these pass, move directly to website receive/sync.


## REQ-49-074 — restore final pricing result and use Filament terminology
Status: `IMPLEMENTED ON GITHUB / LOCAL RETEST NEXT / PRODUCTION NOT DEPLOYED`

Acceptance:
- rate editor visibly shows the final calculated roll basis and rate per gram;
- Stage-2 pricing visibly shows the final amount/range without requiring the popup preview;
- formula result is based only on registered Filament facts + product weight/time/support + configured supervision/preheat/assembly;
- no hidden/default FX is invented;
- operator buttons/dialogs say `Filament`, not `Offer`;
- internal compatibility identifiers may remain `offer_*` and must not trigger a schema/API rename;
- after Local acceptance, website receiver must consume the same manufacturer/Filament/color/Profile/pricing facts.


Last Updated: 2026-08-29

Older detailed request history remains available in Git history. This file keeps active acceptance contracts.

## ERR-49-072 verification rule

The Stage-2 confirmation regression must use the same additive Catalog schemas as the real ProductWorkspace. Test-only schema setup may not be mistaken for a Product/runtime defect. After the fixture fix, rerun the full ERR-49-071 acceptance path before judging the visible Stage workflow.

## ERR-49-073 Images acceptance request

- Stage 3 must not require the operator to manually fight Metadata refresh after later Content/Source stages change.
- `ثبت و تأیید مرحله` on Images must finalize current SEO/Metadata and then confirm the Stage.
- If Images is already confirmed, pressing the same button may refresh deterministic Metadata without unlocking operator-approved selection.
- A confirmed image Stage remains protected from arbitrary AI/operator edits; manual Metadata overrides require `اصلاح مرحله`.
- Stale Metadata warnings must clear after successful deterministic rebuild.
- Do not change Stage-2 pricing/Profile/Offer behavior as part of this fix.

## ERR-49-071 owner acceptance request
Executable checkpoint: `6085ea70d1075c5a1abaca4b4b2efdebe1254829`. Stage-2 confirmation must persist the visible Product type/dimensions before it is marked confirmed.


- Restore the older Stage layout; do not place Product type/dimensions/use-case in Stage 1.
- Stage 1 must accept a deliberately selected `سایر محصولات` category.
- Every Stage must have one obvious permanent bottom `✅ ثبت و تأیید مرحله` action.
- Filled fields alone do not earn the final green check; `✅` appears after successful explicit confirmation.
- Clicking confirmation must persist the current UI first, validate it, confirm/lock the Stage, refresh the rail, then advance.
- Pending confirmation must not be counted as missing Product data.
- The legacy Next button must not be the authority because late wrappers repaint it.
- Title-only AI must obey the same global one-Product-AI-at-a-time/OpenRouter-only runtime guard.
- Preserve Stage-2 Offer/Profile/pricing, crawler/acquisition and current Product data.

## Preserved project contracts
- GitHub-first delivery; live branch/HEAD verification before Host operations.
- Product/SEO/media/Bridge security/idempotency and Product-owned public media remain intact.
- imported Catalog working-media is not a public Production namespace.
- healthy StoreOrder/Payment/Invoice/inventory/coupon/VAT behavior is extended rather than duplicated.
- no guessed carrier/gateway endpoint or tariff.


## REQ-50-028 — Professional Stage-2 Offer flow, Profile snapshot and truthful AI completion
Status: `IMPLEMENTED 49.3I.40 + STORE 0040 / BASELINE CI+PORTABLE PASS / ERR-49-069 STAGE-CONTRACT + OPENROUTER-ONLY HOTFIX GITHUB / OWNER LOCAL RETEST NEXT / PRODUCTION NOT DEPLOYED`

Acceptance:
- Stage 2 order is manufacturer/company → filament/material → color → register Offer → professional pricing → production rows → Profile identity/dimensions,
- registering Offers in a new manufacturer/material filter preserves selected Offers from other filters,
- global Offer editor owns stock, roll weight, purchase/sale/USD+explicit FX, hourly print/supervision, preheat and filament image/HEX,
- Product fixed price is separate and can differ per exact manufacturer/material/color Offer without changing the global filament rate,
- formula pricing consumes exact Offer facts and production weight/time/support; preheat is optional and costs zero when absent,
- same material/color from Bambu Lab, eSUN or another manufacturer stays distinct through Desktop sync and Storefront selection,
- Storefront selection is manufacturer → material → color, with exact price and orderability after the selection is known,
- insufficient Offer/color stock prevents orderability,
- colors show filament image when available, otherwise explicit/fallback swatch,
- production weight/print-time/support rows are not duplicated in the bottom Profile identity form,
- Profile registration uses operator name + size + actual dimensions and creates an immutable snapshot; later Profiles may reuse the working form without mutating previous registered Profiles,
- duplicate Profile identity is rejected,
- Product screenshot selected for Site is the top viewport reference rather than full-page,
- full Link completion repairs AI-owned readiness defects stage-by-stage and reports request/response/apply/before/fixed/remaining state,
- 100% is forbidden while `ai_fixable_count > 0`,
- data-ready-but-not-finalized is not displayed as a data defect,
- each stage remains editable by default, can be finalized by the operator and must be explicitly returned to edit before later AI changes,
- AI sources are exactly Link / Saved-Crawled Data / Screenshot; Repair is an operation on the same engine,
- mature Crawl/Direct Link/parser/image/file receive behavior must remain unchanged,
- Store migration `0040_phase50_filament_offer_operations` reaches Production only after Local backup/migration/regression, owner visual acceptance and fresh Production MySQL backup/rollback verification.

Verification:
- Catalog targeted `33247729316` PASS,
- Single Active AI `33247815007` PASS,
- Windows Portable `33247815027` PASS on `55139b909f214f33994d76bc1e6fdfd028b5d6c7`,
- Store/0040 `33246843145` PASS,
- Production untouched.
- Owner foreground QA on 2026-08-29 exposed `ERR-49-064`: the obsolete 3I.35 Listbox action row mixed `pack` into the modern grid-managed material/color card and aborted ProductWorkspace before 3I.39/3I.40 visible UI construction.
- Follow-up owner QA exposed `ERR-49-065`: AI-persisted SEO fields must immediately reconcile the visible readiness/help widgets; fixed by DB rehydration + final post-AI readiness repaint without auto-finalizing operator stages.
- Owner retest exposed `ERR-49-066`: each displayed defect must have exactly one Stage owner, AI-fixable defects must map to an actual write path, Stage UI must turn complete from persisted `data_ready` without requiring finalization, and all mature full-AI actions must route through the same final checker/repair engine.
- ERR-49-067 fixture correction remains valid, but its interim all-Latin SEO prohibition was superseded by real Product 63 evidence: exact source identity tokens may remain beside Persian SEO text; unrelated Latin still fails.
- ERR-49-068 restores the owner-requested visible Windows flow: the current Stage must always expose `✅ تأیید و مرحله بعد` plus AI fill/edit controls; manual values are persisted before readiness is checked, and success advances to the next Stage.
- A visible legacy AI button must execute the same final 3I.39 engine as the new controls; class-method rebinding alone is not sufficient for Tk Buttons created earlier.
- Provider fallback must never reuse a key or model that belongs to another Provider.
- ERR-49-069 owner contract: Product AI is OpenRouter-only. The saved OpenRouter model is primary; the only optional fallback is `openrouter/free` with the same OpenRouter key. AvalAI/Google/OpenAI must not be invoked by Product AI.
- Stage-specific AI completion is judged only against the selected Stage; unrelated defects in other Stages must not trigger retries or false incomplete status.
- Only one Product AI job may run in the process at a time; another Product Workspace must be blocked until the active job finishes/cancels.
- Stage 1 must visibly expose Product type, dimensions and use-case/class. Stage 5 must visibly expose source/designer, commercial license, technical summary and technical features. Stage confirm must persist every owned visible field before readiness/finalization.
- A late/deferred legacy Wizard callback must never restore the old read-before-save Next action after final composition.
- Hotfix source `aa37dcf916dfab71409738f7087a171daffe4a0a` + regression `9a3ebd43b22a50ac1447b90cae159dcffb1ed451`; owner Local retest remains required.

## REQ-50-001 — Complete business finance/accounting system
Status: `REQUESTED / PHASE50 ACTIVE`
Full GL/subledger, Treasury, Purchasing/Sales accounting, customer/supplier statements and management reports integrated with Store/service/inventory/production/payments.

## REQ-50-002 — Complete and reorganize Django Admin
Status: `PRODUCTION VERIFIED / VISUAL QA CONTINUES`
Professional Velzon operator console with business navigation, full-width lists, on-demand filters, Persian controls, stable footer, no document jump and approximately 290px readable right sidebar.

## REQ-50-003 — Preserve healthy commerce while adding accounting
Status: `ACTIVE CONSTRAINT`
StoreOrder, StorePayment, invoices, inventory, coupon/VAT, Product/Profile/Variant history and payment security remain compatible.

## REQ-50-004 — Dynamic delivery price
Status: `50.A.2B–2D GITHUB CI TESTED / PRODUCTION MIGRATION CHAIN NEXT AFTER LOCAL QA`
Shipping calculation must use the chosen profile/product effective shipping weight, packaging weight/dimensions and destination. Current ShippingMethod/rate rules remain the explicit fallback. Post/Tipax/Mahex adapters are allowed only after verified official current contracts/credentials.

## REQ-50-005 — Coupon + VAT checkout
Status: `PRESERVED / INCLUDED IN 50.A.2B REGRESSION BOUNDARY`
Do not duplicate current Coupon/VAT logic; shipping snapshot finalization must preserve discount, packaging, tax and payment totals.

## REQ-50-006 — Phishing-resistant comprehensive payment
Status: `REQUESTED / 50.A.3 PLANNED`
Server-owned amount, DB locking, callback identity, exact Authority, server-to-server verification and idempotency; never collect/store card/PIN/CVV.

## REQ-50-008 — Variant 2.0 size/build/packaging parity
Status: `PRODUCTION VERIFIED FOUNDATION`
`store.0034` and `store.0035` are applied; customer selector uses canonical ProductVariant state.

## REQ-50-009 — Torob marketplace integration
Status: `REQUESTED / 50.A.4 PLANNED`
Official Product API v3 with stable Product/Profile grouping, price/availability and image-quality rules.

## REQ-50-010 — ZarinPal Store checkout activation
Status: `REQUESTED / 50.A.3 PLANNED`
Connect StorePayment to mature secure payment architecture before merchant activation.

## REQ-50-014 — Windows Product image pixel dimensions
Status: `SOURCE IMPLEMENTED / CI TESTED / INCLUDED IN NEXT OWNER-ACCEPTED EXE`
Each Product image card shows original width × height px.

## REQ-50-018 — Unified Product Admin workspace
Status: `PRODUCTION VERIFIED / VISUAL QA CONTINUES`
Product edit business order remains: `اطلاعات کالا | تصاویر | فروش و موجودی | پروفایل‌ها و سایز/وزن | قیمت‌گذاری | ارسال و بسته‌بندی | SEO | اسلایدر صفحه اول | منبع و لایسنس | همگام‌سازی ویندوز`.

## REQ-50-019 — Modern Velzon Admin interaction surface
Status: `PRODUCTION VERIFIED / VISUAL QA CONTINUES`
Full-width list, on-demand filter drawer, modern table/search/actions, section navigation, stable footer and internal-only sidebar scrolling.

## REQ-50-020 — Product likes, saved/favorites, comments and verified-buyer reviews
Status: `REQUESTED / NEXT SCHEMA-BUSINESS PACKAGE AFTER 50.A.2B`
Preserve ProductLike/ProductComment/ProductReview. Add Favorite/Save if absent, engagement counters/Admin visibility and qualifying purchased/paid Product checks for buyer feedback. Dedicated migration/tests/backup required.

## REQ-50-021 — Customer Product profile/size/weight/color/price selector
Status: `PRODUCTION VERIFIED`
Customer Product view obeys list/size/weight/build/size→build/build→size selection, exposes available profile dimensions and price/facts, keeps canonical ProductVariant ID and native fallback, and reuses `/store/api/variant-commerce-options/`.

## REQ-50-022 — Immutable selected-profile checkout and shipping snapshot
Status: `IMPLEMENTED / GITHUB CI TESTED / PRODUCTION MIGRATION NEXT`
Acceptance:
- finalized order item freezes profile name/key/label and customer-visible selection mode/value,
- freezes size/build/material/color/quality, final weight, packaging weight, effective shipping weight, print time and package dimensions,
- Cart/checkout effective weight includes packaging when there is no explicit shipping-weight override,
- order freezes `insured_value` and normalized `shipping_quote_snapshot`,
- current ShippingMethod/rate rules remain fallback; no external carrier claim,
- combined parcel geometry is not invented,
- coupon/VAT/inventory/payment/notification behavior remains authoritative,
- snapshot remains immutable after later ProductVariant edits,
- migration `store.0036_phase50_checkout_snapshot` requires exact Production MySQL verification, fresh backup and rollback.

CI: `Phase50 Variant2 Gallery CI` run `32966720475` PASS on `fba0631e60bce1f6e3f622317b70c2f7f35d978f`.

## REQ-50-023 — Fast Windows AI + exact-link grounding + selected-product batch AI
Status: `PRESERVED IN 8.9.0 / WINDOWS PACKAGED CI PASS / OWNER LOCAL QA PENDING`
Acceptance:
- Product edit/AI must not rebuild global Products gallery on every save/request,
- large catalog remains usable and older products are never discarded,
- exact saved mother AI Provider/Model/key controls Product AI including OpenRouter/AvalAI; no hidden fallback/model scan,
- normal Product AI factual payload contains only Product title + one bounded text body,
- exact source page facts are extracted first and organized under headings; unsupported facts are not invented,
- raw HTML/auth/cookies/secrets and unrelated price/stock/workflow state are excluded,
- main AI action completes Persian title/content/SEO and selected image alt/title/caption/metadata/finalization,
- selected Products support the same exact-link operation in batch,
- batch errors are isolated per Product, stop is operator-controlled and global Products refresh occurs once at batch end,
- Product price/stock/availability/business selections remain untouched by editorial AI,
- Windows regression + launcher + one-file build + frozen browser smoke must pass before Local owner QA.

Implementation: Phase49.3I.29 + 49.3I.31; version `8.8.2`, build `2026.08.26.2`. Targeted CI run `32996526852` PASS; Windows packaged run `32997106056` PASS on runtime snapshot `5208aa4dd3b070e9a7c7c6d6dde9b60569879631`.

## REQ-50-024 — Product source link must never disappear from unrelated actions
Status: `IMPLEMENTED 49.3I.32 / TARGETED + PACKAGED WINDOWS CI PASS / OWNER QA PENDING`
Acceptance:
- Save, silent Save, AI, close, refetch, image actions and publish-related flows must not erase an already persisted canonical Product source URL merely because mirrored URL controls are temporarily blank,
- intentional non-empty URL edits remain supported,
- a missing URL is never guessed,
- a Product already damaged by the old bug should recover the exact previous HTTP/HTTPS URL from local Product history, or matching discovery identity when history is unavailable,
- recovery does not use the network and updates canonical `source_url`, `normalized_url` and fingerprint consistently,
- recovery is recorded in Product history/diagnostics,
- no Product price/stock/material/color/business state or AI provider/model is changed by this guard.

Verification: targeted run `32996526852` PASS; packaged Windows run `32997106056` PASS. Remaining acceptance is Local owner QA of a healthy linked Product, the already affected Product, OpenRouter/AvalAI live exact-link AI and selected-Product batch behavior.

## REQ-50-025 — Product Profile Matrix shared by Windows and Storefront
Status: `IMPLEMENTED 49.3I.34 + 50.A.2D / GITHUB CI TESTED / OWNER LOCAL QA NEXT / PRODUCTION NOT DEPLOYED`

Acceptance:
- Product Step 2 can add a Profile or clone the selected Profile so Profile 2 initially equals Profile 1 and then diverges safely,
- each Profile owns its own size, final/material weight, price, print time, actual part dimensions, build mode, material, color, quality, package weight/dimensions, stock/default/sort state,
- examples such as size 20 with 100/150/200 g and size 30 with 150/200/300 g are represented as separate real orderable ProductVariants,
- customer selection supports size→weight and deeper configured hierarchies,
- selecting a size shows only valid downstream options for that size,
- later selections never hide valid upstream choices,
- price badges for a weight/profile are scoped to the selected upstream size/choices,
- selected Profile is the single Product detail price/facts authority,
- the same Desktop profile payload is persisted and transported through the existing Catalog batch boundary; no separate hidden Store dataset,
- manual server-side Variants outside the Desktop-managed namespace are preserved,
- selected Profile part dimensions and existing shipping/package facts are frozen on successful checkout,
- Profile content and Storefront presentation remain safe when JS/API progressive enhancement is unavailable,
- Production migration chain is verified and backed up before any schema write.

Verification:
- Windows Catalog Center 8.9.0 build `2026.08.27.2`, workflow `33051114515` PASS on `b3280dd67cd7772f337f6792036ea92d3f252747`; artifact ID `9637671099`, EXE SHA256 `32aed719e6d374447fc4b05f09a30fe12f0ce4dc05e570382f2e74036044900c`,
- Web runtime snapshot `7d0a2a1125e8f38771ba325427d1efa8b8d07da6`, Profile Matrix CI `33051311828` PASS, 15 Store/Profile/Checkout tests PASS and `PHASE50_PROFILE_SELECTOR_HIERARCHY=PASS`,
- pending Production migrations: `0036 → 0037 → 0038` subject to fresh read-only MySQL verify + backup.


## REQ-50-026 — Operator-ledger Profiles, resilient AI and brand-aware filament offers
Status: `IMPLEMENTED 49.3I.35 + 50.A.2E / SUPERSEDED BY CATALOG 8.9.6 QA TRACK / PRODUCTION NOT DEPLOYED`

Acceptance:
- Product Step 2 uses the upper controls as a working form and registered Profiles as the transport/publish authority,
- registering a Profile snapshots current fields; new Profile can load the latest snapshot without mutating older Profiles,
- Profile production supports multiple `weight | print time | support weight` rows,
- quick/basic Product page no longer owns fixed price/weight/Profile authority,
- material/color has select-all, clear and local-register actions without global Product-list refresh,
- material offers preserve material + brand + manufacturer + color + roll weight + stock rolls + purchase/sale/USD/FX facts,
- customer sale-rate uses the highest positive explicit sale basis; FX is never guessed,
- same material/color from different brands remains distinguishable and orderable,
- synchronized roll stock participates in color availability when no real spool rows exist,
- AI dialog exposes preflight/progress/send/wait/reply/apply state, retries up to the configured attempt count and uses only explicit configured fallbacks,
- bulk AI isolates Product errors and does not refresh the complete Products list per item,
- editorial AI does not own material/color,
- manual SEO review can accept complete actual Persian SEO without another AI call,
- manual source review cannot bypass invalid commercial-license policy,
- support weight + filament brand/manufacturer freeze into historical StoreOrderItem snapshots,
- migration `0039` reaches Production only after exact MySQL verification, fresh backup and rollback.

Verification:
- Store run `33059883188` PASS through migration `0039` and 16 regressions,
- Smart/Profile 31–35 run `33060613937` PASS,
- Single-AI run `33060613914` PASS,
- Windows portable run `33060047878` PASS,
- Catalog Center `8.9.1` / build `2026.08.27.3`,
- artifact ID `9641338334`,
- EXE SHA256 `3099b26713a460fbd55c1204ef750b37dbef542269b5520fd393526cd8c9476c`,
- Owner Local automated gate: PASS at `2cdb356fca6d6c4c4bcd0edf203acf8e24bab2b9`; Local SQLite `0039` applied; 16 Store regressions + 107 Catalog tests PASS; Production untouched,
- 8.9.1 foreground launch then exposed `ERR-49-059` before visible UI; 8.9.2 fixes the pack/grid parent collision,
- 8.9.2 startup hotfix run `33066468014` PASS, but owner Product Workspace QA then exposed `ERR-49-060`,
- 8.9.3 fixes `ERR-49-060` by using the installed namespaced Profile lookup,
- 8.9.3 run `33067618679` PASS; artifact `9644438652`; EXE SHA256 `fd525fad977f592dc62e68fc3a4310bba98c7ed9689c5101cbdc35589fef7bed`.

## REQ-50-027 — Permanent crawl ledger, reject/purge tombstones and one stage-scoped AI engine
Status: `IMPLEMENTED 49.3I.38 / GITHUB CI + WINDOWS PORTABLE PASS / OWNER LOCAL VISUAL QA NEXT / PRODUCTION NOT DEPLOYED`

Acceptance:
- healthy existing Browser/Crawl/Parser/image/file receive behavior is preserved and extended rather than replaced,
- every crawled/received Product identity remains durably known in the Catalog ledger,
- previously collected/rejected/blocked Product links do not become new receive work when the same source/listing is scanned again,
- a repeated Listing can continue deeper after already-known results so requesting another 100 Products can skip the first known 100 and queue the next 100 new identities,
- operator can permanently reject an unwanted Product, remove its local acquired files/images and still retain source URL/external ID as a rejection tombstone,
- physical purge is restricted to the Product directory below the canonical Catalog `collected/` root and fails closed outside that boundary,
- rejected/blocked Direct Link identities are checked before Browser/HTTP/image/file acquisition,
- explicit operator restore is the only action that permits a rejected identity to be received again,
- Product AI has one configured engine/Provider/Model/retry/fallback authority,
- Product AI source mode remains exactly Link / Saved-Crawled Data / Screenshot,
- selected-Product Bulk Content/SEO calls the same mother orchestrator rather than a separate AI implementation,
- a single Product can explicitly clean/complete only one selected unlocked Stage,
- Stage 4 cleanup may replace/clean Content/SEO but cannot change Profile, price, material, Source, images, slider or other out-of-scope stages,
- finalized/locked stages are immutable until the operator presses `اصلاح`,
- Commerce and Publish remain operator-owned,
- image-only AI work does not call a Provider when image SEO/metadata is already complete,
- no full Products Explorer rebuild occurs per Product during bulk AI.

Verification:
- runtime `c904193a7f0af9aad80365834ec3f0b856e77dc9`,
- Catalog Center `8.9.6` / build `2026.08.27.8`,
- Phase49.3I.31–38 run `33077213590` PASS with 84 tests,
- Single Active AI run `33077239617` PASS,
- Windows Portable run `33077239660` PASS,
- artifact `3DPrintHub-CatalogCenter-v8.9.6`, ID `9648474905`,
- EXE SHA256 `6490e4815f1e6e0d75f09c112bb6990041578616f170954f62fae037b98bd507`,
- source URL preservation, portable self-verify and browser smoke PASS,
- Production touched = NO.

Rollback:
- `backup/pre-phase49-3i38-crawl-ledger-stage-ai-20260827` → `d1ed566a82d3818aa45a5c720df3e7efcb0044f3`.

Current remaining acceptance:
- owner Local visual/functional QA on the final GitHub docs head,
- then and only then Host read-only audit/backups/deploy/Production verification.

## Change rule
New work extends/wraps mature behavior and must pass CI/Local gate before Production. No schema migration reaches Production without exact MySQL verification, migration plan, successful backup and rollback target. Production uses explicit live branch fetch to `FETCH_HEAD` because host remote-tracking refspec is stale/tag-only. Avoid `/dev/fd` process substitution on this cPanel host.

- ERR-49-070 completes the Stage-5 request end-to-end: clean Catalog DBs must contain `technical_summary_fa`, Stage 5 must visibly show source/designer + Persian license + technical summary + technical-features JSON, and the exact visible license selector must persist through stage confirmation.

## REQ-50-033 - Slicebox-inspired managed Hero
Date: 2026-09-14
Status: `LOCAL_TESTED / GITHUB+PRODUCTION NEXT`.

Acceptance: retain the managed Django Hero/SEO/Admin contract while adding a Slicebox-inspired seven-slice 3D transition on capable desktop browsers. Mobile, reduced-motion and unsupported CSS 3D must retain the mature fallback. No jQuery/runtime dependency, pricing/cart authority, migration or Product data mutation. Local focused regression and real Playwright QA PASS.

## 2026-09-14 - Owner request: simplify manual Product publication
Owner requested that every Local Filament have nonzero pricing and exactly one 1 kg roll of stock, and that all Filaments be preselected for every Product so manual preparation focuses mainly on dimensions. This is a Local Catalog policy only; ChatGPT must not auto-publish Products.

Implemented and verified: 66 active inventory rows, 64 unique selectable Filament identities, 635/635 Products with canonical Profiles, all Profiles preselected, and prior uploaded Products marked for same-identity update. Windows Catalog Center was relaunched for owner-driven publication.

## REQ-50-034 — Direct command execution and shorter phase checkpoints
Date: 2026-09-23
Status: `ACTIVE`.
Owner requests direct authorized Windows filesystem/shell work instead of GUI Remote Desktop whenever available, and asks long phases to be split into short independently testable/committable checkpoints to reduce timeout loss. All GitHub-first, backup, reverse-tunnel, no-direct-Production-edit and verification gates remain mandatory.

## REQ-50-038 — Publish 3DPrintHub for Google Search
Date: 2026-10-08
Status: `SITE RELEASED + PUBLIC CRAWL ENABLED / SEARCH CONSOLE GATE REMAINS`.

Owner requested exact review and implementation of Google publication readiness, including robots.txt, schema and sitemap behavior.

Acceptance achieved on Production:
- safe public robots policy with transactional/private exclusions;
- valid root and image sitemaps;
- Home/Store/Product canonical + robots behavior;
- ProductGroup/Product variant JSON-LD backed only by real Product/Variant/pricing/media data;
- no zero-price Offer, fabricated free shipping or unverified return-policy claim;
- direct Variant URLs preselect the real Variant;
- public crawl switch enabled only after two verified rollback boundaries and exact GitHub-first deployment.

Remaining acceptance is external: connect/verify the Google Search Console property, submit the sitemap and inspect representative URLs. Search Console access is not inferred from an empty meta-verification setting.


### REQ-50-038 continuation — Search Console external gate
Date: 2026-10-08
Status: `PUBLICATION READY / AUTHENTICATED SEARCH CONSOLE ACCESS REQUIRED`.

The Google-facing site implementation is live and crawl-enabled. Ownership preflight found no public meta/DNS/root-file ownership evidence for `3dprinthub.ir`; therefore sitemap submission and URL Inspection remain intentionally unclaimed until authenticated Search Console property access is connected and verified.

### REQ-50-039 — Google Product snippets: six live Product errors
Date: 2026-10-08
Owner supplied Search Console Product snippets evidence for #152, #301, #670, #967, #971 and #973: "Either offers, review, or aggregateRating should be specified". Owner explicitly requested correction.
Scope: shared store Product JSON-LD, no Product price/data edits and no invented reviews/ratings/offers. Use exact verified values and Google ProductGroup/hasVariant conventions; preserve existing site publishing and transactions.
Status: LOCAL_TESTED (41 related Django tests PASS); Production deploy and Google's re-crawl/Validate Fix not yet confirmed.

### REQ-50-039 — Product snippets owner request: Production acceptance
Date: 2026-10-08
Requested six Google error URLs repaired in shared SEO JSON-LD while keeping only factual prices/ratings. RELEASED exact SHA `8e9f395b93f6a31802b951a71fcabbc8171985af` after source/MySQL protected rollback and 41/41 local tests.
Production public validation: all six URLs HTTP 200, positive variant IRR Offers, correctly represented ProductGroup without AggregateOffer, independent 6/6 checks PASS. Product/Media/Migrations untouched. External Google `Validate Fix` and Google recrawl remain pending authorized Search Console access.

### REQ-50-040 — Owner-defined default product price / Google parity (2026-10-09)
The owner requires the default advertised price to come from the first *orderable* filament/material, first print/sales profile, then first color, using the existing persisted sort orders. The price seen in the default Product page and Google ProductGroup hasVariant Offer must be computed from the same real Variant price breakdown, Toman for the customer and IRR (x10) for Google. Preserve explicitly chosen ?variant, inventory/orderability, all other active variants, fixed-price mode, real reviews and checkout authority. No fabricated price/rating, DB rewrite, media or Windows publisher mutation.

REQ-50-040 PRODUCTION_VERIFIED 2026-10-09: first real orderable filament/material, print profile, color drives canonical page default price and first Google variant Offer, 41/41 regression PASS, six/six public price parity PASS, deployed exact approved SHA 2b567c9485ec5b2950d2c2644eb8d19ab425fdea with integrity-verified rollback. Owner external Google Search Console Validate Fix still pending.

### REQ-50-041 — Homepage Hero's six invalid Google Product snippets (2026-10-09)
Owner supplied Search Console URL Inspection for canonical https://3dprinthub.ir/ and rendered HTML from the tested homepage. Google's crawler at 2026-10-09 00:25:25 identified six Product items with missing offers/review/aggregateRating. Unlike REQ-50-039/040, these Product items originate exclusively in the HOME Slicebox HTML microdata, not individual Store ProductGroup/Offer JSON-LD. Requested outcome: keep all six promotional slides, titles, alt texts, images, links, 3D transitions and Store pricing, but stop declaring the listing/homepage teaser cards as independently eligible Product rich results. Product variants retain actual per-Variant Offers on their respective Store detail pages. No fake prices, reviews or ratings. Google recrawl/Validate Fix remains an owner-authenticated external action.

REQ-50-041 status PRODUCTION_VERIFIED (2026-10-09): official Google homepage six-invalid-Product root cause corrected at runtime c4cf19504081b8ccc9ed9cbeed392d44745a24ba. All six Slicebox promos retained as normal HTML content+links; rich ProductGroup/Offer schema remains on their respective Store pages. Local 53/53 PASS, independent Production homepage and six Store smoke PASS, verified source/env/full MySQL rollback. Google Search Console Live Test/Validate Fix is still owner-side pending.

### REQ-50-042 — Continue remaining phases and measure SEO strength (2026-10-09)
Owner confirmed previous homepage Google fix and authorized continuation plus SEO audit. Results: all 89 sitemap URLs reachable, 47 Product URL; structural Product/Offer/canonical/readiness healthy. Weaknesses: 26 empty Category pages indexed, 25 missing category meta descriptions, 8 repeated external Category snippets, 42 missing OG images, Home Twitter card gap. Actual Google traffic/rank/Core Web Vitals not supplied, so no fabricated SEO score.
Immediate bounded corrective slice Phase50.A2U: Category metadata uniqueness and indexation/sitemap truth; audited, implemented and 62 relevant Django tests PASS on isolated Local. New public read-only SEO audit utility and Phase doc tracked. No Product/price/Instagram/Windows Publisher/DB change. Next: GitHub push, stop before Production until cPanel quota expansion + fresh rollback can be verified, then public SEO and Search Console validation. Continue Phase50.A2R after safe release gating.

REQ-50-042 intermediate delivery: `GITHUB_UPDATED` exact `6751ab85350683e080bfd54b19cb7d4224d72d55`; A2U Local 62/62 PASS. No Production promotion (Host 1996/2000MB), so owner should not request Google recrawl specifically for category metadata until a fresh, safe deploy is verified. Last homepage six-Product fix remains independently deployed at c4cf1950.

REQ-50-043 — Owner-authorized non-destructive backup/media dedup and obsolete Trash cleanup, 2026-10-09: avoid upgrading cPanel quota; protect active Product images, original imported assets, financial/customer data and recoverable backups. Delivered verified hardlink dedup of 4 identical 46.8MB old backup media archive copies while keeping every backup path, checksum and distinct DB snapshot, and deleted 2 verified obsolete >30d-old Phase48 trash backup dirs. Latest accepted and Oct9 rollback intact. cPanel quota display stale; fsynced 24MiB real-account write test PASS; future Host deploy must use guarded exact-SHA fresh-backup gate and not assume UI cache is current. Next: deploy approved A2U SEO only after writing/validating new full MySQL backup, re-crawl public pages, independently resume A2R.
### REQ-50-043 — Strong Persian SEO and Isfahan discovery
Owner requested accurate, page-specific Persian SEO across the website, particularly Isfahan, and authorized release to Host so public visibility can be checked. A2V implements a factual Isfahan service landing, internal discovery/sitemap, page-level sharing metadata and Persian category fallbacks. Status at this checkpoint: LOCAL_TESTED; GitHub/Host/Production pending. Search Console ownership/submission and Google re-crawl are external owner-authenticated gates; source deployment cannot promise ranking or a knowledge panel. Iran Post API/tariff implementation is not part of this SEO release and remains pending official contract/credential/approved rate evidence.
REQ-50-043 update 2026-10-10: PRODUCTION_VERIFIED at runtime SHA `dc229de53db652ffe76464431c7271e5fbc25fae`. Protected rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-113529-phase50-a2v-isfahan-seo`; Host endpoints PASS and independent public sitemap crawl 64/64 PASS. A live Google search still showed no domain result; Search Console verification/submission/indexing remains pending and cannot be promised. No Iran Post integration was activated; official API/tariff/credential evidence is still required.

### REQ-50-044 — Service catalog SEO and Isfahan lead discovery
Owner requests that people searching in Persian for 3D printing, custom parts, broken/rare part reconstruction, idea-to-CAD, prototypes, jigs/fixtures, mold models and maquettes can discover the actual service and submit a request. A2W provides page-specific factual content for seven existing service pages and adds two crawlable service landings, linked from Home/Isfahan and sitemap. Links prefill only known request type/title fields in the existing form. PRODUCTION_VERIFIED at `5a1a6ea08abf6400661fbeb80dec03446500e158`; 22 focused tests + 4 runner contract tests pass; public sitemap crawl 66/66. One unrelated stale Product schema test is recorded in ERR-50-051. No Google rank/index guarantee, fake service guarantee, Instagram publication, production DB or Search Console mutation. Owner screenshots show submitted sitemaps Success and homepage indexed; inspect/request crawling for the two new URLs. Iran Google Business Profile is unsupported according to current Google documentation; no local panel is promised.

### REQ-50-045 — Remove visible repeated Home Hero note
Live homepage showed the raw developer note once per Hero slide (six occurrences at initial inspection). Removed only that nonfunctional note and added a six-slide SSR test requiring zero leaked text while preserving slide/link/image counts. Do not touch Product gallery/media selection, screenshot capture, image records, Product detail schema or Search Console. PRODUCTION_VERIFIED at `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`; fresh exact-SHA GitHub-to-Host workflow and backup passed; live zero-occurrence smoke passed.

### REQ-50-046 — Studio/photography product discovery
Owner requests Persian search/tag discoverability for custom studio decor and photography props, especially Isfahan, plus review of public Instagram/products. A2X adds a truthful studio-prop page, prefilled custom request, Home/Isfahan/sitemap links, Store search over saved hashtags/technical notes and studio-intent synonyms. Live inspection previously found `?q=آتلیه` returned no products while `?q=دکور` returned decor inventory; synonyms surface relevant existing items without bulk-tagging. No Product rows, DB/schema, orders, posts or Instagram settings changed. See A2X/A2Y docs for exact provider implementation: Buffer default, Direct Meta Graph option, secure Credential Store; current credentials were not retested in this website task.

### REQ-50-047 — Product-facing service verticals and related catalog pages
Owner requests Persian SEO service pages and relevant catalog examples for studio props, custom figures, rare car parts, rare motorcycle parts, rare home-appliance parts and maquettes, emphasizing Isfahan. A2Y implements five dedicated routes alongside A2X studio page, page-specific article/H2 content, real-product matching, request-prefills, sitemap and internal discovery. Read-only audit found 47 active/indexable products all in `general`; figure matching includes `general` without product-data changes; studio page has six matches, while specialized automotive/appliance/maquette inventory is not yet available publicly. Owner confidentiality request prohibits public disclosure of equipment/model specifications; template, unit tests and the eight-route production smoke enforce this. Local service regression 22/22 and deploy-runner contract 6/6 PASS. Confidentiality follow-up is PRODUCTION_VERIFIED at runtime SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`, with rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-151538-phase50-a2w-service-seo`. No Product mutation, migration, Instagram post, or Search Console change.
## Owner request — correct existing footer and hide empty customer feedback (2026-10-13)
Status: `PRODUCTION_VERIFIED` at runtime SHA `dd1d679a9033146849283a7851dceaa6396fa695`. Preserve the existing single footer with dark/high-contrast style, hide testimonials/reviews when empty, and keep actual feedback above it. Local regressions and live public smoke passed.
## Owner correction — social shortcuts belong only in the shared footer (2026-10-13)
Status: `PRODUCTION_VERIFIED` at runtime SHA `90011a529c74875faeebdefd583781645939cddb`. Home contact cards and shared-footer links remain; desktop/mobile header shortcuts are absent; public HTML smoke passed.
## 2026-10-13 — Original footer A / PRODUCTION_VERIFIED
Owner-designated contact/map A is the shared footer; dark B removed. Map at top, address and branded WhatsApp/Instagram icons beneath it. Home, Store and customer page shells share it once; header social links absent; empty reviews hidden. Runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50; release/phase50-a2w-service-seo-20261010. Local and live/browser verification passed; versioned CSS resolves cache. Rollback /home/sfkilvrs/3dprinthub-deploy-backups/20261013-200026-phase50-a2w-service-seo.
## 2026-11-07 — Show service order #1 details
Owner showed that order #1 is listed on the dashboard but the admin detail view errors with HTTP 500. Fix attachment rendering while preserving order, customer, and private-media data. Root cause is an unimported `pathlib.Path`; Local fix and regression tests are complete. GitHub push, guarded Production deployment, and live verification remain.

## 2026-11-09 — Owner: service Order #1 admin payment/discount/settlement cycle
Owner reported `https://3dprinthub.ir/admin/website/order/1/change/` does not allow settling, recording customer receipts/discounts, and has unreliable calculations. Work authorized through connected Windows device and dedicated site tunnel. Implemented isolated order finance admin and stable amount snapshot on sent/accepted Quote with tested 65-case local regression; not deployed yet. Changes preserve real Order #1 data; Host read-only count 1 draft Quote, 0 payments. Next safe target: verified migration/backup + live UAT. No claim of production availability before rollout.

## 2026-11-07 — Display the order's uploaded reference photos
Owner reported that the repaired order page still did not display uploaded reference photos. All four image files and the STEP attachment are present; the image links incorrectly used a public media route that intentionally excludes order uploads. Protected image previews are implemented for the customer who owns the order and authorized staff. Local tests pass 5/5; Production deployment and visual verification remain.
Browser refresh confirmed the main gallery now works but found legacy public links in the inline thumbnail and current-file widget. Both have been corrected in a follow-up with local 6/6 tests; final Host promotion and visual check remain.
Production verified at runtime `a8796c465e8139ee89e0f109350211e70bab1611`: all four reference photos render in the authenticated order page, and no public `/media/orders/` references remain. No order or upload data changed.

## 2026-11-09 — Follow-on owner instruction: continue pricing/settlement development
Under existing full implementation authorization, investigate the owner's complaint about incorrect service-order calculations. Production read-only order #1 has 4 units at 200 minutes; the existing formula multiplied a rounded per-unit 240-minute time by four. Added a backward-compatible explicit time-basis selector to differentiate 200 minutes per piece vs 200 minutes for all four. No assumption is made which basis is correct for that customer; existing quote remains untouched. Local 80/80 regression tests PASS. Production has finance hotfix `3b6a74a7`, but the new selector remains staged until guarded migration.

## 2026-11-09 — Owner order-finance/calculation follow-on / PRODUCTION_VERIFIED
Implementation released at Production runtime `df1be38355da6f3fa16ce5f480e5da81b5ae239a`. Page `/admin/website/order/1/change/` now has an integrated finance summary, payment/discount cycle and explicit print-time basis in its Quote inline form. READ-ONLY Host admin and private quote details both rendered 200; quote remains draft with no real payments/discount and unchanged 805000 Toman default per-piece price. Batch alternative costs 325000 Toman on the registered inputs, but operator must confirm this is the actual slicer estimate before changing the draft. Production migration 0026 was additive, backed up and checked; 80/80 local regressions passed.

## 2026-11-10 — Owner: complete service Order invoice–receipt–delivery and Desktop price parity
Owner requires manager enter and approve price, customer/staff enter multiple collections (bank card transfer/online gateway if on/office POS/cash), finance approve, then operator dispatch by post/courier/in person. Owner requires all service pricing inputs to match desktop catalog per-gram and per-hour incl preheat; selected Offer must come from available Store data. Implementation isolated at `D:\projects\3DPrintHub-order-cycle-20261110` and local tested; **not yet deployed**. Current released service-order feature differs from complete intended flow. Historical Order #1 and actual payments never changed as part of local tests.

## 2026-11-10 — Follow-on to requested service-order payment and delivery lifecycle
Implement traceable post-acceptance price corrections and payout reversals WITHOUT changing original prices/receipts or crediting fake funds: unique credit note (contract reduction), proposed refund (no payment), confirmed actual external payout (separate immutable debit ledger) with cumulative overpayment caps and customer-facing adjusted due. Local branch `fix/website-service-credit-refund-20261110`; focus tests 29/29 PASS, full regression and cautious production launch pending. Real order #1 and its financial values must remain unchanged.

## 2026-11-10 — Next step after service-order payment, delivery and credit/refund
Owner requested continued development. Focus: existing ready-to-sell StoreOrder / ProductVariant/PrintQuality/MaterialColorOption catalog and sold inventory must agree with return/inspection/refund process. Current Store already had SKU variants, stored Checkout price snapshots and stock reservation; missing controlled ReturnRequest quantity, physical inspection, restock and debit-ledger proof. New isolated RMA phase uses exact original Store Variant and requires actual seller/receiver action; no live counterfeit payments, returns or stock movements for QA.

## 2026-11-10 — Owner next-step Store ProductVariant inventory/RMA / completed release
Continued development delivered on original Host source `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a`: original SKU pricing/reservation/physical sale now joined to a controlled buyer return quantity, staff inspection and traceable returned stock and actual externally refunded money. Original customer and Store Invoice/Payment values remain intact; live read-only QA confirms no real stock/payment change. Next separate step: maker-checker approval, warranty exchanges and PSP payout APIs, plus unrelated known legacy tests.
## 2026-12-07 — Order #1 admin uploaded-media visibility
- Request: ensure uploaded order/reference images and attachments can be previewed from the Admin order page, including for staff who have `change_order` permission without `view_order`, and keep thumbnails bounded.
- Status: implementation is on draft PR #68; Local focused regressions pass 9/9. Production still has the verified pre-release SHA and has not been modified. Deployment requires merged exact GitHub target, full verified rollback, and the project's dedicated Host route.


## REQ-50-ORDER-JOURNEY-001 — مرحله‌بندی ویزاردی تحویل سفارش
Status: `LOCAL_TESTED / GITHUB_PENDING / PRODUCTION_NOT_DEPLOYED`

Acceptance:
- فرم فعلی ادمین سفارش، مراحل شماره‌دارِ تکمیل‌شده/جاری/منتظر را در همان صفحه نشان دهد.
- ادمین بتواند توضیح عمومی و یادداشت داخلی هر مرحله را ویرایش کند و مسیر را با ثبت رویداد ادامه دهد، رد کند یا با دلیل از مانع عبور کند.
- مشتری فقط مراحل عمومی سفارش خودش را ببیند و فقط اقدام فعالِ درخواست‌شده (پاسخ، نشانی یا تأیید) را ثبت کند.
- سفارش‌های موجود در زمان migration محافظه‌کارانه مرحله‌بندی شوند (پیش‌فاکتور پذیرفته‌شده فقط تأیید قیمت را ثابت می‌کند؛ فقط وضعیت صریح done همه مراحل را می‌بندد)؛ رویدادهای مسیر append-only باشند.
- مالی/پرداخت، فایل‌های خصوصی و سفارش مشتری دیگر از این مسیر افشا یا دستکاری نشوند.
- Production acceptance پس از انتشار فقط با SHA دقیق و بازبینی واقعی سفارش ادمین/مشتری انجام می‌شود.


## 2026-12-07 — Order #1 delivery wizard release

The seven-stage admin/customer order journey is implemented and locally tested. Release is pending PR #70 and Host migration 0029. Extra-payment collection remains disabled until ledger-backed allocation is implemented. Production remains unchanged.

## Phase50.A2U - Admin delivery wizard
Owner request: show the order delivery process as a numbered, editable wizard with complete/current/remaining states. Status: `PRODUCTION_VERIFIED` for admin Order #1 at SHA `c65aef33a2903c6f555a5a00cbe8684fc9130ce5`; seven steps appear live, with two completed, step three current, and four remaining. Customer-facing timeline verification remains the next task. Additional-payment actions stay blocked until ledger-backed allocation exists.


## 2026-12-07 — Correct delivered Order #1 wizard progress
The Owner reported that `/admin/website/order/1/change/` did not show the completed and remaining stages as expected. Live inspection confirmed the wizard existed but disagreed with the authoritative delivery record. Reconcile delivered orders so admin and customer timelines show all stages complete, with an audit trail and the actual delivery timestamp. No order, quote, payment, customer, or media data may be modified. Status: Local-tested; GitHub/Production release and UI verification pending.

**Closeout 2026-12-07:** GitHub correction merged and deployed at `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`; migration 0030 applied with verified rollback. The live Admin order page now shows all seven stages completed and was reloaded/verified in the browser. No payment, quote, customer or media changes. Customer-facing timeline still needs separate read-only verification.
## 2026-12-14 — Complete Store checkout with ZarinPal and repair Admin payment failures
Status: `LOCAL_TESTED / DRAFT_PR #82 / HOST_AND_BROWSER_UAT_PENDING`.

Owner requests operational online checkout, payment confirmation/receipt and full sales completion, plus repair of Admin payment/settings pages reported as HTTP 500. Current isolated implementation verifies gateway payment server-side and finalizes Store order work idempotently; bank transfer remains available. No merchant secrets were read, no real financial operation or Production deploy occurred. Next: reconcile ambiguous gateway attempts, obtain correlated Production traceback, run disposable browser/sandbox QA, and satisfy fresh cPanel quota/rollback gates before rollout.
## 2026-12-14 — Store online payment, Admin 500s and order workflow completion
Status: `LOCAL_TESTED / GITHUB_PENDING / PRODUCTION_BLOCKED`.

Owner requests working ZarinPal online checkout through receipt and sale fulfillment, repair of reported Admin payment HTTP 500s, and clearer wizard-like Admin/order workflows. Current isolated Phase 50.A.3 candidate adds safe customer/operator verification of saved payment attempts, protects Gateway ledger records from manual receipt overwrite, avoids false paid messaging, and routes verified late payments on cancelled/refunded orders to financial reconciliation without auto-fulfillment. Focused payment/checkout regressions pass 40/40. cPanel currently reports 1,937.02/2,000 MB used but warns it may be stale; Errors shows no correlated traceback for the reported 500s. Continue local UI review and GitHub delivery; do not activate live payments or deploy until the explicit operational gates pass.

**2026-12-14 update:** Live read-only reproduction identified the Admin failures and the Local correction is pushed in Draft PR #82 at `2d8ef3b8108e1f68e0907191425b9c7075baf644`. GitHub reports mergeable with no CI checks. Real Production routes after deployment, ZarinPal sandbox checkout and responsive RTL Admin QA remain unverified. No Production source, database, setting or payment was changed.

## 2026-12-14 — Owner request: repair payment Admin pages and complete ZarinPal setup
Owner reports `/admin/store/storepayment/` and multiple Admin pages return 500 and cannot enter/test the ZarinPal credential. At the time, the contract read `ZARINPAL_MERCHANT_ID` from Host `.env` and had no Admin credential field; this is superseded by the 2026-12-15 Admin-managed settings follow-up below. `ZARINPAL_ACCESS_TOKEN` is currently unused by the adapter. Masked live state at that historical checkpoint: SiteSetting switch true, environment gateway false, Merchant ID unset, Sandbox true. Admin correction and payment integration passed 47/47; PR #82 was deployed at `73087f04adff86a07aaaaf84c79cc0c357015227`. Authenticated browser verified `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/` and `/admin/website/sitesetting/` now load; 13 related Admin changelists and public Home/Store passed. Full verified rollback retained at `/home/sfkilvrs/3dprinthub-deploy-backups/20261214-185639-phase50-a3-store-online-payment`. No real payment/refund or live activation. Further reported 500s need exact URLs.


## 2026-12-15 — Owner: make ZarinPal integration reusable across sites

Owner asks for one GitHub home for ZarinPal settings, implementation code, setup/infra/software requirements, response codes, testing and completion workflow so future sites do not rediscover the integration. Added shared provider contract/adapter under `shared/payment_gateways/`, explicit config reuse, an environment template without secrets, a Persian adoption guide and an acceptance matrix. Current-site Admin routes and the intentional environment-secret boundary are documented; max-amount and commission controls shown in another site are not claimed as implemented here. Provider code and race regressions passed 56/56 on Django 6.0.7 with an in-memory SQLite DB. Production/real payments remain disabled.
## 2026-12-15 — Owner: enter ZarinPal settings in Admin UI
Owner clarified that Merchant ID and gateway settings must be entered from the Admin page matching the supplied screenshot, not by editing a server/source file. A dedicated setup form and encrypted DB storage are implemented locally in PR #84 worktree; route `/admin/website/sitesetting/payment-setup/`. No key has been entered and nothing is deployed. 65 focused payment/Admin/Store tests pass. Production remains unchanged; refresh capacity/rollback gate before deploying. After deployment, enter the Merchant ID on that Admin page, verify Sandbox end-to-end, and keep live activation behind the separately authorized operational gate.

## 2026-12-15 — Owner: gateway settings must be entered in Admin UI
Clarification: Merchant ID and payment gateway settings should be entered from the Admin page like the supplied example; do not ask the owner to place the Merchant ID in a file. Implemented the masked/encrypted Admin form and attempt-level encrypted config snapshots. Live payment activation remains blocked from the regular form until a separate authorized flow is built. Current candidate is local-tested, not deployed; production migration/configuration waits for quota headroom and rollback gates.
## 2026-12-15 — Clarification: gateway credentials are Admin-only
Merchant ID and gateway options must be entered through the site Admin UI, matching the owner's reference screenshot. PR #84 implements encrypted storage and an authenticated form, but Production currently redirects the candidate URL to `/admin/` because the PR is not deployed. The reusable kit guide now requires each target site's Admin form and encrypted storage; `.env.example` contains no Merchant ID. No credential was entered. Deployment is gated on fresh verified quota and rollback capacity; post-deploy Sandbox UAT and separate Live activation remain outstanding.

Latest continuation: User restated that all settings must be entered in Admin and not in a configuration file. This requirement is now prominent in the reusable guide and final delivery plan. Live Production route still redirects to `/admin/`. PR #84 head is `300ec6a23461695cd45c1276ba1f2000ef53e7c2`; local focused suites pass 60/60. cPanel requires an authenticated session for a fresh quota report, so deployment remains gated; no backups are deleted.

## 2026-12-15 — Confirm Admin-only entry and reusable-site rule
Owner reaffirmed that the settings entry form must be in Admin, matching the screenshot, and no operator values are to be written in project files. Updated multi-site adoption guide to require the same encrypted Admin workflow for each target site. The current Production route remains undeployed; no credential was entered. Separately, closed stale-base PR #80 and opened PR #86 to bring its four docs to current main without reverting AGENTS rules.
## 2026-12-15 — PR #84 security review findings
Independent read-only review found regular Admin could store Sandbox off while payment was disabled, and entering the unchanged Merchant ID did not re-encrypt SiteSetting after key rotation. Candidate fix now blocks Sandbox-off in normal saves, always re-encrypts a nonblank Admin entry under the current key, and adds regressions. Live activation remains a separate unimplemented flow; no real charge or Production mutation.

## 2026-12-15 — Admin-managed ZarinPal final delivery continuation
Status: `CI_PASSED / GITHUB_REVIEW_PENDING / PRODUCTION_BLOCKED`. Exact app/CI candidate `022b9a28ae02556a94b975343a39961e58fb325f` passes payment/Admin CI (78 tests and checks); independent scoped review found no findings, Sourcery skipped for diff size. Added a candidate-specific fail-closed Host runner and static contract test in the isolated worktree; static contract passes, GitHub Bash syntax/contract CI pending. Fresh dedicated-route quota is 29,151,232 bytes (~27.8 MiB) free, below required reserve; no Host write/deploy. Settings remain Admin-only; live setup page is not yet available in Production. Next: pass runner CI/review, keep backups, satisfy quota/reserve and rollback gates, deploy approved GitHub release, then Admin route smoke and Admin-entered Sandbox UAT for Store and Service.
