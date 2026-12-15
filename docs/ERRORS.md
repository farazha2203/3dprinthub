## 2026-12-15 — Service quote Sandbox acceptance correction
A fresh no-charge run through an isolated SQLite database and a local callback reachable from the checkout browser passed: provider `Status=OK`; server Verify code `100` and reference present; service Payment and Order `paid`; one ledger entry; duplicate callback preserved paid state and ledger count `1`. The earlier `testserver`/expired-Authority result was inconclusive and is superseded, not a confirmed application failure. Production gateway remains disabled; Host quota is still below deploy/rollback reserve. No Production/customer data or the protected Windows Catalog Center was accessed.
## 2026-12-12 — Host quota inspection for template-only deployment
Observed: the Host shell has no quota command, and generic UAPI DiskUsage module loading fails. The account-level Quota get_local_quota_info read succeeded and showed 2,075,529,216 of 2,097,152,000 bytes used; filesystem df alone understates cPanel account quota.

Correct handling: use cPanel StatsBar get_stats display=diskusage for the deploy gate. Keep the existing standard deployer's large reserve intact. For this no-database template-only change, use its dedicated runner with a real 4 MiB account probe, minimum free headroom, exact changed-file allowlist, source backup, and source rollback. Do not delete retained backups to force the release.

Verification: live account quota was read through the 3DPrintHub reverse tunnel; deployment remains pending until runner and production checks complete.
## 2026-12-15 — Initial service quote Sandbox attempt was inconclusive (resolved by repeat)
**Observed:** An isolated no-charge ZarinPal Sandbox checkout for a service quote returned `Status=OK`, but the callback flow ended with `Payment.status=failed`; the test assertion found no `verify_state` in the saved response. The Sandbox checkout Authority later expired. The browser could not resolve the test-only callback hostname `testserver`, so it could not provide an end-to-end reachable callback for a clean repeat.
**Resolution:** A fresh Sandbox attempt using a callback reachable from the checkout browser verified successfully (provider code 100, reference present), with paid payment/order, one ledger entry and idempotent duplicate callback. The earlier Authority had expired; it did not establish a product Verify defect.
**Corrective verification:** Fresh isolated SQLite + local callback `127.0.0.1:8765`; provider checkout `Status=OK`; server Verify code `100` with a reference; paid Payment/Order; exactly one ledger entry and idempotent duplicate callback.
**Safety:** The fresh test used a disposable SQLite database and sandbox UUID. No Production order, payment, ledger, inventory, fulfillment, setting, or customer data was touched; no real charge was made. Production activation remains separately gated.
**Prevention:** Treat checkout `Status=OK` as a redirect result only. Acceptance requires callback, provider Verify, paid state, receipt/ledger, and idempotent fulfillment evidence for each checkout domain.

## 2026-12-14 — ZarinPal Sandbox request smoke does not prove checkout settlement
**Observed:** A direct request to the official ZarinPal Sandbox endpoint returned an Authority and sandbox checkout URL when run with a disposable UUID under temporary Django settings. Production `phase30_payment_audit` remains `OK`, while `gateway_ready=0` and `PAYMENT_GATEWAY_ENABLED=False`.
**Boundary:** The smoke exercised only request creation. It did not visit checkout, execute callback Verify, create a StorePayment/ledger event, issue a receipt, or trigger fulfillment. No Production business state or setting changed.
**Correct next step:** Configure the owner-provided Merchant ID through a masked Host secret channel and run the complete Sandbox path against an isolated test order/environment. Keep global Production checkout disabled until end-to-end acceptance. Do not equate Authority creation with a successful payment.
**Prevention:** Record provider request, browser checkout, server Verify, ledger/receipt, and fulfillment as separate acceptance gates; a request-only probe is not Sandbox UAT.

## 2026-10-13 — Isolated worktree test environment has no `.env`
**Observed:** the first Django test invocation from the clean Release worktree stopped during settings initialization because `DJANGO_SECRET_KEY` was absent. This was a Local test-environment setup issue, not an application/test failure.

**Correct handling:** load the existing canonical workspace `.env` into the child test process in memory with `python-dotenv`; do not copy it into the isolated worktree, print it, or add it to Git. Final focused regressions passed 8/8, `manage.py check` passed with existing warnings, and `makemigrations --check --dry-run` reported no changes.

**Prevention:** isolated Django worktrees use the canonical local environment through a secret-safe process boundary; never solve this by committing or logging credentials.

## 2026-10-13 — A2Z guarded deploy bootstrap uses the Host's pre-release runner
**Observed:** the existing Host A2W runner stopped before backup or source promotion at `unexpected_release_file:docs/phases/PHASE50_A2Z_PUBLIC_SOCIAL_CONTACT.md`, even though the successor runner committed to GitHub had the new phase path in its allowlist.

**Root cause:** the Host correctly executes the runner already present at its verified baseline; that older runner cannot authorize a new phase path before it promotes the successor runner. This is a runner-bootstrap boundary, not a failed product/contact smoke or tunnel outage.

**Correct fix:** keep the Host worktree clean and execute the exact runner blob from the already verified GitHub target commit via the dedicated project router, after verifying fetched `FETCH_HEAD` equals the requested target SHA. The script pins the production root and still performs its full existing quota, allowlist, backup, DB, migration, fast-forward, restart, and public-smoke gates. Never edit the Host checkout or weaken the allowlist to bypass this boundary.

**Verification:** the first attempt stopped before backup/source promotion; no Host source, DB, or public site changed. The exact target-blob runner must pass all gates before release is considered deployed.

## ERR-49-213 - Full fresh Hero follow-up rollback hit Host quota after source bundle creation
**Date:** 2026-09-21
**Observed:** final A2X Hero follow-up pre-deploy backup created a valid ~13 MB source bundle and `.env`, then the required MySQL gzip stopped with `OSError: [Errno 122] Disk quota exceeded`. Source promotion had not started; Production remained clean at `143848eeeeac7be8ec64c33ab7aa4c95c9f42165`.
**Root cause:** the shared Host account quota did not have enough remaining headroom for another full Git bundle plus a fresh MySQL dump, even though filesystem capacity itself was healthy.
**Correct fix:** delete only the incomplete current attempt after proving it contained no database backup, leave every valid prior rollback intact, and create a fresh scoped rollback for this one-runtime-file delta. `/home/sfkilvrs/3dprinthub-deploy-backups/20260921-165608-phase50-a2x-hero-media-minimal` records the exact pre-change HEAD, exact pre-change `store/phase49_unified_sync.py`, protected `.env`, and a complete MySQL gzip; all recorded SHA256 values and gzip validation PASS. The pre-change commit also remains in Host Git/GitHub.
**Verification:** after the changed backup strategy passed, exact GitHub SHA `94e53831be67368ec199c1ea5b3ab728cbfff445` deployed ff-only; migration plan stayed empty; Home/Store/Product HTTP 200; final Host worktree clean. No valid rollback or Product/private media was removed.
**Prevention:** for very small no-migration runtime deltas on a quota-constrained shared Host, a fresh checksum-verified changed-file + env + full-DB rollback may be used when the exact pre-change commit is retained in Git; never weaken the full MySQL backup requirement and never delete valid milestone backups merely to create a redundant full bundle.

## ERR-49-212 - Hero record persisted private imported-media URL although runtime rendered Product media
**Date:** 2026-09-21
**Observed:** after successful Product #620 publish, HomepageHeroSlide #17 was active and Home rendered canonical Product media, but the persisted slide.image_url was https://3dprinthub.ir/media/store/imported-models/gallery/... and that direct URL correctly returned HTTP 404. Product #41 canonical /media/p/620/... image returned HTTP 200 with exact Windows SHA.
**Root cause:** the unified Desktop->Hero persistence function wrote selected ImportedPrintAssetImage.image.url into HomepageHeroSlide.image_url. The later ERR-49-125 runtime ownership patch protected effective_image_url at render time, but did not normalize the persisted field itself.
**Correct fix:** at the unified persistence boundary resolve selected media to Product-owned ProductImage by selected ordering/basename; otherwise use Product.main_image. Persist source HTTP(S) only when no Product-owned public media exists. Never persist the private store/imported-models namespace as a public Hero URL.
**Verification:** Unified Sync/Hero ownership/import E2E 11/11 PASS; Home/Slicebox/Hero regression 16/16 PASS; compile/diff/Django/no-drift PASS. Production exact SHA `94e53831...` is live; Hero #17 stored URL is canonical `/media/p/620/...`, Hero and Product Profile revisions remain 1, Home/Store/Product/canonical image are HTTP 200, and real Playwright found 3 healthy Hero images with zero private imported-media refs, broken images, page errors or console errors.
**Prevention:** public media ownership must be correct both in stored Hero state and at render/serializer boundaries; runtime fallback alone is not sufficient acceptance.

## ERR-49-211 - Republish parity treated material-name case as a real mismatch
**Date:** 2026-09-21
**Observed:** real Product #620 batch desktop_catalog_v85_20260921_160339 / UUID 8be482aa-5469-439d-bad3-6dcab3f9f8de reached Production but rolled back with only material mismatches such as expected pla vs actual PLA and expected petg vs actual PETG.
**Root cause:** Store sync resolves material rows case-insensitively, but the fail-closed republish verifier compared the raw Desktop material string to canonical Material.name with exact case-sensitive equality.
**Correct fix:** normalize only material identity with Unicode casefold() inside parity. Keep Brand, Manufacturer, Color, stock status, profile keys, media filename/SHA and all numeric commerce checks unchanged and strict.
**Verification:** dedicated mixed-case material regression PASS; retained stale-active-Variant rejection PASS; retained profile-price parity PASS; unified sync 3/3 PASS; focused 6/6 total; compile/diff/Django/no-drift PASS.
**Prevention:** equality semantics in post-import parity must match the resolver semantics for the same identity field. Do not mutate Catalog material names merely to satisfy casing in a verifier.

## ERR-49-193 - A2S guarded deploy initially hit Host account quota while creating source bundle
**Date:** 2026-09-20
**Observed:** the first exact-SHA A2S runner passed tunnel/Host/DB/migration/payment/Phase30/delta gates, then stopped before source promotion when `git bundle create` returned `Disk quota exceeded`. Production remained clean at `888af6b4551b2e6b1e5681aab4c3d9610735474a`; the incomplete A2S backup directory contained only 4096 bytes.
**Root cause:** account-level backup quota was exhausted even though filesystem free space was healthy; the backup set still retained two same-phase A2L pricing-engine rollbacks.
**Correct fix:** verify the newer same-phase rollback `20260919-153143-phase50-a2l-pricing-engine` by database gzip + database/env/source/static SHA256, then remove only the older redundant `20260919-151741-phase50-a2l-pricing-engine` plus the incomplete A2S directory. Exactly 15,600,484 bytes were reclaimed. Current A2R rollback evidence was retained.
**Verification:** rerun under the changed condition created and verified fresh rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-180912-phase50-a2s-finance-receipt`, then ff-only deployed exact `a8baf281f2a60cb4acbf301d9db32ef12a627811`. Post-deploy Phase30 audit, Phase50 finance reconciliation, migration-plan, public Home/Store and final clean-worktree checks PASS.
**Prevention:** before payment/finance deploy backup creation, verify current rollback retention and account quota headroom; delete only checksum-verified, explicitly redundant same-phase backups and never Product/private media, current DB, env, or milestone recovery evidence.

## ERR-49-192 - A2S focused Local test first started without the required Django secret boundary
**Date:** 2026-09-20
**Observed:** touched-source compile passed, but the first focused A2S reconciliation test command exited before the Django test runner with `ImproperlyConfigured: DJANGO_SECRET_KEY must be configured in the environment.`
**Root cause:** the isolated A2S worktree intentionally has no Production/local secret file, while the first command did not reproduce the repository CI environment contract.
**Correct fix:** inspect the current A2R CI workflow and rerun only after supplying CI-only test values for `DJANGO_SECRET_KEY`, allowed hosts, debug and disabled gateway state. No Production credential was copied into the worktree or logs.
**Verification:** focused A2S reconciliation 7/7 PASS; broader payment/finance regression 39/39 PASS; Django check PASS with known warnings; migration drift none. On 2026-09-23 the isolated A2R video release worktree reproduced the same pre-run missing-secret boundary; after applying the documented CI-only environment contract, the release focused/related suite passed 12/12 with check/no-drift/compile/diff-check PASS.
**Prevention:** isolated Local worktrees must use explicit non-Production test-only Django environment variables before invoking framework tests; never copy Production secrets to satisfy a Local gate.

## ERR-49-191 - Fresh manual-payment activation backup initially hit Host disk quota
**Date:** 2026-09-20
**Observed:** the first fresh MySQL backup attempt for manual-payment activation failed with `OSError: [Errno 122] Disk quota exceeded`; no payment-setting write had started.
**Root cause:** accumulated deploy rollback directories exhausted the Host quota before the new gzip backup could complete.
**Correct fix:** verify the newest A2R rollback `20260920-160219-phase50-a2r-resume` by MySQL gzip checksum and Git bundle verification, then delete only the incomplete activation directory plus the older redundant A2R rollback. Reclaimed exactly 15,669,731 bytes. Product media, private media, current DB, environment and milestone backups were not cleanup targets.
**Verification:** a new rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-163425-phase50-a2r-manual-payment-activation` was created successfully; database gzip validation and SHA256 verification PASS.
**Prevention:** before stateful payment configuration, verify quota/headroom and retain the newest valid rollback plus milestone evidence; remove only explicitly redundant deploy backups.
**Security:** financial destination values are not written to Repository/docs/log output. If secure automation transport rejects raw financial data, enter it through the authenticated Admin form and continue with masked verification.

## ERR-49-190 - Chrome CLI dump-dom was not a reliable Production browser smoke on this Windows build
**Date:** 2026-09-20
**Observed:** first Chrome headless smoke returned exit 13 with `Multiple targets are not supported in headless mode`; after changing invocation, Chrome exited 0 but produced an empty dump-dom because the launcher/child behavior did not yield a reliable DOM artifact.
**Correct fix:** use the already-installed Python Playwright browser harness with channel `chrome` for Production smoke instead of treating Chrome CLI dump-dom as acceptance evidence.
**Verification:** Playwright Home/Store/Product #39/Checkout/Admin smoke PASS with HTTP/final-route checks, zero page errors, zero console errors and no server-error markers.
**Prevention:** Production browser acceptance on this workstation should use Playwright or another process-aware browser harness; a zero Chrome CLI exit without browser assertions is not sufficient evidence.

## ERR-49-189 - A2R post-merge Admin smoke used mojibake Persian markers
**Date:** 2026-09-20
**Observed:** the guarded A2R deploy created verified source/env/MySQL backups and fast-forwarded Production from `65d42e40979830b306e92457093aefe068086f66` to `0c9d328299a77c26fdef9450d985276178ecc120`, then stopped before Passenger restart because the read-only Admin render smoke reported `admin_readiness_marker_missing`.
**Evidence:** Production HEAD/worktree remained clean at `0c9d328…`; direct read-only render proved the Payment Readiness panel exists, `Merchant credential` exists, UTF-8 Persian content renders correctly, and no payment/merchant secret identifier is present. Inspection of the generated runner showed the two Persian marker literals had been transformed to mojibake during Windows file generation.
**Root cause:** non-ASCII assertion literals in a shell/Python runner generated through the Windows command path were encoding-sensitive even though the application template itself remained valid UTF-8.
**Correct fix:** replace runner assertions with stable ASCII structural markers (`id="phase50-payment-readiness-title"`, `Merchant credential`, `Provider:`) and use a dedicated resume runner from exact partial-promotion baseline `0c9d328…`. The resume runner takes a fresh verified source/env/MySQL backup before its own ff-only promotion.
**Safety:** no migration, payment settings write, gateway enable or Passenger restart occurred before the fail-closed stop. First verified rollback root: `/home/sfkilvrs/3dprinthub-deploy-backups/20260920-155814-phase50-a2r-payment-finance-admin`.
**Prevention:** deployment smoke assertions generated on Windows should prefer ASCII DOM ids/keys for transport-stable checks; localized copy is verified separately by application tests/browser acceptance.

## ERR-49-188 - A2R release-runner Local Bash validation initially hit Windows WSL shim and generated quote doubling
**Date:** 2026-09-20
**Observed:** the first Local `bash -n` resolved `C:\Windows\System32\bash.exe`, which is the WSL launcher and had no distro; after switching to Git Bash, syntax validation correctly exposed doubled single quotes introduced by the PowerShell here-string writer.
**Root cause:** generic `Get-Command bash.exe` selected the wrong Windows shim, and the first file-generation step escaped single quotes unnecessarily inside a single-quoted here-string.
**Correct fix:** use verified `C:\Program Files\Git\bin\bash.exe` for repository Bash syntax on this Windows workstation, inspect the generated file, normalize the accidental doubled quotes, and rerun `bash -n` under the changed condition.
**Verification:** Git Bash `bash -n` PASS, `git diff --check` PASS, payment/Admin regression 29/29 PASS. No Host or Production mutation occurred during this failure.
**Prevention:** Windows Local Bash gates must use the verified Git Bash path when WSL is not installed; generated shell scripts must be syntax-checked before commit/push.

## ERR-49-187 - Central project router parsing/Invoke-RestMethod defects exposed before A2R Production preflight
**Date:** 2026-09-20
**Observed:** after A2R Local PASS, `project-host.ps1 -Project 3dprinthub -Health` first treated the entire seven-project JSON array as one nested entry and emitted a combined display label, then after correcting array parsing reached a second PowerShell incompatibility where positional `Invoke-RestMethod GET URL` binding failed.
**Root cause:** PowerShell array wrapping `$reg=@(...ConvertFrom-Json)` preserved the top-level JSON array as one nested element in this runtime; the router also used positional REST arguments not accepted by the installed PowerShell web cmdlet.
**Correct fix:** outside repository source, back up the central gateway router to `D:\projects\.chatgpt-gateway\project-host.ps1.before-array-fix-20260920-1523.bak`; parse the JSON array directly; use named `-Method/-Uri` arguments for GET/POST; syntax-check before retry.
**Verification:** router syntax PASS and project selection now reaches the correct 3DPrintHub entry. The subsequent health request fails only because `127.0.0.1:22024` has no listener; no alternate project route was used.
**Prevention:** central router health must be smoke-tested on its installed PowerShell version after changes, including multi-entry JSON selection and authenticated GET/POST parameter binding.

## ERR-49-186 - A2R CI fixture missed module-level patch import
**Date:** 2026-09-20
**Observed:** A2R CI compiled successfully, passed Django system check and no-migration-drift, then failed only in `store/test_phase50_a2l_manual_payment.py` with `NameError: name 'patch' is not defined`. A previous edit did not add the module-level import because an unrelated function-local `patch` import made a broad text-presence check falsely report that the import already existed.
**Root cause:** the regression fixture used `patch.dict("os.environ", ...)` without a module-scope `from unittest.mock import patch`, and the first repair guard inspected the entire file instead of the import section.
**Correct fix:** normalize the malformed literal-newline test/command text, add the module-level `patch` import explicitly, and rerun the changed-condition CI gate rather than repeating the failed run unchanged.
**Verification:** GitHub Actions run `35499242459` on exact SHA `22437cbbfe263db9134c74fb1ed65b04eab015f8` completed SUCCESS. Compile, Django check, no unintended migrations, focused payment/Admin regressions and diff hygiene all passed.
**Prevention:** import-fix automation must inspect the module import section, not use a whole-file substring test that can be satisfied by nested imports.

## ERR-49-185 - Manual-payment bootstrap embedded payment destination data in repository source/tests
**Date:** 2026-09-20
**Observed:** A2R audit found that the historical manual-payment seed command and its regression fixture carried real payment destination identity directly in tracked source rather than using secure runtime configuration. The Admin singleton itself already existed and did not require a new model.
**Root cause:** the earlier Production bootstrap optimized for one-time activation and froze operator data into code/test constants.
**Correct fix:** remove destination literals from current source/tests; read values only from \`STORE_PAYMENT_*\` runtime environment or the existing Admin singleton; keep dry-run default; require explicit write/state flags; never echo financial values; use dummy test data only.
**Verification required:** canonical Windows Local compile/Django/no-drift/payment regressions before release promotion, then Production backup + masked read-back before any settings activation.
**Prevention:** operator/payment identity must never be embedded in tracked bootstrap code or regression fixtures. Configuration commands may log only configured-state booleans/counts, never full card/Sheba/account values.

## ERR-49-181 - Profile-driven re-publish falsely required Product.fixed_price = price_min
**Date:** 2026-09-19
**Observed:** after A2M/A2N deployed successfully, the controlled #625 retry reached the Production receiver but rolled back with `REPUBLISH_PARITY_MISMATCH: product.fixed_price: expected=1095000 actual=0`. No Product revision was committed by the receiver.
**Root cause:** `sync_desktop_profile_matrix()` correctly makes Profile/Variant rows the price authority and sets `Product.fixed_price=0`, while the republish verifier still applied the legacy fixed-Product rule and required `Product.fixed_price == price_min`. The persisted Catalog Profile range itself was current.
**Correct fix:** compute the expected active sales-profile matrix before Product price verification. When profiles exist, require `Product.fixed_price=0` and verify the authoritative `ProductCatalogProfile.price_min/price_max` plus Variant inputs/prices; retain the old fixed-price comparison only for products without an explicit profile matrix.
**Verification:** dedicated regression creates a profile-driven Product with range 1,095,000-1,215,000 and `Product.fixed_price=0`; parity must PASS. The failed acceptance was not retried unchanged.
**Prevention:** parity must compare each field to its current ownership model. A range value owned by ProductCatalogProfile/Variants must never be duplicated into the legacy Product fixed-price field.

## ERR-49-180 - Slicebox reference shadow created the visible rectangular line under the Hero
Date: 2026-09-19

**Observed:** the owner screenshot shows a dark Slicebox drop-shadow plus a faint rectangular bottom edge spanning the Hero frame, despite the wrapper/slider computed border and box-shadow being zero.
**Root cause:** the local wrapper CSS already hid `.p50k-slicebox .shadow`, but the runtime `onReady` callback explicitly executed `$shadow.show()`. The reference `shadow.png` therefore became visible after Slicebox initialized; the raster shadow image itself produced the dark shadow and visible rectangular lower edge the owner circled.
**Correct fix:** remove the legacy shadow DOM node from the Hero template and remove the runtime show path; keep arrows/dots and the original Slicebox 3D cuboid engine unchanged. Remove the unused wrapper shadow-image CSS. Bump Hero CSS/JS cache keys to `50.9.0`.
**Verification:** structural Hero tests updated to the accepted 1280px frame contract; 32/32 Hero/Profile/Import tests PASS after correcting the stale 840px test assertion. Node syntax and diff-check PASS.
**Prevention:** presentation tests must distinguish the vendored reference asset from required runtime behavior; a hidden decorative reference element must never be re-enabled by JS after CSS disables it.

## ERR-49-182 - Owner still saw historical Slicebox shadow band after no-shadow release
**Date:** 2026-09-20
**Observed:** owner screenshot shows a dark horizontal gradient band below the Home slider, with navigation dots over the band.
**Evidence:** current Production Home source is HTTP 200, cache key 50.9.0 and has no id="shadow". Release CSS already has border=0 and box-shadow=none on slider/perspective. The screenshot shape matches the earlier Example-4 #shadow/shadow.png strip.
**Root cause:** a legacy/cached Slicebox shadow node/style can survive client-side even though current server markup no longer renders it. Relying only on DOM removal in the current template does not hard-fail the historical visual artifact.
**Correct fix:** keep the template shadow-free, explicitly force any #shadow descendant to display/visibility/background/box-shadow none in wrapper CSS, remove a legacy #shadow node at runtime before Slicebox initialization, and bump the Hero asset cache key.
**Prevention:** visual retirement of a legacy third-party element requires both current-template removal and a cache-safe suppression contract until old markup/assets can no longer render.

## ERR-49-179 - Revision-7 republish ACK passed while stale active Variants survived
Date: 2026-09-19

**Observed:** Catalog #625 updated Site Product #39 to revision 7 and returned republish_parity.ok=true, yet Production still exposed five active Variants. Three CC-P rows matched the current Windows payload, while two old EP49-3F rows remained active with legacy 1g / 104500-Toman values. The public selector/API therefore mixed old and new weights/materials/prices.

**Root cause:** Desktop profile sync deactivated only missing CC-P rows and preserved unrelated active variants; later legacy material/color sync could also regenerate EP49 rows. The parity verifier counted only active CC-P rows, so extra active legacy rows were invisible to the ACK gate.

**Correct fix:** explicit sales_profiles_json is the sole active commerce authority; deactivate every ProductVariant not in the current matrix, skip legacy EP49 regeneration, and make parity fail when total active Variant count differs from the current Windows profile count.

**Image finding:** the current #625 batch contained only two selected/finalized images. The newly captured screenshot existed locally but was not selected/finalized by the Qt screenshot button, so the receiver correctly kept only the two batch-authoritative Product images.

**Verification:** focused Server gate 32/32 PASS; Django check/no migration drift/diff-check PASS. Production deploy and one changed-condition #625 republish remain required.

**Prevention:** same-identity republish success requires complete active-state parity, not subset parity. Current Windows Product-owned fields/media are replacement authority; stale active state must make the transaction fail closed.

## ERR-49-175 - Compact canonical Product media existed on disk but Production URL returned 404
Date: 2026-09-19

**Observed:** real #625 batch `desktop_catalog_v85_20260919_153311` completed receiver import with `republish_parity.ok=true`, Product #39 revision 6 and two exact canonical Product media rows, yet Windows public verification first could not discover the new namespace and, after checker correction, both discovered `/media/p/625/<sha12>/<seo>.webp` URLs returned HTTP 404.

**Root cause:** ERR-49-173 intentionally shortened persisted media names to `p/<desktop-id>/<sha12>/<seo-basename>`, but the Production DEBUG=False fallback route and `PUBLIC_STORE_MEDIA_PREFIXES` still allowlisted only `store/products|categories|seo`. The files physically exist under the effective Production `MEDIA_ROOT=/home/sfkilvrs/3dprinthub/media`; the URL namespace was not routed.

**Correct fix:** explicitly allow only the canonical public `p/` namespace in the public media view and DEBUG=False route. Do not expose `store/imported-models/` or any arbitrary MEDIA_ROOT path. Windows public verification separately accepts the legacy Product namespace plus canonical `/media/p/` only.

**Verification:** canonical media route test serves `p/625/cf6f0422f0cd/product-01.webp`; private imported-media/traversal remain rejected. Combined public-media/manual-payment/checkout/unified-import gate 18/18 PASS; Django check and no-migration-drift PASS.

**Prevention:** a storage-path contract change is incomplete until persisted field length, physical storage, public route allowlist and Windows public-verification parser are tested together.

## ERR-49-175B - Store checkout regressions used stale seeded-shipping test assumptions
Date: 2026-09-19

**Observed:** broader StoreCheckout tests initially failed before behavior execution because migration data already owned unique `ShippingMethod(code=post)`; after correcting that fixture, one old assertion called the now-wrapped shipping calculator without the required weight argument.

**Root cause:** the tests lagged the current migration/runtime contracts, not Production commerce behavior.

**Correct fix:** reuse/update the migration-seeded `post` row in test setup and call the current two-input shipping fee contract. Do not alter runtime shipping logic to satisfy stale tests.

**Verification:** StoreCheckout 6/6 PASS; combined gate 18/18 PASS.

## ERR-49-174 - Active PLA rates drifted and Site dynamic pricing diverged from Catalog
Date: 2026-09-19

**Observed:** the first strict-parity failure exposed Local PLA drift and an incomplete Site formula. After deploying that formula fix and repairing Local PLA, real #625 batch `desktop_catalog_v85_20260919_151926` failed closed again with expected Profile range 1095000-1215000 but persisted Site Profile range 705000-825000. Import reported no Filament/Variant parity mismatch.

**Root cause:** two boundaries were involved. First, active Local PLA service rates had drifted and the Site dynamic engine did not consume the complete Desktop formula. After those were fixed, a second stale-cache boundary remained: `sync_desktop_profile_matrix()` updated the CC-P Variants/Offer facts, but ProductCatalogProfile.price_min/price_max finalization depended on surrounding signal/wrapper ordering. The managed Variants were fresh while the persisted Profile range could remain from the pre-repair 0/70k service rates.

**Correct fix:** Desktop-managed `CC-P...` Variants calculate material + print + supervision + preheat + assembly from exact Desktop inputs. One reusable `finalize_product_variant_prices()` now owns managed-range recalculation and is called both by the Catalog Profile wrapper and immediately after the profile-matrix mutation boundary. Historical/manual Variants cannot dilute the range once CC-P rows exist.

**Verification:** exact regression seeds stale 705000-825000, syncs Bambu 150k/50k without preheat plus eSUN 150k/50k with 4h×30k preheat, and requires Profile 1095000-1215000. Relevant pricing/API + Unified Import E2E 12/12 PASS; Django check PASS with known warning; no migration drift.

**Prevention:** never weaken strict publish parity to hide price differences. Refresh mutable Filament data before Batch generation and require Site read-back range to match the same formula.

## ERR-49-173 - SEO-preserving content-addressed media path exceeded ImageField max_length
Date: 2026-09-19

**Observed:** after deploying the complete Republish parity contract, real Catalog Product #625 was sent three times in batches `desktop_catalog_v85_20260919_021123`, `...21134` and `...21147`. FTP completed, but every receiver import rolled back with MySQL `DataError: (1406, "Data too long for column 'image' at row 1")`. Windows correctly kept the publish failed; the subsequent Site->Instagram action therefore had no newly ACKed public Product URL and reported one item without a valid public link.

**Root cause:** Django `Product.main_image` and `ProductImage.image` use the default persisted max length of 100 characters. The first content-addressed path design preserved the exact SEO basename but used long prefixes. For the real filename `mini-articulated-skeletal-spinosaurus-3d-print-01.webp`, the main path was 98 characters while the Gallery path was 106 characters, so the Gallery insert exceeded the MySQL column contract.

**Correct fix:** keep the exact SEO basename and content-addressing, but use one compact Product namespace `p/<desktop-id>/<sha12>/<seo-basename>` for both main and gallery FieldFiles. The copy boundary reads the actual field max length, refuses any final path beyond it, reuses identical bytes idempotently, and fails closed on an unexpected hash collision instead of expanding to an overlong full digest path.

**Verification:** representative #625 filename regression now asserts both main/gallery stored names stay within their real model max length while preserving the exact basename; focused unified-import/Profile/Hero gate 18/18 PASS; compile/check/no-migration-drift PASS.

**Prevention:** any new public media storage layout must be validated against the persisted Django field `max_length` using the longest real SEO filename before Production deploy. URL cleanliness is not sufficient; DB path length is part of the media contract.

## ERR-49-172 - Republish ACK accepted partial Product parity and public media filename churn
Date: 2026-09-19

**Observed:** owner re-published an already published Catalog Product and Windows recorded `server_status=updated` / cleared `needs_update`, while the owner still saw stale or unexpected Product facts. Real Product #625 -> Site Product #39 proved that the receiver revision advanced to 5 and current image bytes/active Profiles reached MySQL, but ACK success only proved HTTP 200 + visibility. Public Product media filenames accumulated random Django storage suffixes on every resend, and the Variant API exposed manufacturer as a brand alias.

**Root cause:** `ack_item_confirms_publish()` and the receiver ACK had no complete post-import parity gate. `phase34b_publishing._sync_product_images()` unconditionally re-saved Product media into collision-prone shared directories, so Django renamed repeated filenames. Product Profile sync also collapsed explicit manufacturer into brand, and the Variant API repeated brand as manufacturer.

**Correct fix:** receiver now runs a fail-closed post-import parity contract inside the same transaction. Desktop-owned title/SEO, price range, current selected media count + SEO basename + SHA256, active sales-profile keys, material/brand/manufacturer/color, weights, print time, dimensions, fixed override and filament pricing inputs must match the current Batch. Any mismatch raises `REPUBLISH_PARITY_MISMATCH` and rolls back the Product transaction, so existing Windows clients do not clear dirty state. Product media now uses a Product-specific content-addressed directory while preserving the exact SEO basename; identical bytes reuse the same path and changed bytes get a new hash directory without deleting history. Manufacturer is preserved independently through DB sync and Variant API.

**Regression:** focused Import/Republish/Hero/Profile/Admin/Visibility suite 37/37 PASS. New E2E assertions prove exact public SEO basename, idempotent path reuse and full transaction rollback on a deliberately wrong media SHA. A distinct manufacturer-vs-brand regression also PASSes.

**Intermediate test note:** one broader Filament UI test was intentionally not retried unchanged because it asserts an unrelated `filament_visual_options` template marker absent from this Production-based Release lineage. Exact touched Filament pricing/API methods were selected instead and PASS.

**Prevention:** an ACK may clear `needs_update` only after the receiver proves parity for every Desktop-owned Product surface; HTTP 200/visibility alone is not publication success.

## ERR-49-171 - Product Hero source fallback could collapse mobile Slicebox
Date: 2026-09-19

**Observed:** after Slicebox vendor assets were restored, Chromium showed `ready=1` and real Example-4 transitions, but the first source-only MakerWorld Hero image remained 0x0 and mobile Slider height collapsed.

**Root cause:** active Product-backed and source-only fallback slides were mixed in one ordered query, so an external fallback could become the current first image even after Store Products existed.

**Correct fix:** when any active Product-backed curated Hero exists, only Product-backed slides feed the Slicebox; approved source-only slides remain an empty-Store fallback. The Slider also reserves a 16:9 box on mobile/desktop so remote timing cannot collapse layout.

**Prevention:** customer-facing Product Hero must not depend on external source hotlinks once Product-owned media exists.

## ERR-49-170 - New collectstatic vendor directories inherited private 0700 mode
Date: 2026-09-19

**Observed:** the first A2L site-priority deploy completed its source/MySQL/readiness/static-hash/HTTP gates, but real Chromium showed `data-p50k-ready` unset, hidden Slicebox controls, and 404 + `text/html` MIME responses for every `/static/vendor/slicebox/...` CSS/JS asset. Direct filesystem verification showed the files existed with mode `0644` while newly created parent directories `static/vendor` and `static/vendor/slicebox` were `0700`.

**Root cause:** the guarded deploy runner starts with `umask 077`; `collectstatic` created brand-new vendor directories under that private umask. Existing top-level static directories were already web-traversable, so the earlier hash/HTTP checks of A2K wrapper CSS/JS passed and masked the new-directory traversal failure.

**Fix:** keep the runner private by default, but run `collectstatic` under temporary `umask 022`, then normalize only the Slicebox vendor directory tree to directory mode `0755` and file mode `0644`. A dedicated GitHub-first permission hotfix records source/.env backup plus before/after mode manifest and byte hashes, then requires all four vendor CSS/JS assets to return HTTP 200 with correct MIME/body markers.

**Prevention:** every deploy that introduces a new public static subdirectory while using restrictive umask must explicitly establish web-traversable directory permissions and verify the nested public URLs, not only source-vs-collected hashes.

## 2026-09-16 - ERR-49-147 A2J Hero seed exceeded persisted description length
**Observed:** the first Production A2J four-slide seed stopped on MySQL `Data too long for column 'description'`; the Hero was not accepted live at that point.

**Read-only verification:** Production MySQL column `HomepageHeroSlide.description` is `varchar(480)` and the Django model max length is also 480. Migration plan was empty. Store remained `0/0/0` and the failed seed transaction fully rolled back to zero active Hero slides.

**Root cause:** `website.phase49_persian_sales_hero` is a later runtime patch over the older bounded Hero helper. Its sales-copy resolver accepted description text up to 1200 characters and rebound the legacy resolver/pre-save path. On real Production asset 119, `hero_suggestions()` returned 498 characters, exceeding the persisted 480-character contract. This was runtime contract drift, not database/schema drift.

**Correct fix:** derive `HERO_DESCRIPTION_MAX` from the model field; bound `_asset_description`, effective description and pre-save persistence to that value; give the four A2J seed slides explicit short descriptions and still slice Seeder persistence to the model maximum. Preserve the 1200-character richer sales-copy builder for non-persisted contexts rather than weakening the database contract.

**Regression:** focused Hero/Persian/Seeder suite 29/29 PASS; broad Hero suite 90/90 PASS; Python compile, Django check, `makemigrations --check --dry-run` and diff-check PASS. Rollback branch `backup/pre-err49-147-a2j-description-bound-20260916` points to `f5aa5af1e3cea39f6a04099eec6ad5696e30a3ad`.

**Production recovery/verification:** source was promoted GitHub-first and seed resumed from verified rollback evidence. Production release source is `859b9e77de1c8ecd5c53a9c395382b35579f78b4`; four slides assets `119,120,135,136` are active with description lengths 82/75/78/77; Store remains empty and migration plan zero. Backup root `/home/sfkilvrs/3dprinthub-deploy-backups/20260916-030333-phase50-a2j-description-seed` passes source-bundle, MySQL-gzip, Hero-JSON and checksum verification. Desktop/mobile browser acceptance PASS.

**Prevention:** every value persisted into a bounded model field must be bounded at the final persistence boundary, especially when runtime monkey-patches/rebindings replace an older helper. Seeder tests must include an overlong real-world-style description and assert against the model field max length, not a duplicated magic number.

## 2026-09-15 - ERR-49-146 RECOVERED / watchdog contract reverified
Owner ran the repository bootstrap once from cPanel. `127.0.0.1:22024` returned to LISTENING and authenticated bridge health is `ok=True`, version `1.0.0`, base `/home/sfkilvrs/3dprinthub`. A tunnel-side `crontab -l` probe then proved the required one-minute `3DPrintHub reverse tunnel watchdog` entry is installed exactly with `flock` and `phase50_reverse_tunnel_bootstrap.sh`. Normal operations therefore return to Remote-Desktop Local work + reverse-tunnel Host deployment; owner cPanel entry is break-glass only.

## 2026-09-15 - ERR-49-146 3DPrintHub reverse watchdog stopped; no authorized Host execution channel
**Observed:** Windows `127.0.0.1:22024` is closed. Host private `watchdog.log` and `tunnel.pid` stopped updating on 2026-09-14; `tunnel.log` ends with `Connection reset by peer` / `Broken pipe`. Windows authorized-key fingerprint exactly matches the Host tunnel-key fingerprint, and Windows OpenSSH is healthy for the same Host source IP through another isolated project identity, so the 3DPrintHub failure is not a key mismatch or global Windows SSH outage.

**Root cause boundary:** the accepted one-minute cPanel cron/watchdog is no longer executing. FTPS exposes files only and advertises no command execution. The stored FTP credential is not a cPanel API credential (HTTPS 2083 read-only probe returns 401). Repository has no `.cpanel.yml`, GitHub deploy workflow, or alternate direct inbound Host SSH path.

**Safety response:** do not upload permanent source over FTPS, do not borrow Asal/Retoucher tunnels, do not bypass cPanel authentication, and do not mutate Production DB/Store until GitHub-first Host execution is restored.

**Recovery:** restore only the documented 3DPrintHub cPanel cron or run the repository bootstrap from the cPanel Terminal; then require `22024` listener + authenticated bridge identity before running `phase50_client_handoff_deploy.sh`.

## 2026-09-14 - ERR-49-145 Qt6 CI retained obsolete three-large-column gallery assertion
**Observed:** GitHub run `34864938351` for ERR-49-144 failed one test: `test_image_stage_uses_three_large_column_cards_with_size_and_seo_facts`, asserting `grid.columns == 3` while the accepted runtime intentionally uses four compact columns. All neighboring tests in that job passed; three other workflows on the same commit also passed.

**Root cause:** the visual contract test from the earlier large-card layout was not included in the first focused 77-test regression set. The implementation and owner requirement had moved to a compact four-column gallery, but this older parity assertion still encoded the superseded design.

**Correction:** rename/update only that parity contract to require four compact columns while preserving its image width/height/bytes/Alt and Slider assertions. No runtime, database, migration, publish or media behavior changed by this correction.

**Verification:** exact failed GitHub suite (`tests.test_phase49_3i42_qt6_foundation` + `tests.test_phase49_3i42b_core_parity`) now passes 23/23 locally. Do not rerun the failed GitHub command unchanged; push the changed test condition and require a fresh green workflow.

**Prevention:** when an owner-requested visual contract intentionally changes density/layout, search all parity tests for the old design wording and assertions in addition to running the focused feature suite.

## 2026-09-14 - ERR-49-144 Published lifecycle and Product gallery conflated dirty/source state with customer-visible state
**Observed:** already-published Products disappeared from the Qt `Sent / Published` workspace after any Local edit set `needs_update=1`. Older Products could also show roughly 60 broken/empty image cards because the gallery iterated raw source URLs even when only 16 or 25 local files actually existed; the three-column cards were unnecessarily large.

**Root cause:** the Published filter and lifecycle badge treated `needs_update=0` as part of publication identity instead of as a separate republish state. Separately, Qt display count/card construction conflated source URL evidence with locally renderable media. The strict publish resolver intentionally refuses index guessing, but that strict mutation/publish rule was incorrectly reused as the only UI display path for legacy files.

**Correct fix:** an uploaded Product with a server identity remains in Published regardless of `needs_update`; the existing Work Queue simultaneously carries dirty/ready republish work. ImageCore now has a UI-only factual local-file resolver and separate source-image count. Exact current mappings remain preferred; legacy local numbered files can be shown read-only; unmapped display-only cards have selection/primary/slider/SEO/delete controls disabled. The strict SEO/publish mapping in `phase49_3c_image_pipeline` is unchanged. Gallery density returns to four compact columns.

**Verification:** canonical Catalog read-only probe: Published=19; Product #33 source=60/display=16, #34=60/25, #63/#628/#634=2/2 with their finalized SEO WebPs preserved. Dedicated 3I.47 regression is 9/9 PASS; combined 3I.47 + 3I.42C3 + 3I.49 + 3I.52C suite is 77/77 PASS. One first broader run failed only because the old republish test asserted Published count=0 after a dirty edit; after review, the test contract was changed to require the same Product in both Published and Work Queue. No failed runtime command was repeated unchanged.

**Rollback:** `backup/pre-err49-144-published-gallery-regression-20260914` -> `b85f946094ffeb0aea406ebaf6603273a7ef49ed`.

**Prevention:** lifecycle identity, republish dirtiness, source media evidence, local-display media and strict publish media are distinct contracts. Tests must cover all five explicitly; never make a UI visibility/count rule stronger by reusing a fail-closed publication rule.

## 2026-09-14 - ERR-49-143 focused unittest invoked from wrong module root
**Observed:** the first focused ERR-49-142 regression command ran from repository root and failed before executing tests with `ModuleNotFoundError: No module named app`.

**Root cause / correction:** Catalog Center tests import the mature `app.*` package relative to the `catalog_center` runtime root. The failed condition was not repeated unchanged; the suite was rerun from `D:\\projects\\3DPrintHub\\catalog_center` with the verified project venv and passed 11/11.

**Prevention:** run Catalog Center unittest modules from the Catalog Center runtime root (or set the equivalent verified import path); do not classify import-root harness failures as runtime defects.

## 2026-09-14 - ERR-49-142 publish-gate canonical-profile blocker text was corrupted
**Observed:** the fail-closed canonical Sales Profile check worked, but its operator-facing missing-data message in `phase49_3i49_site_publish.py` had been persisted as question marks.

**Root cause / correction:** prior Windows text-boundary corruption affected only the diagnostic literal. The blocker was restored to a Persian UTF-8 message and the regression now asserts the exact message and rejects `????` corruption.

**Verification:** focused Catalog bulk-publish suite 11/11 PASS, touched compile PASS, `git diff --check` PASS. Rollback branch `backup/pre-err49-142-publish-gate-message-20260914` points to `1ccc0ae...`. No Catalog/Production data or Host runtime was changed by this source hotfix.

## 2026-09-14 - ERR-49-139 Product #62 repair harness safety catches
**Observed:** the first preview used system Python and stopped on missing Pillow before any backup/write. A later preview proved all numeric/Offer facts but Persian inline literals crossed PowerShell as `????`; this affected only the disposable preview copy. A byte-SHA guard later found the canonical SQLite file bytes differed from the backup even though no intended write had occurred.

**Root cause / correction:** use the verified project venv (`D:\projects\3DPrintHub\.venv\Scripts\python.exe`), pass Persian test literals as ASCII-safe Unicode escapes, and never infer SQLite logical mutation from file SHA alone. The byte mismatch was investigated read-only: integrity OK, schema equal, 22/22 table logical hashes equal, Products #62/#84/#628/#634 equal, relevant Offers equal, page/freelist counts equal. Only after that proof was a fresh backup taken and the canonical CommerceCore write allowed.

**Prevention:** Product repair previews must run against a copy first, use the project runtime, use encoding-safe payloads, and require logical SQLite forensics when a checksum changes unexpectedly. Never disable the checksum guard merely to continue.

## 2026-09-14 - ERR-49-140 stale-public deploy transport blocked before Host Git mutation
**Observed:** Local/live GitHub reached `07772ca...` and CI passed, but the current remote-command safety layer rejected Host Git mutation commands. Read-only Host probes and backup creation still work. Production therefore intentionally remains clean `70a74e6...`.

**Correction / prevention:** do not bypass the execution safety boundary and do not edit Production source directly. Keep the verified rollback bundle `/home/sfkilvrs/3dprinthub-deploy-backups/20260914-151721-phase50-stale-public-orderability`, and promote the approved GitHub commit only through an authorized project-standard Host execution path.

## 2026-09-14 - ERR-49-141 repeated Host `/dev/fd` incompatibility in a premerge probe
**Observed:** a read-only premerge allowlist probe used Bash process substitution and stopped with `/dev/fd/63: No such file or directory`. The printed delta was correct and no merge/DB write occurred.

**Root cause / prevention:** this is the already-known ERR-50-010 Host constraint. Do not use `< <(...)` on this cPanel Host; use normal temporary files or Python. The failed command must not be rerun unchanged.

### ERR-49-137 ? PowerShell wrapper reported failure after remote runner had already PASSed
**Date:** 2026-09-14
The orderable-contract runner completed with remote `ok=True`, `returncode=0`, exact final HEAD `70a74e6...`, clean worktree and `PHASE50_ORDERABLE_PUBLISH_CONTRACT_DEPLOY=PASS`, but the outer Windows command checked stale/unreliable `$LASTEXITCODE` after invoking a PowerShell script and threw `remote orderability deploy failed`. Production was verified read-only afterward and was healthy. Do not rerun the deploy. Prevention: inspect the structured Bridge result (`ok` + `returncode`) for `.ps1` operator calls instead of `$LASTEXITCODE`.

### ERR-49-138 ? Previously active non-orderable Product could remain public after visibility failure
**Date:** 2026-09-14
**Observed:** Production #18/#19 were already active from the older weak visibility contract but each had zero truly orderable Variants. The new visibility function raised inside `transaction.atomic()`, which is correct for a new invalid publish but would roll back any attempted deactivation of a stale public Product.

**Root cause:** visibility rejection and stale-public cleanup shared the same exception path.

**Fix:** if the Product was already public/indexed, clear `is_active`, `robots_index`, and `robots_follow`, save that state, return the non-visible decision and let the importer commit it as `publish_incomplete`. New invalid Products still raise before publication. Importer only increments Product count for `visibility.visible=True`.

**Verification:** compile PASS; 19 visibility/unified-import/Variant tests PASS; no migration drift; diff-check and dedicated runner Bash syntax PASS. Rollback `backup/pre-err49-138-stale-public-orderability-20260914` -> `70a74e6...`.

### ERR-49-135 ? Store visibility ACK could pass while every customer Variant was non-orderable
**Date:** 2026-09-14
**Observed:** #62/#84 imported successfully, public Product/media returned HTTP 200 and ACK reported `visible_on_store=true`; real browser QA found Cart disabled. Variant API returned `orderable=false` for every Variant.

**Root cause:** older Catalog rows had empty `sales_profiles_json` / `sales_profile_ledger_json`, but Desktop publish gate did not require canonical Profile data. Host therefore created legacy fallback Variants. Final Store visibility required active Variant + price but did not reuse the real customer orderability rule (stock status + tracked inventory/backorder + filament color stock).

**Correct fix:** require at least one canonical sales Profile before Desktop FTP; centralize customer orderability in `store.phase50_orderability.variant_is_orderable`; use the same helper in Variant API and final Catalog visibility; require `orderable_variant=true` before Store-visible ACK. Repair already-published #62/#84 through mature Commerce Profile bootstrap and republish the same source/Site identities; do not hand-edit Production Variants.

**Safety:** no migration, no price invention, no inventory invention, no direct Production source edit. #43 stays blocked because Material/Color are factual operator inputs. Rollback branch: `backup/pre-err49-135-orderable-publish-contract-20260914` -> `e9e2257...`.

**Verification:** local Python compile PASS; Store 35 tests PASS; Catalog Profile/Publish 19 tests PASS; Django check PASS with known warnings; no migration drift; migration plan empty; diff-check; dedicated runner Bash syntax/contract PASS. Production deploy and #62/#84 repair remain next.

**Prevention:** strict Product publication acceptance must mean at least one Variant can actually be ordered by the same rule the customer API uses. Public HTTP 200 + active/priced Variant alone is insufficient.

### ERR-49-136 ? exact-text fixture patch anchors failed before write
**Date:** 2026-09-14
Several local test-fixture edit attempts used Unicode/line-ending-sensitive exact anchors and stopped with anchor-not-found errors before writing the file. The failed commands were not repeated unchanged. The fixture was patched using deterministic line/ASCII field anchors instead, then `git diff --check` and tests passed. Prevention: for mixed Persian/CRLF files, prefer line-structured or ASCII-key anchors over large exact Unicode blocks.

### ERR-49-134 - Live browser DOM diagnostic embedded invalid inline JavaScript
**Date:** 2026-09-14
**Observed:** after correcting the hidden-select issue, a diagnostic-only `evaluate_all` expression failed with JavaScript `SyntaxError` before reading the Product DOM.
**Root cause:** nested quote/escape complexity in the inline diagnostic expression; Production page was not the failing boundary.
**Correct fix:** do not rerun the expression unchanged; read DOM nodes with Playwright's Python locator API instead. The corrected DOM inspection returned HTTP 200, real guided steps and canonical Cart form.
**Prevention:** prefer locator APIs for acceptance diagnostics; reserve inline `evaluate` for small syntax-stable expressions.

### ERR-49-133 - Live browser acceptance tried normal select on intentionally hidden native fallback
**Date:** 2026-09-14
**Observed:** first live Product browser QA timed out at `select_option` because `#variant-select` is intentionally hidden after guided progressive enhancement.
**Root cause:** harness treated the native fallback as the primary visible control even though the Phase50 guided selector correctly hides it when JS is ready.
**Correct fix:** do not repeat unchanged. Inspect the live guided DOM and drive visible `[data-step]` buttons; keep the native select only as fallback contract. Final QA for #628/#634 PASSed through visible customer controls and intercepted Cart POST.
**Prevention:** Production browser acceptance must follow the user-visible enhanced path first; hidden native controls are fallback evidence, not the default interaction target.

### ERR-49-132 - Local Bash syntax gate selected WSL stub instead of Git Bash
**Date:** 2026-09-14
**Observed:** deploy-runner syntax validation stopped before parsing the runner because `Get-Command bash` resolved to the Windows WSL launcher and no Linux distribution is installed.
**Root cause:** the validation harness treated a generic `bash` command name as an implementation guarantee on this Windows machine.
**Correct fix:** do not rerun the unchanged command; select the verified Git for Windows executable explicitly (`C:\Program Files\Git\bin\bash.exe`) and run `-n` there.
**Verification:** Git Bash parsed `phase50_owner_license_hotfix_deploy.sh` successfully; no-migrate/no-collectstatic and required deployment markers also PASS.
**Prevention:** Windows repository Bash syntax gates must use the verified Git Bash path unless a real WSL distribution is explicitly verified first.

### ERR-49-131 - Host ignored explicit owner source/license approval during bounded Product publish
**Date:** 2026-09-14
**Observed:** the first bounded retry candidates Product #628 and #634 passed all Windows stages/media and reached FTP/Bridge, but Host ACK returned `review_required`; `published=0`, so neither was falsely transitioned to uploaded.
**Initial diagnosis corrected:** blocking every raw `commercial_status=review` on Windows would contradict the repository's explicit 2026-09-01 owner policy. `source_license_owner_approved=1` is the separate business approval authority; source license status/text must remain evidence and must not be fabricated.
**Root cause:** Windows readiness and `Database.exportable()` already accepted owner approval, but Host `phase37_import_catalog_center`, `ImportedPrintAsset.can_convert_to_fixed_product`, and `phase49_catalog_visibility` checked only the raw commercial status. The same Batch therefore passed Desktop but failed Host.
**Correct fix:** define one Host effective-license rule: explicit owner approval OR raw status in `allowed/owned/public_domain`; preserve `commercial_status` unchanged. Persisted Batch owner approval is read from `source_payload.desktop_catalog_v85` for the mature conversion property. `review` without owner approval remains blocked.
**Regression path:** the first positive E2E exposed the old conversion-property gate via ValidationError, so that underlying condition was fixed before rerun. The next run reached successful conversion and exposed only a stale test expectation (`editorial_status` becomes mature lifecycle `product`, not interim `printable`); test was aligned without weakening runtime.
**Verification:** focused 9 Django PASS; broader 16 Site PASS; 18 Catalog owner-policy/bulk-publish PASS; compile/check/no migration drift/empty plan/diff-check PASS.
**Prevention:** every business approval override accepted by Windows export must be represented explicitly in the Batch and enforced identically by Host import, conversion and Store visibility; never translate that approval into fabricated source-license evidence.

### ERR-49-130 - Production documentation update repeated the reserved PowerShell `$Host` variable failure
**Date:** 2026-09-14
**Observed:** after successful Production deploy/acceptance, a multi-document PowerShell update again attempted to assign a here-string to `$Host` and stopped after writing the documents that appeared earlier in the command. This is the same underlying condition already documented by ERR-49-119.
**Root cause:** the new documentation command violated the existing prevention rule and reused the read-only automatic variable name `$Host`.
**Correct fix:** do not reset valid partial writes. Inspect `git status`/diff and file readback, then continue only the missing document with a non-reserved variable name (`$hostEntry`).
**Verification:** CURRENT_STATE/ROADMAP/master/CHANGELOG/REQUESTS/PROJECT_CONTEXT/PATHS partial writes were confirmed intact; HOST_CONSTRAINTS was then updated separately. No source/runtime/Production mutation was caused by this documentation harness error.
**Prevention:** PowerShell documentation payload variables must never use automatic/reserved names; reuse the ERR-49-119 safe naming rule explicitly in future multi-file edits.

### ERR-49-129 - Production browser QA output hit Windows cp1252 on Persian text
**Date:** 2026-09-14
**Observed:** Product page loaded HTTP 200 and Hero QA had already passed, but the first Product browser harness stopped while printing the Persian H1 with `UnicodeEncodeError` from the Windows cp1252 console boundary.
**Root cause:** the diagnostic script printed Persian text directly to a legacy console encoding; the web page/runtime itself was healthy.
**Correct fix:** keep browser behavior unchanged and make diagnostic output ASCII-safe with `json.dumps(..., ensure_ascii=True)` before continuing Product controls/image/cart inspection.
**Verification:** corrected harness completed Product page inspection, selector/price/cart wiring and media diagnostics successfully.
**Prevention:** Remote Windows acceptance scripts should serialize non-ASCII UI text safely instead of relying on the process console code page.

### ERR-49-128 - Read-only Product #63 receipt probe guessed a nonexistent `event_type` column
**Date:** 2026-09-14
**Observed:** the first read-only acceptance query successfully returned Product #63 state, then failed on `sync_receipts.event_type` because the actual table uses `status`.
**Root cause:** the diagnostic query guessed the receipt schema instead of introspecting it first.
**Correct fix:** do not rerun the guessed query. Inspect `PRAGMA table_info(sync_receipts)` read-only, then query the verified columns `id, product_id, batch_uuid, status, server_id, payload_json, created_at`.
**Verification:** the corrected read-only query recovered the real successful ACK and the runtime strict predicate returned `True` with Product #63 still `uploaded` and sync error empty.
**Prevention:** SQLite diagnostic/acceptance probes must introspect actual schema before referencing columns, even when similar event-ledger tables use different names.
### ERR-49-127 - PowerShell rollback push refspec was corrupted by colon interpolation
**Date:** 2026-09-14
**Observed:** the first rollback-branch push failed locally with `fatal: invalid refspec 'refs/heads//heads/backup/pre-phase50-a2i-combined-deploy-20260914'`. The local rollback branch itself had already been created correctly at `b1bbdeec2db2f3876def2fd1c61d17db01e67fb7`; no source, Production or database mutation occurred.
**Root cause:** PowerShell parsed `$rb:refs` inside a double-quoted refspec as a colon-qualified variable expression instead of the intended `$rb` value followed by a literal colon.
**Correct fix:** inspect the partial result, verify the local rollback ref and SHA, then change the command condition to use explicit `${rb}` boundaries in `refs/heads/${rb}:refs/heads/${rb}`. The corrected push created the remote rollback branch at the exact expected SHA.
**Verification:** `git show-ref`, `git rev-parse` and live `git ls-remote` all report the rollback branch at `b1bbdeec2db2f3876def2fd1c61d17db01e67fb7`.
**Prevention:** when a PowerShell interpolated variable is immediately adjacent to `:`, delimit the variable with `${...}` or construct the refspec from separate literal components; never rerun the malformed refspec unchanged.
### ERR-49-126 - A2G deploy-runner contract scan initially matched a descriptive NO COLLECTSTATIC banner
**Date:** 2026-09-13
**Observed:** the first Local runner gate passed compile, focused Bridge tests, Django check and no-migration drift, then the safety scan stopped on `FORBIDDEN_COLLECTSTATIC_FOUND` even though the runner contained no collectstatic command.
**Root cause:** the test scanned for the bare word `collectstatic` and matched the banner text `NO ... COLLECTSTATIC`.
**Correct fix:** change only the test condition to search for an executable `manage.py collectstatic` command boundary; keep the runtime runner unchanged. Also verify `manage.py migrate` independently.
**Verification:** Bash syntax, `git diff --check`, `manage.py migrate` absence and `manage.py collectstatic` absence PASS.
**Prevention:** safety scanners must match executable command forms rather than descriptive denial text; do not weaken the runner to satisfy a naive grep.

### ERR-49-125 - Unified Bridge exposed private imported working-media URLs for a published Product
**Date:** 2026-09-13
**Observed:** controlled Product #63 was publicly healthy under `store/products/gallery/`, but Bridge Product image payloads still returned `/media/store/imported-models/gallery/...`, which correctly returned HTTP 404 on Production.
**Root cause:** `catalog_bridge.unified_views._image_rows()` and Hero `selected_image_url` serialized `ImportedPrintAssetImage.image.url` directly. That field is working-media identity, not a public Store media contract.
**Correct fix:** preserve ImportedPrintAssetImage IDs for Desktop sync identity, but resolve the public URL by matching the imported image basename to Product-owned `ProductImage`; fall back to Product main image and only then a safe HTTP(S) remote source. Never widen Production routing to expose imported working-media.
**Verification:** both real Product-owned Flexi Gecko gallery WebPs return HTTP 200/image-webp while the imported working-media URL remains correctly 404; Local Bridge/Hero/Admin focused suite 31/31 PASS; no migration drift.
**Prevention:** every Bridge surface that represents public Product/Hero media must obey the same Product-owned media boundary as the Storefront. Tests must assert both the expected public URL and absence of `/media/store/imported-models/`.
### ERR-49-124 - Browser JS was initially executed as Node runtime during A2H validation
**Date:** 2026-09-13
**Observed:** direct `node static/js/theme-preview.js` reached valid browser code and failed with `ReferenceError: document is not defined`.
**Root cause:** a browser DOM script was executed as a Node application instead of syntax-parsed.
**Correct fix / prevention:** do not repeat the runtime command. Use `node --check` for syntax and the real Playwright browser gate for DOM behavior. Both now PASS.

### ERR-49-123 - New Persian theme-toggle literal was corrupted at the PowerShell write boundary
**Date:** 2026-09-13
**Observed:** the first compact theme-toggle edit rendered `????` even though layout behavior worked.
**Root cause:** Persian literal text crossed the remote PowerShell text boundary used for the source edit.
**Correct fix / prevention:** restore mature Persian strings from Git HEAD and encode the newly inserted short label as HTML numeric entities; verify no question-mark corruption and then verify browser-visible Persian text. Final browser gate PASS.

### ERR-49-122 - Local Django SQLite lag blocked A2H Home visual QA
**Date:** 2026-09-13
**Observed:** Local `/` returned HTTP 500 with `no such column: website_material.catalog_description` while A2H Hero code itself parsed correctly.
**Root cause:** effective Local SQLite had not applied already-existing Website 0024 and Store 0041/0042 migrations.
**Correct fix / safety:** verify SQLite identity and exact migration plan; create checksum-identical backup `D:\projects\3dprinthub-backups\phase50-a2h-local-django-20260913-122930`; then apply only the existing pending Local chain. Post-plan is empty and Home returns 200. Production DB was never touched.
**Prevention:** real Local browser QA must verify Local migration plan first when source references schema newer than the developer SQLite; never interpret a stale Local schema as a Hero/template defect.

### ERR-49-121 - cPanel FTPS root is account-chrooted for private tunnel state
**Date:** 2026-09-13
**Environment:** WinSCP explicit FTPS to the Production cPanel account.

**Observed:** requesting `/home/sfkilvrs/.config/reverse-host-bridge/3dprinthub/...` failed even though bootstrap had created the private state. Listing `/.config/reverse-host-bridge/3dprinthub/` succeeded.

**Root cause:** the FTPS session root maps to `/home/sfkilvrs`; supplying the absolute filesystem home path duplicated the account-home prefix at the FTP boundary.

**Correct fix / prevention:** keep filesystem paths and FTPS-chroot paths distinct. For shell/bridge use `/home/sfkilvrs/...`; for this WinSCP account use `/.config/...`. Never infer one namespace from the other without verification.

### ERR-49-120 - Unelevated Windows `sshd -t` returned 255 despite healthy service/config
**Date:** 2026-09-13
**Environment:** owner Windows OpenSSH validation through a non-elevated Remote Desktop process.

**Observed:** manual `sshd -t` returned 255 with no parser diagnostic while the `sshd` service remained Running and listening. Host private-key ACL checks returned Access Denied. Windows OpenSSH Event Log then proved successful public-key authentication from Production Host `89.39.208.237`.

**Root cause:** the non-elevated process could not read protected `C:\ProgramData\ssh\ssh_host_*_key` private keys; the return code alone was not evidence of invalid `sshd_config`.

**Correct fix / prevention:** validate config elevated when required, or distinguish parser failure from host-key ACL by service/listener/Event Log evidence. Never tear down a working tunnel profile solely because unelevated `sshd -t` returns 255.

### ERR-49-119 - PowerShell reserved `$Host` variable stopped tunnel documentation update safely
**Date:** 2026-09-13
**Environment:** Windows repository documentation update through Remote Desktop Commander.

**Observed:** the first multi-document update wrote CURRENT_STATE/ROADMAP/PATHS, then stopped when the script attempted to assign a here-string to `$Host`, a read-only automatic PowerShell variable. Later files were not written by that command.

**Correct fix:** inspect and preserve the valid partial diff, continue with non-reserved variable names and absolute repository-rooted paths, and do not reset the earlier valid writes.

**Prevention:** never use PowerShell automatic/reserved names such as `$Host` for document payload variables; fail-fast and inspect partial writes before continuation.

### ERR-49-118 - First elevated Windows tunnel bootstrap stopped after backup before security mutation
**Date:** 2026-09-13
**Environment:** owner Windows OpenSSH onboarding for 3DPrintHub reverse management.

**Observed:** bootstrap v1 returned nonzero after creating only an `sshd_config` backup; tunnel user, Match block, authorized-key file and firewall rule were absent and sshd remained healthy.

**Root cause:** the initial user-creation path relied on `net user` empty-password semantics that were not valid in this environment.

**Correct fix:** change the condition before retry: use `New-LocalUser -NoPassword`, retain dedicated non-admin/no-group identity, validate `sshd -t`, then create the source-restricted firewall rule and restart sshd. Bootstrap v2 passed; `PrintHubTunnel` exists, only remote forwarding to `127.0.0.1:22024` is allowed, firewall is restricted to `89.39.208.237/32`, and sshd is running.

**Prevention:** use verified LocalAccounts cmdlets on this Windows host and prove no partial security mutation before retrying a failed elevated bootstrap.

### ERR-49-117 - Explicit Batch media refresh caused storage suffix churn on identical re-import
**Date:** 2026-09-12
**Environment:** Local Django importer regression for Phase50.A.2G Windows-to-Site media publishing.

**Observed:** After making explicit current-Batch image mappings authoritative, a real changed SEO WebP correctly refreshed Host media and advanced the Hero/Slider visual revision. Re-importing the exact same refreshed Batch advanced the revision again (`2 -> 3`) even though the incoming media bytes had not changed. The same investigation also showed that a manifest-level `desktop_product_id` was not available to first canonical Profile sync when it was absent from `desktop_editorial.json`.

**Root cause:** Django storage `FileField.save()` was called unconditionally for every explicit mapping. When a same-name file already existed, storage generated a suffixed filename, so downstream visual identity appeared changed even with identical bytes. Separately, the importer resolved manifest Desktop identity for reconciliation but did not propagate it into the data passed to Profile sync.

**Correct fix:** propagate manifest `desktop_product_id` into the editorial data before canonical sync. For explicit media mappings compare incoming and currently stored SHA256 first: save only when bytes differ; identical bytes reuse the existing FileField. A real media change remains authoritative and advances the visual revision once; an identical third import is idempotent. No historical media file is destructively deleted.

**Verification:** focused import E2E PASS for initial import -> changed SEO WebP re-publish -> identical third re-import; combined Django import/Filament/Profile 16/16 PASS; Catalog publish-media 10/10 PASS; no migration drift.

**Prevention:** current Batch authority means reconcile content, not unconditional FileField save. Media import regressions must prove both changed-content refresh and same-content idempotence, and Desktop identity must reach canonical sync on the first import.

### ERR-49-116 ? cPanel interactive shell exited when bootstrap enabled errexit globally
**Date:** 2026-09-12
**Environment:** cPanel web Terminal interactive login shell.

**Observed:** When the guarded A2F runner returned Exit Code 1, the cPanel Terminal UI immediately showed Reconnect, making the safe deployment stop look like a network/session disconnect.

**Root cause:** the pasted bootstrap executed `set -Eeuo pipefail` directly in the interactive login shell. Therefore a deliberate fail-closed nonzero status triggered `errexit` in the parent interactive shell and terminated that shell session.

**Correct fix:** run strict-mode bootstrap logic inside a subshell `( set -Eeuo pipefail; ... )`, capture/report its return code outside the subshell, and keep the parent cPanel Terminal flags unchanged. Repository deploy runners may keep strict mode because they execute as child `bash` processes.

**Prevention:** never enable `set -e`/`set -Eeuo pipefail` globally in an operator's interactive Production shell. All pasted guarded blocks must isolate strict mode in a subshell or execute a repository-owned child script.

### ERR-49-115 ? Phase50.A.2F deploy delta allowlist omitted root PROJECT_CONTEXT.md
**Date:** 2026-09-12
**Environment:** Production cPanel guarded no-migration deploy from recovered baseline `e12fdaf...`.

**Observed:** The runner correctly verified the live target and printed the reviewed target delta, then stopped with `PHASE50_A2F_DEPLOY_FAIL=unexpected_target_delta:PROJECT_CONTEXT.md` and Exit Code 1.

**Root cause:** `PROJECT_CONTEXT.md` is a legitimate repository-root documentation file changed by the same reviewed A2F documentation checkpoint, but the runner allowlist accepted `docs/*` and forgot this root document.

**Safety result:** failure happened in the target-delta gate before the backup/ff-only merge stage. Production source remained on `e12fdaf...`; no migration or database write was run. The printed BACKUP_ROOT was only the precomputed path at the fail boundary.

**Correct fix:** explicitly allow only root `PROJECT_CONTEXT.md` in addition to the existing reviewed paths; keep the default `unexpected_target_delta` fail-closed rule for every other unreviewed path.

**Prevention:** deployment allowlist tests must cover every intentionally changed root-level documentation file in the exact baseline-to-target delta before a Host run.

### ERR-49-114 — Production documentation lagged behind completed 3I.53G recovery
**Date:** 2026-09-12
**Environment:** Production cPanel Host + authenticated live Bridge readiness.

**Observed:** Repository documentation still described Production as Host HEAD `5f6c13ab...` with Store 0039 failed/pending. Fresh read-only FTPS Git metadata instead showed Host branch HEAD `e12fdaf...`; a 53G current-partial backup dated 2026-09-10 existed, Passenger restart evidence followed it, and authenticated `/api/catalog-bridge/v1/publish-readiness/` returned HTTP 200, `ready=true`, `blockers=[]`, MySQL, Store 0036–0042 + Website 0024 applied, and complete receiver schema.

**Root cause:** recovery execution advanced Production after the last documentation checkpoint, but repository state docs were not updated with that later Host evidence. Relying on the stale checkpoint would have encouraged rerunning a recovery runner whose starting assumptions were no longer true.

**Failed/unsafe condition avoided:** the old 53G runner was not rerun against `e12fdaf...`; no fake migration, manual recorder write, duplicate-column change, or direct FTPS source deployment was performed.

**Correct fix:** treat live read-only Production evidence as reality, record 3I.53G as recovered, and use a new Phase50.A.2F no-migration deploy runner that requires exact recovered baseline `e12fdaf...`, empty migration plan and `publish_readiness.ready=true` before source promotion.

**Verification:** Host migration/recovery files are byte-identical to GitHub; Bridge health HTTP 200/status ok; publish-readiness HTTP 200/ready true/no blockers; required migrations and schema all present. Local/GitHub configurator SHA `38458ce...` passed the canonical Windows gate.

**Prevention:** every completed Production recovery/deploy must update CURRENT_STATE/HOST_CONSTRAINTS/PATHS/ROADMAP with the exact final Host SHA, migration recorder state, backup path and restart/readiness evidence before later deployment planning.
### ERR-49-113 — Desktop Commander PowerShell location did not change .NET relative-path resolution
**Date:** 2026-09-12
**Environment:** owner Windows Local documentation update through Remote Desktop Commander.

**Observed:** a documentation update command began with `Set-Location D:\projects\3DPrintHub` but direct `[IO.File]::ReadAllText('docs\\...')` calls still resolved below the Desktop Commander npm process directory. Missing-path exceptions occurred and a non-fail-fast script printed a misleading final success marker. No repository document changed in that failed command.

**Root cause:** PowerShell provider location and the host process current directory are not a safe shared contract for direct .NET relative-path APIs in this remote execution boundary.

**Failed condition:** the same relative-path command was not repeated.

**Correct fix:** direct .NET file APIs use absolute paths rooted at the already-verified `D:\projects\3DPrintHub` and update commands use `Stop='Stop'` before any success marker.

**Verification:** corrected absolute-path write is followed by Git diff/readback before commit.

**Prevention:** repository commands may use `Set-Location` for Git/PowerShell cmdlets, but direct .NET/Python helper paths must be explicitly repository-rooted and fail-fast.
### ERR-49-112 — MySQL recovery CI initially crossed unrelated historical migrations and had probe harness import errors
**Date:** 2026-09-02
**Environment:** GitHub Actions while adding real-MySQL coverage for ERR-49-111.

**Observed:**
- a full all-app MySQL-from-zero job stopped in third-party `sb_admin_audit.0001` because MySQL rejected an indexed TEXT/BLOB `object_id`;
- a Store-targeted from-zero job stopped at historical `store.0009` with MySQL key length > 3072 bytes;
- the first focused 0039 probe then failed compile because Python cannot use direct import syntax for module component `0039_...`;
- the next probe executed by pathname from `scripts/ci` and could not import project package `config`.

**Root cause:** the first CI strategy was too broad for a Production incident occurring on a mature database whose historical migrations are already applied. The focused test harness then repeated two Python execution-boundary mistakes already seen elsewhere: numeric migration modules require `importlib`, and an external script path must explicitly place Repository root on `sys.path`.

**Failed conditions:** none of these failed jobs were rerun unchanged.

**Correct fix:** scope real-MySQL evidence to the exact 0039 idempotent AddField operation. Import `store.migrations.0039_phase50_filament_offer_pricing` through `importlib.import_module`, and bind the Repository root before `django.setup()`.

**Verification:** exact tested checkpoint `66e940e6e659f86e3783d78d091b3ff00acbf5aa`; Product Admin workflow `33666085743` PASS; MySQL probe markers `MYSQL_ADDFIELD_EXISTING_COLUMN_SKIP=PASS`, `MYSQL_ADDFIELD_MISSING_COLUMN_ADD=PASS`, `MYSQL_ADDFIELD_PROBE=PASS`; Single Active AI `33666085841` PASS.

**Prevention:** incident CI must reproduce the failing boundary, not unnecessarily replay unrelated historical migrations. Numeric migration modules are imported with `importlib`; repository scripts executed by pathname must bind Repository root explicitly before Django setup.


### ERR-49-111 — MySQL 0039 duplicated ProductVariant.support_weight_grams and left a partial migration
**Date:** 2026-09-02
**Environment:** Production MySQL `sfkilvrs_EmiAdmin_3dprinthub`, Phase49.3I.53F resume.

**Observed:** exact migration plan was accepted. Website 0024, Store 0037 and Store 0038 applied successfully. Store 0039 then stopped with:
`django.db.utils.OperationalError: (1060, "Duplicate column name 'support_weight_grams'")`.

**Root cause:** `store.0033_phase49_3f_pricing_intelligence` already creates physical column `ProductVariant.support_weight_grams`. Store 0039 later declared another `AddField` for the same ProductVariant field. SQLite-focused migration gates did not expose the MySQL duplicate-column boundary.

**Historical correction:** ERR-50-016 correctly identified metadata drift around the same runtime field, but its wording treated 0039 as the migration authority without noting that 0033 had already created the physical column. The real schema history is: 0033 creates the ProductVariant column; 0039 must only align its migration state/metadata for that field while adding the new filament/order fields.

**Partial-state risk:** MySQL schema DDL is not a single safely rollbackable transaction across this migration. Operations executed before the duplicate-column statement may persist although Django does not record 0039 as applied. Never fake 0039 and never blindly rerun the old migration.

**Correct fix:**
- ProductVariant `support_weight_grams` in 0039 is now `AlterField`, not `AddField`;
- new 0039 columns use `AddFieldIfMissing`, which introspects the target table and skips only a column that already physically exists;
- dedicated recovery runner verifies the exact migration-recorder + physical-schema boundary before mutation;
- it re-verifies prior rollback dumps and creates a fresh CURRENT-PARTIAL MySQL dump before applying the corrected chain.

**Verification:** implementation `bec98fc5a5e40ed534364cc3eb1047759c2a3cdc`; Variant/Profile `33664796042` PASS; final Product Admin + focused real MySQL probe `33666085743` PASS; Single Active AI `33666085841` PASS; exact tested checkpoint `66e940e6e659f86e3783d78d091b3ff00acbf5aa`.

**Prevention:** before adding a field in a later migration, search all historical migrations for the same physical model/column. Production MySQL migration gates must include a real-MySQL operation probe for recovery-sensitive custom schema operations. A failed MySQL migration must be treated as possible partial DDL until recorder and table schema are both inspected.

### ERR-49-110 — lazy transport refactor temporarily removed mature AIProviderClient patch seam
**Date:** 2026-09-02
**Environment:** GitHub Product Admin CI `33663092964`.

**Observed:** after fixing Host startup import safety, mature test `test_auto_policy_prefers_exact_verified_free_persian_structured_model` failed because it patches `ai.model_policy.AIProviderClient`, but the first lazy-import implementation had removed that module attribute.

**Root cause:** import-safety refactor preserved runtime behavior but unintentionally broke a mature testing/extension seam.

**Failed condition:** the failed CI was not rerun unchanged.

**Correct fix:** restore `ai.model_policy.AIProviderClient` as a lazy compatibility constructor that imports the real transport class only when called. `_provider_client` delegates through that symbol, so existing patches keep working while Django startup remains independent of httpx.

**Verification:** `ccd1b98997a8dd0c8389ccbe2b6c78b83dd7f176`; Product Admin `33663316332` PASS; Single Active AI `33663316324` PASS.

**Prevention:** when converting eager imports to lazy factories, preserve mature public/patchable module seams unless there is an explicit deprecation contract.


### ERR-49-109 — target source promoted before required httpx dependency was installed
**Date:** 2026-09-02
**Environment:** Production Host third Phase49.3I.53 deploy attempt.

**Observed:** valid source/MySQL/.env/pending backups were fully verified and source fast-forwarded from `198fa8e...` to `b372586a...`. The first post-merge `manage.py check` then failed:
`ModuleNotFoundError: No module named 'httpx'`.

**Root cause:** target `requirements.txt` adds `httpx==0.28.1`, but the deploy runner did not reconcile target runtime dependencies before invoking target Django code. The failure was amplified by eager Site-AI imports: `store.apps.ready` imports Site authoring AI, which imported `ai.model_policy` and `ai.product_content`; those imported desktop provider modules requiring httpx even for ordinary Django startup.

**Production state:** source is already at `b372586a...`; DB migrations did not run; collectstatic and Passenger restart did not run. The verified 21:10 pre-migration backup is valid and preserved.

**Failed condition:** do not rerun the old deploy runner from baseline `198fa8e...` because Host source is no longer at that baseline. Do not run migrations manually before dependency/startup recovery.

**Correct fix:**
- make provider/client imports lazy at the Site AI boundary;
- preserve existing `AIProviderClient` patch seam through a lazy compatibility constructor;
- add regression proving Django setup does not import httpx;
- make normal deploy install/verify exact target httpx after rollback backup and before target source execution;
- add a dedicated post-merge resume runner for current `b372586a...` state that re-verifies rollback evidence, applies source boot-safety fix, installs exact dependency, creates a fresh DB backup, verifies migration state/plan and only then migrates/restarts.

**Verification:** recovery checkpoint `ccd1b98997a8dd0c8389ccbe2b6c78b83dd7f176`; Product Admin `33663316332` PASS; Single Active AI `33663316324` PASS.

**Prevention:** Production deploys must treat requirements/runtime dependency delta as a first-class gate between verified rollback backup and execution of target Django code. Optional operator AI transport must not be imported during normal Site bootstrap.

### ERR-49-108 — extracted MySQL backup helper could not import Production Django config
**Date:** 2026-09-02
**Environment:** Production Host second Phase49.3I.53 deploy attempt.

**Observed:** gzip helper execution stopped with `ModuleNotFoundError: No module named 'config'` while running from the timestamped backup directory.

**Root cause:** the helper is deliberately extracted outside the repository before source promotion. Executing a Python script by pathname makes the script directory the first import path entry; the Production repository root was not explicitly on `sys.path`. Shell `cd` alone was not a reliable import contract.

**Safety result:** failure occurred before `PREDEPLOY_BACKUP_VERIFIED=YES`; no source merge, migration, collectstatic, or Passenger restart occurred.

**Failed condition:** do not rerun the previous helper/target unchanged.

**Correct fix:** require explicit `PHASE49_PROJECT_ROOT`, validate `manage.py` + `config/__init__.py`, insert that verified root at the front of `sys.path`, and have the deploy runner pass the known Production root. Keep the helper outside the repository so backup still precedes source promotion.

**Verification:** code `2016b84ee1b053e792ceb44ede516b3d7a2dea7e`; Product Admin CI `33661199115` PASS; Single Active AI `33661199159` PASS.

**Prevention:** any repository helper copied/executed outside the repository must receive its project root explicitly; never rely on current working directory to define Python import semantics.

### ERR-49-107 — MySQL gzip helper self-test exceeded Linux argv limit
**Date:** 2026-09-02
**Environment:** GitHub Product Admin CI `33659570675`.

**Symptom:** the newly added backup helper self-test failed with `OSError: [Errno 7] Argument list too long`.

**Root cause:** the test embedded a multi-megabyte synthetic mysqldump payload directly inside one `python -c` argv element. The Production helper itself does not do this.

**Failed condition:** the same oversized-argv test was not rerun unchanged.

**Correct fix:** keep the child command bounded and generate the large synthetic payload inside the child process; continue exercising the same stdout-pipe → gzip encoder → round-trip verification boundary.

**Verification:** `3b6254bf7700bb26b4af63d21e31e56e7700877c`; Product Admin CI `33659707983` PASS; Single Active AI `33659707957` PASS.

**Prevention:** subprocess compression tests must stream large payloads through stdin/stdout/files, not encode them into argv or environment variables.


### ERR-49-106 — mysqldump was written raw through a GzipFile descriptor
**Date:** 2026-09-02
**Environment:** Production Host first Phase49.3I.53C deploy attempt.

**Observed:** all predeploy gates passed and mysqldump reported a 17,469,650-byte file at `.../20260902-203857-phase49-3i53/database-before-3i53.sql.gz`, then `gzip -t` failed with `not in gzip format`.

**Root cause:** the runner opened a Python `gzip.GzipFile` and passed that object directly as `subprocess.run(stdout=target)`. Subprocess consumes its OS file descriptor, so mysqldump wrote raw SQL bytes directly to the underlying file and bypassed the gzip encoder.

**Safety result:** the runner stopped before `PREDEPLOY_BACKUP_VERIFIED=YES`; no ff-merge, migration, collectstatic or restart occurred. The failed artifact is evidence only and is not a valid compressed restore backup.

**Failed condition:** do not repeat the old runner unchanged and do not trust a `.gz` suffix without gzip verification.

**Correct fix:** repository helper `scripts/host/phase49_3i53_mysql_backup.py` launches mysqldump with `stdout=PIPE`, streams bytes through `gzip.open(...)` in the parent process, keeps stderr out of a pipe, validates gzip magic + mysqldump payload signature, and then the runner performs `gzip -t` + SHA256 manifest verification.

**Verification:** final code `3b6254bf7700bb26b4af63d21e31e56e7700877c`; Product Admin/backup CI `33659707983` PASS; Single Active AI `33659707957` PASS.

**Prevention:** never pass compression wrapper objects directly to subprocess stdout/stderr expecting the child process to execute the wrapper's codec. Child-process output must be piped through the parent codec or written plain then compressed in a separate verified step.

### ERR-49-105 — Host forensic helper used unavailable system python3 and stale audit baseline
**Date:** 2026-09-02
**Environment:** cPanel Host `/home/sfkilvrs/3dprinthub`.

**Observed:** the first read-only deploy audit stopped on a dirty worktree because of untracked `ls-output.txt`. Follow-up forensics proved tracked files/index were clean and actual Host HEAD was `198fa8e41ea4f4d87eb287ba69c91076acc78d62`, but the helper then stopped at `bash: python3: command not found` before secret-marker scanning, ancestry and live-target checks completed.

**Root cause:** two assumptions were stale/wrong:
1. the ad-hoc forensic helper used generic `python3` instead of the documented Production venv Python;
2. the repository audit runner still hardcoded historical Production HEAD `c283864...`, while GitHub comparison proves the actual Host HEAD `198fa8e...` is 23 commits ahead of it and on the same ancestry chain.

**Failed condition:** do not rerun the same helper with `python3`; do not reset Host to `c283864...`; do not rerun the old hardcoded audit script unchanged.

**Correct fix:** use `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python` for Host Python probes; parameterize the audit runner so the operator-verified current Host HEAD is passed explicitly as argument 2; keep live GitHub target as argument 1; preserve strict clean-worktree and no-deploy semantics.

**Verification:** commit `d0984e1f9e01d959c028d2714c4814b6556acd84`; Product Admin/audit CI `33656829478` PASS; Single Active AI `33656829551` PASS.

**Prevention:** Host operational scripts must use the verified project venv interpreter and must accept a read-only verified baseline rather than freezing an old Production SHA in source.

### ERR-49-104 — Bridge-only Windows fixture crossed the new Site readiness boundary
**Date:** 2026-09-02
**Environment:** first Phase49.3I.53 Windows Qt run `33652583946` on code `bca8aceee9b08935e82aea36f82d3f331e079d83`.

**Symptom:** 3I.51 finalization parity failed in `test_bridge_only_settings_and_test_do_not_require_ftp_credentials`. The fixture mocked mature Bridge health only; `ConnectionCore.test_bridge()` now also queried the new publish-readiness endpoint, so the test unintentionally made a live request to the currently older Production Site and received HTTP 404.

**Root cause:** the new readiness check was intentionally added to the Bridge operator test, but the historical fixture did not isolate that second network boundary. Runtime also needed a clean compatibility state for the valid transition period where Bridge health exists but the new readiness endpoint has not yet been deployed.

**Failed condition:** the same failed workflow was not blindly rerun.

**Correct fix:**
- keep `publish_many()` fail-closed: a missing/failed readiness endpoint still blocks Product upload before FTP;
- make the Settings Bridge-health test catch readiness-request failure and report `ready=false` / endpoint unavailable while preserving the successful Bridge-health result;
- update the isolated Windows test to mock both Bridge health and readiness;
- add a regression proving Bridge health survives an old Site 404 while publishing remains blocked.

**Verification:** final code `62ce5c3393a888cc1a027e4ca6bbb88f189bc845`; Qt `33653229142` PASS; Portable `33653229400` PASS; Single Active AI `33653229219` PASS.

**Prevention:** connection health and business-operation readiness are separate contracts. Transitional compatibility may report a missing capability, but a mutating operation must continue to fail closed until that capability is proven.

### ERR-49-103 — 52G drifted mature legacy acquisition identity and Source Refresh history
**Date:** 2026-09-02

Intermediate Windows acquisition regression on `0dcc2053d75a3e50fa341ed61d8a2d075b3dc52a` showed Saved HTML persisted `qt52g-saved_html` instead of accepted `qt46-legacy-saved_html`, and Source Refresh no longer emitted the mature `source_refresh` history event.

Root cause: adaptive recovery widened persisted method naming and replaced an unrelated mature Source Refresh implementation. The failed condition was not rerun unchanged.

Fix: restore historical `qt46-legacy-<method>` provenance and the mature Source Refresh implementation; keep adaptive failover scoped to Product receive/recovery. Final runtime `bf1fafdb38233a23e13a5715ffac72f772412005` passed Qt `33644903042`, Single Active AI `33644902970`, Portable `33644902962`.

Prevention: resilience work wraps mature operators; it must not silently rename persisted provenance or replace unrelated refresh semantics.


### ERR-49-102 — first 52G block edit removed existing Preview/refetch helpers
**Date:** 2026-09-02

First 52G portable regression on `d4763fa3716917d15c5bcaad20136a4d187cf8c4` stopped because `_cache_candidate_thumbnail` was missing; source comparison also found `_preview_listing_candidates`, `_mark_candidate_result` and synchronous `refetch_product_from_source` removed.

Root cause: a broad Python block replacement crossed mature helper definitions. The same failed command was not repeated unchanged.

Fix: compare the exact pre-change runtime and restore all four helpers unchanged, then continue regression testing. Final runtime `bf1fafdb38233a23e13a5715ffac72f772412005` passed all three Windows workflows.

Prevention: before/after top-level function inventories are required for broad region edits; prefer smaller Extend/Patch/Wrap boundaries.

## ERR-49-101 — bulk recovery test mock expired before captured Worker execution
**Date:** 2026-09-02
**Environment:** Windows Portable regression for Phase49.3I.52F.

**Observed:**
After fixing the missing QMessageBox import, the incomplete-existing-Product recovery test still reported `recovered=0`.

**Root cause:**
The test patched `AcquisitionCore.run_single`, queued the Worker, exited the patch context, and only then executed the captured Worker function. The real recovery path therefore ran outside the mock boundary.

**Correct fix:**
Execute the captured Worker while the `run_single` patch is still active.

**Verification:**
Final runtime `cf73f841418aac2eec1b78e0dbd682ceb2d3fef5`: dedicated visual/recovery suite 19 tests PASS; Qt `33637452385` PASS; Portable `33637452243` PASS with 227 release regressions.

**Prevention:**
For deferred Worker tests, mock lifetime must cover Worker execution, not merely Worker construction.

---

## ERR-49-100 — new bulk recovery tests omitted QMessageBox import
**Date:** 2026-09-02
**Environment:** Windows Portable regression for Phase49.3I.52F.

**Observed:**
The first 3I.52F portable regression stopped with `NameError: QMessageBox is not defined` in the two new recovery-confirmation tests.

**Root cause:**
The test module used `QMessageBox.question` but its QtWidgets import list had not been extended.

**Correct fix:**
Add `QMessageBox` to the explicit PySide6.QtWidgets test import.

**Verification:**
The next run crossed that boundary and exposed ERR-49-101; after both conditions were corrected, final Qt/Portable gates passed.

**Prevention:**
New concrete Qt widgets referenced by tests must be imported explicitly and exercised in the same Windows suite.

---

## ERR-49-099 — Preview recovery raw JavaScript string temporarily lost its closing triple quote
**Date:** 2026-09-02
**Environment:** GitHub source edit during Phase49.3I.52E.

**Observed:**
While extending the listing Preview DOM payload, an intermediate edit to `phase49_3i_preview_recovery.py` omitted the closing Python raw-string delimiter around `PREVIEW_CARD_EVAL_JS`.

**Root cause:**
The file update replaced the JavaScript block by text slicing and consumed the original closing triple quote.

**Response:**
The malformed condition was inspected immediately and corrected before the final CI run. The broken condition was not used for owner Local QA and was not deployed.

**Correct fix:**
Restore the explicit closing `"""` and keep the JavaScript newline represented as escaped `\n` inside the raw Python string.

**Verification:**
Final runtime `016e84ab98d2e5577633833cbc87cb96824dbbf0`: compile/full Qt parity `33632062812` PASS; Portable `33632062880` PASS; 223 release regressions PASS.

**Prevention:**
Any future edit of embedded JavaScript in Python must be covered by compileall plus the existing Windows Preview regression before acceptance.

---

## ERR-49-098 — Qt Crawl inventory ignored mature downloaded images when Product linkage was missing
**Date:** 2026-09-02
**Environment:** owner foreground Windows QA, Catalog Center 8.9.10 / Qt6.

**Observed evidence:**
The Crawl inventory showed rows such as MakerWorld external ids with `Preview تصویر ندارد` even though the mature Catalog Center had already downloaded image files. The same owner screenshot also showed the requested-count and image-limit QSpinBox digits colliding with RTL arrow controls.

**Verified mature storage contract:**
The retained Tk runtime stores persistent data in `D:\projects\3dprinthub-catalog-manager`, and Product downloads in `collected\<source_code>\<external_id>\images` with optional finalized `seo_images`. The old installed application target `D:\projects\3dprinthub_catalog_center` is not the canonical active SQLite data root.

**Root cause:**
The Qt queue image path was gated by `product_id`. If a `discovered_urls` row was old/unlinked, Qt skipped the mature Product image resolver and only checked the newer `discovery_previews` cache. Therefore real files could exist under the mature collected tree while the UI still claimed no Preview. Product resolution also compared `source_code` case-sensitively, so legacy `MakerWorld` vs current `makerworld` could keep a valid Product row unlinked. Separately, global RTL layout + generic QSpinBox padding caused Windows arrow/text overlap.

**Correct fix:**
- add read-only ImageCore identity resolution rooted at the actual Catalog SQLite parent;
- scan mature `seo_images` then `images` for `<source>/<external_id>` even before Product linkage;
- preserve DB `local_dir` as first authority;
- accept the old retained install tree only as a secondary read-only fallback if physically present;
- make bounded Crawl Product matching source-code case-insensitive;
- use actual local-file count/icon in queue/current-search cards regardless of Product linkage;
- make the two receive spinboxes explicitly LTR, centered, width-bounded and padded away from the arrow subcontrol.

**Failed attempts / prevention:**
Do not solve this by downloading the same images again or moving/deleting old folders. The existing mature files are authoritative evidence. UI image lookup must resolve the existing storage contract before triggering acquisition.

**Implementation:** `a18b6f3036d41271cf3e8c1d9a0dfd8c271a53ce`.

**Verification:**
- `33628825851` Qt full parity PASS;
- dedicated 3I.52C/52D suite: 13 tests PASS, including mature-folder-without-Product-link, source-code case mismatch and non-cramped numeric controls;
- `33628825772` Single Active AI PASS;
- `33628825715` Portable PASS, 221 release regressions;
- artifact `9846044486`;
- EXE SHA256 `c08aa1e9d12926203cb59c580aab6c606c2b0e259ad83df37aa3b3abec86c22a`.

**Safety:** no migration, no Product data rewrite, no image move/delete, no Host/Production change.

---

## ERR-49-097 — 3I.52C Qt regression was added to Portable release gate without the Qt runtime dependency
**Date:** 2026-09-02
**Environment:** GitHub Actions `Catalog Center Windows Portable Release`, run `33624135587`.

**Observed evidence:**
The new 3I.52C regression was intentionally added to the portable release regression gate. The job installed only `catalog_center/requirements.txt`, then failed while importing `test_phase49_3i52c_crawl_review_recovery` with `ModuleNotFoundError: No module named 'PySide6'`. Compile had already passed; packaging did not start.

**Root cause:**
The release regression set crossed the Qt test boundary but its dependency install step still described the older non-Qt portable environment. The dedicated Qt workflow already installed `requirements-qt6.txt`; the portable regression workflow did not.

**Failed condition was not repeated unchanged.**
The workflow dependency boundary was changed before rerun.

**Correct fix:**
- cache both `catalog_center/requirements.txt` and `catalog_center/requirements-qt6.txt`;
- install `catalog_center/requirements-qt6.txt` in the portable regression environment so the explicit Qt regression can import the same PySide6 runtime used by the dedicated Qt gate;
- do not weaken or remove the new 3I.52C regression.

**Implementation:** `b43880a763d00bfda52dc29c4bf080cb428b1230`.

**Verification:**
- `33625043651` — Windows Portable — PASS;
- release regression gate: 215 tests PASS;
- EXE self-verify PASS;
- browser smoke PASS;
- artifact id `9844568575`;
- EXE SHA256 `97bbb9bd485b2b82da2d83fe9e8c193d62dd47210233626772afee5f36e58a8f`.

**Prevention:**
Whenever a shared release regression gate imports a framework-specific test suite, that job must install the dependency contract required by that suite. Do not solve dependency drift by deleting the regression that exposed it.

---

## ERR-49-096 — New 3I.52B Site-pull regression missed one import and the isolated test crossed the real Bridge settings boundary
**Date:** 2026-09-02
**Environment:** GitHub Windows Qt CI during Phase49.3I.52B.

**Observed evidence:**
- run `33619483446` reached the new 3I.52B test only after all mature Qt regressions through 3I.51 passed;
- `apply_server_product_to_local()` raised `NameError: utc_now is not defined`;
- Site-pull orchestration tests then raised the existing ConnectionCore validation that Site URL + Bridge token must be configured;
- after importing `utc_now`, run `33619558541` proved the runtime mapping test passed and only the three Site-pull fixture cases still crossed the real Bridge settings boundary.

**Root cause:**
1. the newly expanded Site→Local helper called the mature Catalog timestamp helper without importing it;
2. the new orchestration tests mocked the remote Product list but still called the real `ConnectionCore.bridge_settings()`, which correctly refuses an unconfigured Bridge token.

**Failed attempts / rule:**
- the first failed test was not rerun unchanged;
- after the import fix, the remaining failure was reclassified as a test-isolation/configuration-boundary issue rather than weakening the production Bridge credential guard.

**Correct fix:**
- commit `d6450ca2d9016bbdb75b37b7a31d20d8c2b6d111` imports `utc_now`;
- commit `6d19bed7659b9ca4cd54ff1ffd1323ec423bea6a` provides an isolated `bridge_settings` fixture while keeping the remote Product list mocked;
- no fake secret is persisted and the real Bridge settings validation remains unchanged.

**Verification:**
- `33619876564` final Qt full parity PASS, including 3I.52B plus all mature acquisition/Filament/Profile/Stage/launcher regressions;
- `33619876317` Single Active AI PASS;
- `33619876411` Windows Portable PASS;
- `33619558467` Product Admin/Bridge/migration CI PASS on runtime-equivalent source.

**Prevention:**
Cross-boundary Qt orchestration tests must provide the complete local configuration boundary they intentionally traverse, even when the remote transport function itself is mocked. Production credential validation must never be weakened merely to make an isolated test pass.

# PROJECT ERROR KNOWLEDGE BASE

## ERR-49-095 — Filament Bridge v3 palette normalization overwrote explicit legacy HEX slots
**Date:** 2026-09-02
**Environment:** GitHub Product Admin/Bridge CI during Phase49.3I.51.

**Observed CI evidence:**
Run `33610330120` failed only in `test_invalid_color_type_is_normalized_and_inactive_sync_updates_same_row`: expected legacy `secondary_hex=#112233` but the Bridge persisted `#445566`.

**Root cause:**
The v3 Bridge normalized `palette_hexes` correctly for the modern palette contract, but then reused palette positions to overwrite explicit compatibility fields `secondary_hex`/`tertiary_hex`. Those compatibility slots are independently supplied by mature callers and must not be silently remapped.

**Failed condition was not repeated unchanged.**
The Bridge parsing/persistence boundary was changed before rerun.

**Correct fix:**
Normalize explicit single HEX fields separately; keep `palette_hexes` authoritative for the modern palette while preserving valid explicit compatibility slots when supplied.

**Implementation:** `ca89533d6d4546a008c04b31efa56c8cf6efe3a1`.

**Verification:**
Final Site/Admin/Bridge run `33611936196` PASS, including Bridge v3 regressions.

**Prevention rule:**
When modernizing a payload, do not infer that a compatibility field is merely an alias of a new aggregate field unless the mature contract explicitly says so.

---

## ERR-49-094 — Phase49.3I.51 Filament editor description field crashed because QPlainTextEdit was not imported
**Date:** 2026-09-02
**Environment:** GitHub Windows Qt CI.

**Observed CI evidence:**
Run `33610057719` reached the real offscreen Filament editor construction and failed with:
`NameError: name 'QPlainTextEdit' is not defined` in `catalog_center/qt6/parity_dialogs.py`.

**Root cause:**
Phase49.3I.51 added the optional Filament description editor but omitted `QPlainTextEdit` from the PySide6 QtWidgets import list. Compile-only validation could not detect the runtime symbol lookup.

**Failed condition was not repeated unchanged.**
The import was added before the next full Qt run.

**Correct fix:**
Import the concrete Qt widget and keep offscreen dialog construction in the regression suite.

**Implementation:** `ca89533d6d4546a008c04b31efa56c8cf6efe3a1`.

**Verification:**
Final Windows Qt run `33611776817` PASS, including 3I.48 and 3I.51 Filament editor construction/behavior.

**Prevention rule:**
Every newly introduced concrete Qt widget must be exercised by offscreen construction; compileall alone is not a sufficient GUI dependency test.

---

## ERR-49-093 — Phase49.3I.51 fallback regression referenced a helper that does not exist in that test class
**Date:** 2026-09-02
**Environment:** GitHub Windows Qt CI / Phase49.3I.51 regression alignment.

**Observed CI evidence:**
The first updated source-profile fallback regression attempted to call a Product helper that belongs to a different test class and stopped before testing the actual owner fallback contract.

**Root cause:**
The test contract changed from “do not create a fallback Profile” to the owner-requested explicit default Profile, but the rewritten fixture accidentally reused a helper unavailable in that class.

**Failed condition was not repeated unchanged.**
The fixture was corrected before rerun.

**Correct fix:**
Create the Product through the same `Database.upsert_product` path already used by the suite, then resolve its id from the kernel Product list.

**Implementation:** `f3dd80bd7fc6293c73aa4f9353aad6e40eb9dc9d`.

**Verification:**
Dedicated 3I.51 regression and final Qt run `33611776817` PASS.

**Prevention rule:**
When an acceptance contract changes, keep fixture construction local to the test class or use a shared verified fixture helper; do not copy helper calls across suites without resolving ownership.

---

## ERR-49-092 — Phase49.3I.50 Crawl technical-fact regression used a bare test schema and failed on a pre-existing image metadata column
**Date:** 2026-09-02
**Environment:** GitHub Windows Qt CI / exact code checkpoint `7aadf4830061c2104cda6b4164e0f9b1351f8893`.

**Observed CI evidence:**
- Qt foundation/full parity passed;
- the acquisition strategy step failed only in the newly-added Crawl technical-fact test;
- traceback: `sqlite3.OperationalError: no such column: image_metadata_json` from `Database.discovered_items_page()`;
- `image_metadata_json` was already a mature Qt image-pipeline column before 3I.50.

**Root cause:**
The new test created a bare `Database()` and installed only the Epic49 desktop schema. Real Qt startup composes `ensure_qt_parity_schema()`, which also installs the mature image/profile/slider/stage schemas. The regression therefore exercised an impossible partial runtime schema rather than the application contract.

**Failed condition was not repeated unchanged.**
The fixture was changed before the next CI run.

**Correct fix:**
Initialize the regression through the same `ensure_qt_parity_schema()` composition used by `build_kernel()`.

**Implementation:** `b6bc5b08903e6880d01dc0fd27d7f8c2b17fab47`.

**Verification:**
- `33601229888` — Qt full parity — PASS;
- `33601229884` — Windows Portable — PASS;
- later runner-only checkpoint `d45730990cc90002fb1da1236380e033a379db7a`: `33601382428` Qt full parity PASS.

**Prevention rule:** clean-schema tests for Qt surfaces must initialize the real composed Qt schema, not an arbitrary subset, unless the test explicitly targets that lower-level subset.

---

## ERR-49-091 — Phase49.3I.50 Color registry crashed in CI because the canonical palette normalizer was not imported
**Date:** 2026-09-02
**Environment:** GitHub Windows Qt CI / early 3I.50 Brand/Color registry implementation.

**Observed CI evidence:**
- compile succeeded;
- constructing the real MainWindow/FilamentsPage failed at runtime;
- `NameError: normalize_palette_hexes is not defined` in `FilamentParityCore.color_presets()`;
- failing Qt run: `33600561989`.

**Root cause:**
The new registry reused the mature palette-normalization function but the symbol was omitted from `qt6/parity_core.py` imports. Static compile could not detect this runtime name lookup.

**Failed condition was not repeated unchanged.**
The canonical import was added before rerun.

**Correct fix:** import `normalize_palette_hexes` from `app.epic49_desktop_schema` rather than duplicating palette logic.

**Implementation:** `65cded6d1f22c653ff63e0c6c62f89743a805871`.

**Verification:**
- `33600690429` — Qt full parity — PASS;
- `33600690527` — Single Active AI — PASS;
- final 3I.50 Qt run `33601382428` — PASS.

**Prevention rule:** reusable UI registries must import and test the same canonical normalizers used by persisted Filament data; full MainWindow construction remains a mandatory runtime regression.

---

## ERR-49-090 — Hybrid Listing HTTP 403 stopped before the existing robots-gated Browser fallback
**Date:** 2026-09-02
**Environment:** owner Local Windows Qt6 / GrabCAD public library URL.

**Observed owner evidence:**
`AccessDeniedError: HTTP 403 for https://grabcad.com/library` was raised by `discover_conditional_http` and propagated from `_discover_listing`, so the already-existing browser acquisition path was never reached.

**Root cause:**
Hybrid discovery re-raised `AccessDeniedError` together with fail-closed robots/rate-limit errors even though the browser branch already had its own `_browser_robots_gate`.

**Correct fix:**
- continue only once from static HTTP AccessDenied into the mature browser collector;
- do not retry the same blocked static request;
- keep `RobotsDeniedError` and `RateLimitedError` fail-closed;
- run the existing browser robots gate before navigation.

**Implementation:** `98badc4d43f34dd991fe5c5ebcee1946342c88e0`.

**Verification:**
- regression proves one blocked HTTP attempt → one robots gate → one browser discovery;
- final Qt full run `33601382428` PASS;
- Modern Acquisition run `33600888264` PASS on the implemented acquisition subset.

**Safety:** this is a fallback, not an access-control bypass. Login/CAPTCHA/robots restrictions remain enforced.

**Prevention rule:** an HTTP access-denied response from a public Listing is not equivalent to a robots denial. Fallback may occur only through an independently robots-gated browser path and must never repeat the unchanged blocked request.

---

## ERR-49-089 — Filament editor crashed because QWidget was used but not imported
**Date:** 2026-09-02
**Environment:** owner Local Windows Qt6 / Filament Library.

**Observed owner evidence:**
Repeated traceback from `FilamentEditorDialog`:
`NameError: name 'QWidget' is not defined` at `palette_host = QWidget()`.

**Root cause:**
`catalog_center/qt6/parity_dialogs.py` used `QWidget` for palette/image/Profile containers but its QtWidgets import list omitted `QWidget`.

**Correct fix:** restore the PySide6 `QWidget` import and add a regression that constructs the Filament editor offscreen.

**Implementation:** `789d07b75b70ab34042e35a5b1ca57848774ac03`.

**Verification:**
- dedicated Filament editor construction regression PASS;
- 3I.48 Filament/registry stage in final run `33601382428` PASS.

**Prevention rule:** every Qt dialog introduced or expanded with concrete widgets must be instantiated in offscreen CI; compile-only validation is insufficient for missing runtime symbols.

---


## ERR-49-088 — Phase49.3I.47 owner Local gate broke on Windows PowerShell 5.1 because a non-ASCII QA label violated the established ASCII-only runner contract
**Date:** 2026-09-01
**Environment:** owner Local Windows PowerShell 5.1 / canonical branch / exact head `946b8594f0ee001bd9833973e23eb47803c98bac`.

**Observed owner evidence:**
- the owner cleanly fast-forwarded from `ecfd9260...` to `946b8594...`;
- repository, branch and remote-head guards all passed;
- execution stopped before the 3I.47 tests with `ParserError` / `TerminatorExpectedAtEndOfString` at `RUN_PHASE49_3I42C_LOCAL_GATE.ps1:376`;
- the affected line was a manual-QA `Write-Host` string containing Persian text;
- the prior 3I.46 Local gate had already passed on the same machine and had created a checksum-matching Catalog SQLite backup.

**Root cause:**
- `ERR-49-016` already established that Windows runner scripts must remain ASCII-only because Windows PowerShell 5.1 does not use UTF-8 as its default script/text boundary;
- Phase49.3I.47 introduced exactly one non-ASCII Persian line into an otherwise ASCII runner;
- the Qt workflow parsed the runner under `pwsh` (PowerShell Core), whose UTF-8 behavior did not reproduce the owner's Windows PowerShell 5.1 parser path;
- therefore CI had a coverage gap even though the project already had the correct prevention rule.

**Failed condition was not repeated unchanged.**
The stale command against `946b8594...` was not rerun. The runner and CI boundary were changed first.

**Correct fix:**
- replace the Persian QA label with an ASCII-only equivalent without changing the QA meaning;
- enforce an exact raw-byte ASCII check for the owner Local runner;
- parse the runner under real `shell: powershell` / Windows PowerShell 5.1 before the existing `pwsh` parser/stdin regression;
- retain the existing PowerShell→Python stdin boundary from ERR-49-081;
- bump the runner identity to `49.3I.47.2` so owner evidence can distinguish the repaired gate from the broken `49.3I.47.1`.

**Implementation:**
- `1a4a8add5fa8afbdf87ce9bada389be3d0199e11` — runner restored to ASCII-only;
- `d71e3a8be012ed0e2759c99d0c37a0a01c7428d8` — Windows PowerShell 5.1 ASCII/parser CI guard;
- `36a710953276aae99fa668f477ad5569f8dc23ba` — repaired runner versioned as `49.3I.47.2`.

**Verification:**
- exact source checkpoint `36a710953276aae99fa668f477ad5569f8dc23ba`;
- `33511403943` — `qt6-full-parity-windows` — PASS;
- the explicit `Validate owner Local gate on Windows PowerShell 5.1` step PASS;
- existing `pwsh` parser/stdin step PASS;
- Qt foundation, acquisition, AI/Crawl, bounded paging, 3I.47 workspace/image/bulk-AI, mature acquisition, Filament, Profile/Commerce/Stages, Single Active AI, offscreen launch, legacy launcher and final source guards all PASS;
- `33511403901` — Phase49.3I.17 Single Active AI — PASS.

**Rollback:** `backup/pre-err49-088-ps51-runner-ascii-20260901` → pre-hotfix 3I.47 branch state.

**Safety:** no Django migration, no Catalog data rewrite, no Host/Production source change, no Production DB write, no secret change.

**Prevention rule:** every owner-facing `.ps1` that must run on Windows PowerShell 5.1 remains ASCII-only unless the project explicitly changes the runtime contract. CI must validate the actual owner shell, not only `pwsh`.

---

## ERR-49-087 — Phase49.3I.46 stabilized Catalog paging/acquisition but owner workflow presentation parity was still incomplete
**Date:** 2026-09-01
**Environment:** owner Local/visual QA request after Phase49.3I.46.

**Observed owner requirements/regressions:**
- Add Product / Crawl controls consumed too much vertical space and hid the inventory;
- the inventory lacked a usable Windows-like image/details presentation with Product thumbnail, title, description and image count;
- Product management needed explicit Active / Sent-Published / Archived / Rejected-Deleted workspaces;
- old Products with usable local media could still appear without thumbnails;
- multi-select Products needed the same full-content AI completion used by a single Product;
- image finalization had to apply the same semantic SEO identity to every selected Product image while producing distinct ordered filenames;
- Profile/Pricing nested-scroll layout clipped production rows;
- Admin/Storefront information architecture needed the same task-oriented hierarchy without changing business authority.

**Root cause:**
Phase49.3I.46 correctly fixed bounded data loading and restored acquisition Core parity, but presentation/workflow parity was intentionally not the same task. The healthy data/acquisition Core therefore existed underneath a still-dense operator layout.

**Correct fix — Phase49.3I.47:**
- task-oriented tabs/workspaces instead of one tall acquisition control wall;
- gallery/details inventory views with Product facts and local-thumbnail fallback;
- lifecycle Product workspaces;
- sequential multi-select full-content AI through the existing shared `AICore`;
- all selected Product images receive consistent semantic SEO metadata and unique numbered final WebP names (`-01`, `-02`, `-03`, ...);
- Profile/Pricing split into full-height task tabs;
- Admin/Storefront task-oriented tabs added as presentation architecture only; pricing/business authority remains unchanged.

**Verification:** dedicated `test_phase49_3i47_qt_workspace_image_bulk_ai.py`, Phase50 Product Admin workspace regression and Storefront Product tabs regression passed in GitHub CI. The same 3I.47 Qt regression is also included in the full Windows parity run `33511403943`.

**Safety:** no Production deploy, no Host write, no Django migration introduced by this presentation slice.

**Prevention rule:** performance/core stabilization and operator information architecture are separate acceptance contracts. Do not declare presentation parity from backend/Core availability alone.

---


## ERR-49-085 — Qt Product AI JSON-mode/TLS, semantic translation, final SEO WebP and hidden Crawl/Product lifecycle parity
**Date:** 2026-09-01
**Environment:** owner Local Windows Qt6 screenshots/traces + GitHub Windows CI.

**Observed owner evidence:**
1. `openai/gpt-oss-20b` could terminate at `httpx.ConnectTimeout / _ssl.c:993 handshake operation timed out` before an HTTP response.
2. `google/gemma-4-31b-it:free` returned OpenRouter 404 `No endpoints found that can handle the requested parameters` because the Product path forced strict JSON Schema routing.
3. `Driftbloom Table Lamp Organic Ambient Desk Lamp` was rendered as a nonsensical Persian title.
4. `AI همه مراحل محتوایی` could leave finalized bad translation/SEO untouched.
5. Image SEO fields could look correct in the dialog while the visible/physical file still used an old downloaded JPG/PNG name.
6. Stage 6 numeric controls exposed awkward spinner buttons.
7. Product cards did not make lifecycle/SEO state obvious and lacked requested bulk lifecycle actions.
8. Existing persistent Crawl records were present in SQLite but not exposed as a manageable inventory.

**Root cause:**
- OpenRouter model capability classification treated generic `response_format` as if it guaranteed strict JSON Schema;
- transient connect/TLS failure had no bounded stale-pool reset/retry boundary;
- semantic title guard was too shallow for compound Product identity/meaning;
- full-content AI respected finalization locks even when the operator explicitly requested repair;
- Qt image presentation preferred source/cache media before mature finalized SEO media and metadata save did not re-run the binary finalizer;
- Qt Product/Crawl pages did not expose mature persistent ledger/lifecycle state;
- release bump initially changed `app/version.py` without all independent manifest/config/launcher/workflow version contracts;
- Qt CI path filters did not guarantee a full-parity rerun when those release-contract files changed.

**Correct fix:**
- distinguish strict Schema vs JSON mode; use provider JSON-object mode where supported, then enforce the exact schema locally;
- keep `provider.require_parameters=true`, exact model identity and Product safety gate;
- bounded two-attempt connect/TLS retry with pooled-client reset only after connect-class failure;
- semantic guard for Table/Desk Lamp, Organic and Ambient while preserving proper-name identity;
- explicit full-content repair reopens only `quick/content/slider`;
- prefer/rebuild final SEO WebP and preserve operator image metadata overrides;
- add persistent Crawl inventory + Product lifecycle/SEO surfaces with reversible bulk actions;
- hide Slider spin buttons and keep direct typed values/units;
- align all 8.9.10 version contracts;
- include release/version contract files in the Qt full-parity workflow trigger.

**Intermediate failed condition — not repeated unchanged:**
Runs `33488612681`, `33488612733`, `33488612771` and Qt run `33488612672` failed on stale 8.9.9 release contracts. Functional ERR-49-085 Qt tests themselves were already passing. The stale manifest/config/launcher/workflow contracts were corrected before new CI was accepted.

**Implementation checkpoints:**
- `2bfefffa96adf1451e754a8f6ab35cd9ef9e0b7c` — OpenRouter JSON mode/TLS + semantic translation;
- `202e018c26e49d90734b87709ff2e7104473b3d3` — visible Qt content repair/final SEO WebP/Slider UX;
- `1aefbcfd43e2f88fcef46f1925f27c0bf7075f52` — lifecycle + persistent Crawl cores;
- `235712d7530ae26ae9e3af74a7bd0a8dedd06ff9` — visible Crawl inventory + bulk Product lifecycle UI;
- `0a3660c00d2483fa219e5e7121c7f0e06fa8fab0` — 8.9.10 release bump;
- `205ceff6b7033e2fcd6f03c25dc8a81720ae067d` — complete 8.9.10 version-contract alignment;
- `12284a255d27451b9160eeb48bc289f4f34fdc16` — Qt full-parity trigger prevention for release-contract changes.

**Final verification:**
- `33488996741` Single Active AI — PASS;
- `33488996767` Modern Acquisition — PASS;
- `33488996802` Portable Release — PASS;
- `33489296415` latest Single Active AI — PASS;
- `33489296349` latest Qt6 Crawl + AI Runtime full parity — PASS.

**Release artifact:** `3DPrintHub-CatalogCenter-v8.9.10`, ID `9793033040`, digest `sha256:68099747e151677fa355dcc4f0dad7d290a5f35ce8ad3ad5ff739dfba88e5533`.

**Rollback:**
- `backup/pre-err49-085-openrouter-jsonmode-image-qt-parity-20260901` → `f1c4fe58c04510d1721e3af2b3366925893fe1dc`;
- `backup/pre-err49-085-8-9-10-release-20260901` → `235712d7530ae26ae9e3af74a7bd0a8dedd06ff9`.

**Safety:** no Django migration, no Production MySQL write, no Host/Production source change, no secret change, no hard Product delete, no CAPTCHA/auth/proxy bypass.

**Prevention rule:** provider capability, release-version contracts and user-visible lifecycle/media state are separate contracts. Never infer strict Schema from generic JSON-mode support; never report/display final SEO media from a source cache when a finalized artifact exists; and every release bump must be validated simultaneously by manifest/config/launcher + the full Qt regression trigger set.


## ERR-49-084 — Product AI Link mode failed on MakerWorld 403 before Provider execution and apply success was not persistence-verified
**Date:** 2026-08-31
**Environment:** owner Local Windows Qt6 / Product #309 / Stage 1 `quick`.

**Observed owner evidence:**
- `provider=openrouter, model=openrouter/auto-beta, source_mode=link, stage=quick` failed at `crawler.public_http` with HTTP 403;
- exact `openai/gpt-oss-20b` failed at the identical stack location;
- the trace never reached `generate_translation_pack` / the OpenRouter request boundary;
- prior runs could receive AI output yet fail to produce the expected visible Product change.

**Root cause:**
1. Qt Product AI called `orchestrate_once` directly. Link mode resolved the source with `live_source_for_ai`, which used the direct public HTTP path and had no saved-data fallback for an explicit upstream 403/429.
2. The same blocked request could therefore make every AI model appear broken even though the Provider had not been called.
3. `changed_fields` was extended immediately after calling `db.update_product`; there was no post-write re-read proving the requested values persisted.
4. the previous variable-router gate matched exact `openrouter/auto` but did not catch the observed `openrouter/auto-beta` variant.
5. scoped locked/no-work stages could enter source acquisition before proving an AI request was actually needed.

**Correct fix:**
- Link remains live-first;
- catch only explicit `BlockedError` for blocked/rate-limited public HTTP and do not repeat that failed request unchanged;
- on that condition, use already persisted, sanitized Product/Crawl facts when they contain a valid source title;
- if persisted facts are insufficient, fail with an explicit source-data message and preserve the original block as the cause;
- expose requested vs effective source mode and show the fallback in Qt;
- run scope/no-work checks before live HTTP/Provider work;
- re-read SQLite after each AI stage update and compare every requested field before reporting it as changed;
- fail loudly when persistence cannot be verified;
- classify all `openrouter/auto*` IDs, including `openrouter/auto-beta`, as variable routers.

**Regression coverage added:**
- Link 403 → saved Product data fallback → Stage-1 Persian title actually persists;
- locked scoped Stage 1 performs no source fetch and no Provider generation call;
- a simulated no-op DB update raises instead of claiming success;
- both `openrouter/auto` and `openrouter/auto-beta` fail the Product default compatibility gate.

**Verification on exact code checkpoint `0c67fa30493d100b99ec37314586e0491ecbcda5`:**
- `33409112402` — Qt6 Crawl + AI Runtime CI — PASS;
- `33409112322` — Single Active AI CI — PASS;
- `33409112381` — Stage Finalization + Commerce Precision CI — PASS;
- `33409112367` — Windows Portable build/self-verify/artifact upload — PASS.

**Rollback:** `backup/pre-err49-084-ai-link-fallback-apply-verify-20260831` → `4802f8ba0ca7920f6ee047ebd4ffb57e45025d0a`.

**Safety:** no Django/Catalog migration, no Host/Production write, no secret change, no source/media bulk rewrite, no CAPTCHA/auth/proxy bypass.

**Prevention rule:** a source acquisition failure must never be presented as an AI-model failure. Link-mode AI must distinguish requested source from effective evidence source, must not retry a known blocked request unchanged, and must never report a field as applied until the persisted database value has been re-read and verified.

## ERR-49-082 — OpenRouter Product AI accepted media/tools-only models and could fall back to unconstrained text
**Date:** 2026-08-31
**Environment:** owner Local Windows Qt6 foreground QA after Phase49.3I.42C3.

**Observed owner evidence:**
1. Provider test used `google/lyria-3-clip-preview` and the Structured Product JSON path received timed Persian song lyrics instead of a JSON object, ending in `JSONDecodeError`.
2. Product #309 with `cohere/north-mini-code:free`, source mode `link`, failed because `SEO Title فارسی` returned empty.
3. Product #309 with the same model, source mode `data`, failed because the Persian title was generic/invalid and did not preserve source identity.

The existing downstream content validators behaved correctly: they rejected empty SEO and generic Product identity before bad content could be saved.

**Root cause:**
- model suitability ranking did not use live output modality/product-purpose metadata;
- `tools` / `tool_choice` were incorrectly treated as equivalent to native `response_format` / Structured JSON support;
- a music/media model could therefore appear usable for Product text work;
- a tools-only coding model could receive an overly strong Product/JSON badge;
- OpenRouter Structured calls used a weaker `json_object` request and could fall back to prompt-only JSON when a model rejected `response_format`, allowing unconstrained prose/song/code output;
- active Product AI did not require a previously verified live OpenRouter model capability profile before execution.

**Correct fix:**
- classify live model input/output modalities and exclude non-text media/embedding/rerank/moderation models from Product filters;
- separate native Structured JSON support from tool-calling support;
- mark coding-specialist models as unsuitable for Persian Product SEO/content;
- Product recommendation/sort now prioritizes text-capable + native Structured + Persian quality, then free/cost;
- OpenRouter Structured Product calls use strict `json_schema` and `provider.require_parameters=true`;
- OpenRouter no longer falls back to prompt-only JSON when the required Structured contract is unsupported;
- Structured Product calls use latency-first routing while ordinary bulk/content paths retain their existing routing intent;
- saving an OpenRouter Product model requires a live loaded model catalogue entry and stores a non-secret capability snapshot;
- Product AI estimate/execute preflight rejects stale/unverified/incompatible OpenRouter models before the mature orchestrator runs;
- settings UI now distinguishes `JSON✓`, Tools-only, coding-specialist and non-text models, and Product filters hide non-text models.

**Regression coverage:**
- Lyria/music model is rejected as non-text Product model;
- `cohere/north-mini-code:free` is rejected as tools-only/code-specialized Product Structured candidate;
- OpenRouter Structured request carries strict JSON Schema + `require_parameters`;
- exact selected model remains preserved;
- simple connection test still performs no hidden model-catalog scan;
- mature Qt/Crawl/Filament/Profile/Stage/Single-AI/legacy launcher regressions remain green.

**Intermediate failed condition:** run `33398832365` failed only because an older 42B2 regression still expected Structured Product routing to use `throughput`. The runtime condition had intentionally changed to latency-first. The stale test was corrected rather than rerunning the same failing expectation unchanged.

**Final verified code checkpoint:** `0421bccff040ced53513625af95d05e0c8c27a9a`.
- `33399095190` — Phase49.3I.42C3 Qt6 Crawl + AI Runtime CI — PASS;
- `33399095198` — Phase49.3I.17 Single Active AI CI — PASS;
- `33399095224` — Catalog Center Windows Portable Release — PASS.

**Rollback:** `backup/pre-err49-082-openrouter-product-model-gate-20260831` → `26761c81d04bbd74dc2c978b08e77f3250b0518b`.

**Safety:** no Django migration, no Catalog schema migration, no Product/media rewrite, no secret persistence, no Host/Production change, and no default launcher cutover.

**Prevention rule:** a Provider connection success is not a Product-model acceptance test. Product AI must require a text-capable model with verified native Structured JSON support and a real Persian Product probe; tool calling, free pricing or generic multilingual capability alone must never imply Product suitability.


## ERR-49-081 — Windows Playwright smoke probe was corrupted at the PowerShell/native `python -c` boundary
Status: `FIXED IN REPOSITORY / WINDOWS CI PASS / OWNER LOCAL RERUN NEXT`

Observed:
- owner Local was clean on the canonical branch and correctly advanced to `3f7038b52723aa2b70cd12d4c1a617c50d0ad4d8`;
- Catalog SQLite backup completed and source/backup SHA256 both matched `F0C1341C764074423A2214F0DFF80EEB9E1248DA69F5FE9470D1FDDA0B1A5422`;
- Python 3.12.10, PySide6 6.11.2, HTTPX 0.28.1, Protego and Playwright imports were healthy;
- the gate then stopped at the Playwright smoke marker with `NameError: name 'OK' is not defined`, and the retry produced the same class of error for `OK_AFTER_INSTALL`.

Root cause:
the Local runbook passed a multi-line Python here-string through the native-process `python -c` argument boundary. Windows PowerShell/native quoting transformed the quoted marker before Python evaluated it. The gate incorrectly classified this probe-code failure as a missing Chromium runtime and attempted an unnecessary browser install.

This was not evidence of a Qt acquisition/runtime defect. The Python traceback reached the marker line after `p.chromium.launch(headless=True)`, so the first browser launch itself had already succeeded.

Correct fix:
- repository-owned `RUN_PHASE49_3I42C_LOCAL_GATE.ps1` now sends multi-line Python through stdin: `$Script | & $Py -`;
- Chromium installation is attempted only when the actual Playwright error explicitly reports a missing executable / `playwright install`;
- other probe failures stop without a blind reinstall;
- the Qt Windows workflow now parses the Local gate with PowerShell's parser and regression-tests the exact PowerShell → Python stdin boundary.

Implementation:
- `71c55010bc900e8d3c1afd7cea71441193db68eb` — resilient owner Local gate;
- `e6980fcfb2bdc72846e007e9d935290225dcb39e` — CI syntax/stdin guard;
- Single Active AI run `33386654622` PASS;
- Phase49.3I.42C workflow run `33386654632` PASS, including PowerShell parser validation, the exact PowerShell → Python stdin regression boundary, Qt/acquisition regressions and launcher guards.

Prevention:
- do not send multi-line Python containing nested quoting through `python -c` in Windows Local gates;
- use stdin or a repository script for multi-line Python;
- only install Playwright browsers when the failure is actually a missing-browser failure;
- a probe/quoting error must never be relabeled as a dependency error;
- do not repeat the failed inline command unchanged.

## ERR-49-080 — Qt42B2 rollout CI exposed generated-source and guessed-test-name defects
Status: `FIXED / FINAL WINDOWS CI PASS`

Observed:
1. run `33369083134` stopped at compile because `qt6/__init__.py` contained literal escaped-newline text and the Stage-5 saver missed an opening call parenthesis;
2. run `33369290159` then reached mature regressions but referenced nonexistent `tests.test_phase49_3i35_operator_ledger`;
3. run `33369521548` passed compile/Qt/Filament/Profile/Stage regressions but referenced nonexistent `tests.test_phase49_3i17_single_active_ai_runtime`.

Root cause:
- one generated source blob serialized newlines incorrectly and one generated call site lost punctuation;
- the aggregate Qt workflow guessed two unittest module names instead of verifying the real Repository test names / canonical Single Active AI workflow.

Failed conditions were not repeated unchanged.

Correct fixes:
- `74e95a943d3324f3d00b4e61bd9a265efcca4e3f`: fixed real newlines and Stage-5 call syntax;
- `d433395cabc8ed488431f3b873adc337acb7d6b6`: switched to existing `tests.test_phase49_3i35_operator_workflow`;
- `c3b0105eaa6c6141eb6d6d8463a96d547101564c`: switched to canonical `tests.test_epic49_phase49_3i17_single_active_ai_runtime`.

Verification:
- final Windows Qt run `33369749205` PASS with every job step successful;
- dedicated Single Active AI run `33369749123` PASS;
- compile, Qt parity, mature Filament/Profile/Stage/AI regressions, Qt launcher, legacy launcher and source guards all passed.

Rollback anchors:
- `backup/pre-phase49-3i42b2-full-legacy-parity-20260830` → `6260f94cee531124446cf1b3e19ce0d95554d594`;
- `backup/pre-err49-080-qt42b2-compile-hotfix-20260831` → `fc4edfd3ccab089ac242e84f291dd6454b85d7d7`.

Prevention:
- generated source blobs must compile before functional tests;
- workflow test module names must be verified from the actual Repository tree or canonical workflow, never inferred;
- a failed CI command is not rerun until its root condition changes.


## ERR-49-079 — Qt Local preview gate used an obsolete ExpectedHead
Status: `FIXED / PREVENTION RULE ADDED`

Observed:
- owner Local checkout started clean on the canonical branch at `92a3f4df...`;
- `git fetch` + `git pull --ff-only` correctly advanced Local to live GitHub `3d32c251...`;
- the old 42A runbook still expected historical `fde58f38...`;
- the guard stopped with `UNEXPECTED HEAD - STOP` before backup/install/compile/Qt launch.

Root cause:
the runbook pinned a previously valid 42A documentation HEAD while the same canonical branch had legitimately advanced through 3I.43–45.

Resolution:
- do not rerun the stale command;
- verify the live remote branch SHA first;
- only then use the current approved GitHub HEAD in the guarded Local pull/test command.

Prevention:
every Local/Host runbook that pins a commit must compare its expected SHA to the live GitHub branch before write/install/migration/test steps. A mismatch is a stale-runbook stop, not an application failure.


### ERR-49-078 — robots.txt unreachable policy was incorrectly treated as unavailable
**Date:** 2026-08-30
**Environment:** Catalog Center 8.9.9 / Phase49.3I.43–45 public acquisition.

**Symptom/Risk:** the pre-fix `robots_policy()` generic exception path returned `allowed=True`. A robots 5xx/network failure could therefore be treated the same as a genuine robots 4xx-unavailable resource and allow acquisition while policy was temporarily unreachable.

**Root Cause:** robots resource states were collapsed into one catch-all branch instead of distinguishing unavailable, unreachable and rate-limited outcomes.

**Correct Fix:** commit `11379ca343c64c251e9c34dd907dffa5f7529e12` makes the robots gate explicit:
- genuine robots 4xx unavailable → `known=False`, `allowed=True`, status `unavailable`;
- HTTP 429 → `known=True`, `allowed=False`, status `rate_limited`;
- transient 5xx/network/transport failure → `known=True`, `allowed=False`, status `unreachable`;
- unexpected robots fetch/parse failure → conservative fail-closed `unreachable`.

Existing conditional-cache, Retry-After/cooldown and robots pacing behavior remain intact.

**Regression:** `tests/test_phase49_3i43_modern_acquisition_intelligence.py` now covers unreachable fail-closed, 4xx unavailable/non-blocking and 429 fail-closed states.

**Verification:** dedicated Windows workflow `33313008595` PASS on `846cb63038a79cfe450f5a60aa66e531cf6fe0de`, which contains this fix, plus all 3I.43/3I.45 modern acquisition tests and mature 3I.16/3I.38 acquisition regressions.

**Rollback:** `backup/pre-err49-078-rfc9309-robots-failclosed-20260830` → `3616bf222f394b769cb2e3198164d735fca5267b`.

**Prevention:** acquisition policy code must model unavailable, unreachable, rate-limited and explicitly denied states separately. A temporary network/server failure must never silently become permission.

### ERR-49-077 — Qt6 workflow referenced runner context before a runner/job existed
**Date:** 2026-08-30
**Environment:** new Phase49.3I.42 GitHub Actions workflow.

**Symptom:** run `33299686593` failed immediately and contained zero jobs.

**Root Cause:** `runner.temp` was referenced in job-level `env`. The runner context is not available at that workflow evaluation boundary, so GitHub rejected the job before execution.

**Failed condition:** do not rerun the same workflow definition unchanged.

**Correct Fix:** keep only static `QT_QPA_PLATFORM=offscreen` in job env and resolve `CATALOG_DATA_ROOT` inside the Windows PowerShell step using `$env:RUNNER_TEMP` after the runner is created.

**Verification:** corrected run `33299745502` PASS across dependency install, compile, Qt tests, 3I.41 regression, offscreen launcher, legacy launcher guard and no-Tk source guard.

**Prevention:** GitHub contexts with runner lifecycle scope must be resolved at step runtime unless documentation explicitly permits their use at the earlier evaluation boundary.


### ERR-49-076 — Stage-2 multi-Filament selection was technically possible but operationally ambiguous
**Date:** 2026-08-29
**Environment:** Catalog Center 8.9.8 / Stage 2 after ERR-49-075.

**Symptom:** an inventory with many Filaments could only be managed through an extended Treeview selection whose multi-select behavior depended on Ctrl/Shift. The operator could not clearly see the complete Product selection set, global Filament definition was mixed into Product editing, and repeated Products encouraged repeated manufacturer/material typing.

**Root Cause:** the older UI modeled global Filament inventory and per-Product assignment as one filtered table. The data model already had reusable global inventory, but the final operator surface did not expose that ownership boundary.

**Correct Fix:** Phase49.3I.41:
- global main-app Filament Library;
- grouped PLA/PETG/etc. rows;
- one-click child/group checklist;
- dedicated Product selected-Filament pane;
- reusable manufacturer/brand/material selectors;
- explicit Product commit;
- Product fixed-price preservation;
- Site Bridge Filament entity synchronization.

**Site consistency:** Save/update/deactivate uses authenticated Bridge Filament upsert. Local save remains successful if the Site is temporarily unreachable; status is reported truthfully and Sync All is available.

**Migration safety:** no new migration. The bridge endpoint depends on existing `store.0039` + `0040`; do not deploy to Production until actual Host migration state and backups are verified.

**Rollback:** `backup/pre-phase49-3i41-filament-library-sync-20260829` → `92a3f4dfcf64d5fedaf837eb9a37dac028cabd59`.

**Prevention:** global reference/master data must have a dedicated management surface; Product forms should select from it and separately display the Product-owned selection state rather than overload native multi-select keyboard semantics.


### ERR-49-075 — saved Filament hidden after save and price preview used stale/zero facts
**Date:** 2026-08-29
**Environment:** Catalog Center 8.9.8 / Phase49.3I.40 after ERR-49-074 owner visual QA.

**Owner visual evidence:**
- a newly created Filament saved successfully but did not become visible in the current list;
- the main inventory row showed a valid sale rate (example owner evidence: `4,200 تومان/گرم`) while the price preview opened on a different/stale Filament and showed material/print/supervision/preheat/total as zero;
- the selected-Filament editor was still the older 3I.39 dialog (including the Product fixed-price field) instead of the final 3I.40 global Filament editor with live rate calculation;
- current mode could be `range`, while the popup still attempted formula-style component rows, which was misleading.

**Root Cause:**
1. `add_available_material_color()` wrote all operational fields but its immediate post-upsert SELECT omitted `print_hourly_rate`, `supervision_hourly_rate`, preheat fields and `filament_image_url`; a just-saved in-memory snapshot therefore lost those facts until a later full inventory reload.
2. `edit_selected_offer()` directly called the local 3I.39 `open_offer_editor` closure, bypassing the final 3I.40 method override.
3. after save, the current manufacturer/material filters were not switched to the saved Filament, so a valid new row could be hidden by the previous filter.
4. pricing preview/summary primarily used the persisted Product Filament snapshot; it did not refresh that snapshot from current global Filament facts and did not use an unregistered currently selected Filament as a draft preview.
5. `range` preview fell through to the formula table instead of explaining the active range mode.

**Correct Fix:**
- return the complete operational Filament row immediately after upsert;
- route selected-Filament editing through the final composed 3I.40 editor;
- after save, switch company/material filters to the saved Filament, refresh the list, select/focus/scroll to the exact row;
- resolve pricing from fresh global Filament facts while preserving Product-only fixed price;
- if the operator selects a not-yet-registered Filament, use it as a clearly marked draft price preview;
- make range preview show the stored range and explicitly instruct switching to formula mode for component calculation;
- keep the explicit `ثبت Filamentهای انتخابی روی محصول` boundary; saving a global Filament does not silently attach it to the Product.

**Code:** `38d030024463a2057a10ad338abff5b030eb7e50`, `ab5f35523cbd76c79ed81344be57eb6b7485b075`, `cb78cb3ceb771fab54fcb8876dcd080516dcd462`, ttk fix `93b6e5c017965e50e62052afea37bfb30a86cc9d`.

**Regressions:** `ed4784f3019b2cf48c212ea429cb1b67420cbc97`, `58aac85bfd4bc0875d21c107515c8050fe0ddf74`, `7e7f8fcf3c07b5aeae9bc59684cc6fac97699f2d`, `d8661288273834a98627a1ec257b838b4a4ab086`.

**Rollback:** `backup/pre-err49-075-filament-refresh-pricing-preview-20260829` → `d66c68f36d1fd3e4143d461bccd999046c4baaf7`.

**Verification status:** GitHub source/tests updated. Owner Local compile + focused/full regression + short foreground Stage-2 QA is required. Production untouched.

**Prevention:** any DB upsert helper used to hydrate UI state must return the same operational facts that a full list/read returns; final composed UI callbacks must delegate through the class method override rather than close over an earlier implementation.


### ERR-49-074 — final Stage-2 price/rate calculation disappeared from the visible operator surface
**Date:** 2026-08-29
**Environment:** Catalog Center 8.9.8 / Phase49.3I.40 after owner acceptance of ERR-49-073.

**Owner evidence before change:** exact ERR-49-073 regressions 2/2 PASS, OpenRouter-only 4/4 PASS, full Windows stage regression 73/73 PASS, foreground launch PASS. The image Metadata refresh issue cleared and the owner reported the Product ready for publication. Remaining Stage-2 usability regression: the mature calculation logic still existed, but the always-visible final amount/rate result had been removed from the final 3I.39/3I.40 composition. The visible buttons also still said `Offer`, while the operator terminology requested is `Filament`.

**Root Cause:** Phase49.3I.39 retained `formula_price_breakdown()` and a popup preview, and 3I.40 retained the exact global filament-rate facts, but the final visible Stage-2 card no longer exposed the computed final amount continuously. User-facing labels inherited internal historical `offer_*` naming.

**Correct Fix:**
- restore an always-visible final price summary for fixed, formula and range modes;
- formula summary uses the existing exact material + print + supervision + preheat + assembly calculation across registered Filaments and valid production rows;
- global Filament editor now shows the live final roll basis and exact Toman/gram rate from explicit sale price versus USD × explicit FX; no FX is invented;
- visible buttons/dialogs/readiness say `Filament`, not `Offer`;
- retain internal `offer_*` function/schema/API identifiers for backward compatibility; no storage/schema rename;
- enlarge the Filament editor so the added calculation panel and action buttons remain visible.

**Code:** `9540558468cc75bf0248547e7440f3647eeb4cd3`, `0c795bc0b7084b2e175f47f34533aa596d90fb03`, `267dc565b25ca74f3971334b7ad37d5c919a98ac`, regressions `109aaea748e7750bb22295aedf94de34ce617d88` + `4efc5a8350a3e9fbb7ade41f1098bc9cb9c80a7c`, layout `e4c1f3345bf9416bde11b6b6c7c7d31f6cdfd09c`.

**Rollback:** `backup/pre-err49-074-filament-rate-final-display-20260829` → `954c0516661e6c70145d7f6f395b4e92ceeb40bd`.

**Must not touch:** Catalog DB schema, Product identity, image/SEO finalization, OpenRouter AI contract, crawler/acquisition, Django migrations, Production.

**Verification status:** GitHub code/regressions updated. Owner Local focused/full/foreground retest is required before starting the website receive/deploy batch.

**Prevention:** final UI composition tests must assert not only that pricing math exists, but that the operator can continuously see the authoritative result and the requested domain terminology.


### ERR-50-017 — Store 0040 CI froze Decimal string presentation instead of numeric value
**Date:** 2026-08-29
**Environment:** GitHub Actions `Phase50 Variant2 + Profile Matrix CI`, migration `store.0040_phase50_filament_offer_operations`.

**Symptoms:** compile, Storefront JavaScript, Django check, `makemigrations --check --dry-run`, migration plan and full CI SQLite migration all passed, but the regression step had two failures:
- `preheat_hours`: expected string `24.00`, runtime serialization returned `24`,
- `current_stock_grams`: expected string `3000`, runtime serialization returned `3000.0000`.

**Root Cause:** tests asserted a presentation-specific Decimal string even though the business/API contract is the numeric value. Equivalent Decimal values can have different textual scales.

**Failed Attempt:** do not rerun workflow `33246706102` unchanged; the deterministic assertions would fail again.

**Correct Fix:** compare the Decimal facts numerically rather than freezing insignificant trailing-zero formatting.

**Verification:** fix commit `b59c93cf37dcb66d3e97f61d2669df6e1d1644a4`; Phase50 workflow `33246843145` PASS, including full migration through 0040 and 21 Store/Profile/Checkout/Offer regressions.

**Prevention:** only assert exact decimal string formatting when formatting itself is an explicit public contract. For numeric commerce facts, normalize/compare numerically.

# ERROR KNOWLEDGE BASE

Search this file before troubleshooting. Never repeat a failed action unchanged. Detailed incident transcripts remain in Git history; this file keeps the current operational root-cause/fix/prevention knowledge.

## RESOLVED / CANONICAL PHASE49 ERRORS
- **ERR-49-001 — Tk pack/grid collision:** one geometry manager per parent; use holder frames.
- **ERR-49-002 — delayed thumbnail callback after widget destruction:** verify widget lifetime before async UI mutation.
- **ERR-49-003 — destroyed ProductWorkspace used as messagebox parent:** async result must verify parent existence.
- **ERR-49-004 — missing optional shell attributes:** guarded access only.
- **ERR-49-005 — image SEO semantic signature false-stale:** normalize structured JSON before hashing.
- **ERR-49-006 — dynamic consultation flag overwritten:** downstream state uses contract-aware merge/OR.
- **ERR-49-007 — PS5.1 NativeCommandError despite exit 0:** native exit code is truth.
- **ERR-49-008 — trace Bearer redaction order leak:** mask Bearer credentials first.
- **ERR-49-009 — later phase installed inside older independent installer:** compose phases at launch/runtime root.
- **ERR-49-010 — Bridge main-image materialization failure:** target Media ownership is a publish prerequisite.
- **ERR-49-011 — test guessed upsert return contract:** resolve persisted product by real identity.
- **ERR-49-012 — security test coupled to one mask format:** assert secret absence semantically.
- **ERR-49-013 — explicit MakerWorld Search URL ignored:** explicit valid operator URL is authoritative.
- **ERR-49-014 — discovery full-fetched before review:** Preview and acquisition are separate.
- **ERR-49-015 — runtime pricing choices caused phantom migration:** never mutate migration-owned Django field metadata at runtime.
- **ERR-49-016 — PS5.1 runner encoding failure:** Windows runners are ASCII-only and CI-enforced.
- **ERR-49-017 — Products UI patch missed real UX87 boundary:** patch/test final visible composition boundary.
- **ERR-49-018 — AI progress painted after blocking preflight:** first-paint before blocking work.
- **ERR-49-019 — stale Chat-pinned HEAD:** live fetch + clean exact branch + ff-only + Local HEAD == Remote HEAD.
- **ERR-49-020 — product images clipped:** pixel viewport must not use Tk text-unit dimensions.
- **ERR-49-021 — page/group URL misclassified as Product:** source model URL pattern is authoritative.
- **ERR-49-022 — Treeview selection feedback loop:** one-way selection sync + reentrancy guards.
- **ERR-49-023 — secure credentials looked lost:** hydrate real visible controls from secure storage.
- **ERR-49-024 — Preview embedded JS invalid escaping:** embedded browser JavaScript escaping is regression-tested.
- **ERR-49-025 — Provider Hub keys/models missing visually:** hydrate current Provider Hub widgets.
- **ERR-49-026 — visible All-Fields bypassed Task Center:** exact visible action routes to bounded observable AI.
- **ERR-49-027 — AI rerun could not refresh generated fields:** refresh AI-owned values, preserve manual edits, reject generic titles.
- **ERR-49-028 — HTTP success then delayed Tk callback crash:** freeze exception values; bounded trace/watchdog.
- **ERR-49-029 — provider JSON schema mismatch / busy state:** exact schema + one repair + immediate abort release.
- **ERR-49-030 — exact-page discovery worked but UI hid state/results:** final UX87 boundary + live state + contain-fit images.
- **ERR-49-031 — Windows URL paste + batch browser flashing:** explicit paste, headless batch, visible per-candidate error.
- **ERR-49-032 — new UI hid mature scan controls and forced 403-prone route:** restore mature controls; optional paths additive.
- **ERR-49-033 — correct listing links still depended on fragile per-product Full Fetch:** bulk staging/Add-to-Products removes Rich Direct dependency.
- **ERR-49-034 — Locator.evaluate_all SyntaxError aborted discovery:** resilient discovery/image fallback ladder; never one technique as sole gate.
- **ERR-49-035 — Product AI mixed saved identity with provider fallback/model probes:** exactly one saved Provider/Model/key; no hidden model scan or AI-on-open.
- **ERR-49-036 — generic discovery title poisoned Product identity/SEO:** canonical source identity before persistence and before AI.
- **ERR-49-037 — Product AI could wait 210 seconds with weak start diagnostics:** bounded provider timeout + request-start/success/error/timeout trace.
- **ERR-49-038 — worker crossed Tk/Tcl thread boundary:** queue worker completions to the Tk main thread and snapshot Tk state before worker start.
- **ERR-49-039 — AvalAI Product request contract mismatch:** exact saved model + schema-first structured output + deterministic source fetch.
- **ERR-49-040 — diagnostics call rejected provider/model kwargs:** provider/model belong in sanitized detail; provider HTTP trace uses the dedicated AI request logger.
- **ERR-49-041 — hidden startup provider model scans:** model discovery is process-lifetime operator-explicit only.
- **ERR-49-042 — non-text model accepted for Product content:** reject obvious audio/music/image/video/embedding/moderation routes.
- **ERR-49-043 — exact-link AI triggered layered save storm:** persist only prerequisites before background generation.
- **ERR-49-044 — diagnostics/Product writes shared SQLite transaction connection:** dedicated diagnostics connection + serialized common DB writes.
- **ERR-49-045 — finite runtime log rotation conflicted with cumulative troubleshooting:** append-only runtime logging.
- **ERR-49-046 — delayed old gallery callback restored horizontal layout:** patch the final delayed layout callback at the outer composition boundary.
- **ERR-49-047 — Product AI completion depended on hidden image downloads:** text AI and source-image network acquisition are separate boundaries.
- **ERR-49-048 — readiness locking conflicted with canonical stage order:** readiness blocks publish, not navigation.

### ERR-49-049 — Exact-link category lookup called nonexistent `Database.categories()`
Correct fix: compatibility bridge delegates to mature `App.get_all_categories()` provider.

### ERR-49-050 — Exact-link canonical title helper bound `current_title` twice
Correct fix: delegate with named arguments matching the mature signature.

### ERR-49-051 — Production Hero referenced internal imported-catalog media
Correct fix: public Hero uses Product-owned gallery/main media or safe remote fallback; never widen public routing to imported working-media.

### ERR-49-052 — Product Save/AI rebuilt the entire Products gallery and thumbnails
**Date:** 2026-08-26
**Environment:** Windows Catalog Center with a large Product catalog.

**Symptoms:** pressing AI or editing a Product visibly refreshed the Products page; repeated actions became expensive with many cards/images.

**Root Cause:** mature `ProductStudio.save()` called global Product refresh/load methods even for silent Save; AI preflight reused silent Save and the Product Explorer rebuilt cards/thumbnails.

**Correct Fix:** Phase49.3I.29 defers global refresh and pages visible Products to 48 cards while retaining the full result set; Phase49.3I.31 batch refreshes once at the batch boundary.

**Prevention:** Product-scoped Save/AI must not rebuild the global Products Explorer. Batch may refresh once at completion.

### ERR-49-053 — Generic/silent Product Save could erase the canonical source URL
**Date:** 2026-08-26
**Environment:** Windows Catalog Center Product Workspace.

**Symptom:** after pressing an apparently unrelated Product action, the saved Product source link disappeared.

**Root Cause:** mature `ProductStudio.save()` calculated the canonical link only as `source_url.get().strip() or spec_source_url.get().strip()`. When both mirrored UI controls were temporarily blank, generic/silent Save wrote an empty `source_url`, recomputed `normalized_url` and regenerated fingerprint from empty identity. Silent Save is reused by close, refetch, AI preflight, publish and layered Workspace actions.

**Important previous condition:** this was not a crawler/OpenRouter/AvalAI deletion. The destructive write happened at the common Save boundary.

**Correct Fix — Phase49.3I.32:**
- final Workspace Save wrapper after all older layers,
- explicit non-empty link edits remain valid,
- transient dual-blank UI state preserves an already stored DB source URL,
- resolved canonical URL is fed back into both controls before mature Save,
- post-save invariant restores `source_url`, `normalized_url` and fingerprint if any legacy layer still clears them,
- already damaged Products recover only an exact previously stored HTTP/HTTPS URL: `product_history` first, matching `discovered_urls(source_code, external_id)` second,
- recovery is local-only, uses no network and never guesses/reconstructs a URL,
- recovery is recorded in Product history/diagnostics.

**Verification:** targeted CI run `32996526852` PASS and packaged Windows run `32997106056` PASS.

**Prevention:** generic Save, silent Save, AI, close, refetch, image or publish-related flows are never destructive unlink operations. Clearing a canonical source URL requires a future explicit separately confirmed unlink action.

### ERR-49-054 — First Catalog Center 8.8.2 Windows release gate retained stale `8.8.1` test literal
**Date:** 2026-08-26
**Environment:** GitHub Actions `Catalog Center Windows Portable Release`, run `32996526842`.

**Symptom:** Windows compile passed and all new Phase49.3I.32 source-link tests passed, but the regression stage failed after 112 tests with one failure: `Epic49OperatorUIContractTests.test_current_release_and_resilient_staged_exe_build_are_enabled` asserted `APP_VERSION == "8.8.1"` while runtime version was correctly `8.8.2`. Launcher/build/artifact steps were skipped because the gate stopped correctly.

**Root Cause:** a historical UI contract test hard-coded the previous release version instead of checking atomic release identity. The application/launcher/manifest/config had already moved to 8.8.2.

**Failed Attempt:** do not rerun `32996526842` unchanged; the failing condition was deterministic and unrelated to the source-link runtime fix.

**Correct Fix:** replace the stale literal with `APP_VERSION == PACKAGE_MANIFEST["version"]`; the dedicated launcher/config/version consistency test continues to verify the rest of the atomic release identity.

**Verification:** Windows rerun `32997106056` PASS on `5208aa4dd3b070e9a7c7c6d6dde9b60569879631`: full regression, launcher composition, source-link invariant, one-file PyInstaller build/self-verify, release manifest/SHA256 and artifact upload all PASS. Public Release publication was intentionally skipped pending owner QA.

**Prevention:** release tests must compare canonical identity sources, not freeze a previous version literal. Version bumps are atomic across runtime, launcher, manifest, config and tests.


### ERR-49-055 — Generated portable release output made the Local gate block its own next run
**Date:** 2026-08-27
**Environment:** canonical Windows checkout `D:\projects\3DPrintHub`.

**Symptom:** after a successful `-BuildExe` run, `catalog_center/release/` appeared as an untracked path. The next Phase49.3I.31-32 gate stopped at `WORKTREE DIRTY` before reaching `-LaunchApp`, so the new head was never actually launched.

**Root Cause:** `build_portable_exe.py` intentionally writes versioned EXE/manifest/SHA files under `catalog_center/release/<version>/`, but `.gitignore` ignored `build/` and `dist/` without ignoring the generated `catalog_center/release/` output. The gate correctly rejects real source dirt, but could not distinguish its own generated release output.

**Failed Attempt / Important distinction:** do not treat this log as an application startup crash. In the reported run the gate exited before the launcher step. Do not reset/stash/delete the generated EXE as a cleanup shortcut.

**Correct Fix:** add `/catalog_center/release/` to the repository `.gitignore` and regression-test that the generated release path stays excluded from Git status. Existing release files are preserved locally; no source/database/Production state is removed.

**Verification:** dedicated regression added in `catalog_center/tests/test_epic49_operator_workflow.py`; Windows CI run `33042158052` is the verification gate for the fix.

**Prevention:** any deterministic build/release output created inside the working tree must be explicitly ignored (or written outside the repository) before a clean-worktree gate depends on `git status`.


## RESOLVED PHASE50 / RELEASE INCIDENTS

### ERR-50-001 — Phase50 Admin CI used non-canonical Django environment names
Use `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`.

### ERR-50-002 — Dynamic ModelAdmin URL patch unstable at final URL boundary
Use explicit project-level routes wrapped by `admin.site.admin_view`.

### ERR-50-003 — Phase50/Catalog release identity mismatch class
Version identity is atomic across app version, launcher, manifest, config and tests; do not keep stale literal expectations.

### ERR-50-004 — Frozen portable verification assumed launcher source file
Frozen verification tests import/runtime contracts, not physical `.py` presence.

### ERR-50-005 — Admin media patch replaced mature list contract
Extend final mature ModelAdmin composition; preserve dependent list/edit/link invariants.

### ERR-50-006 — Unified Product Admin regression assumed stale `seo_status`
Correct fix: preserve mature Product list and assert current boundary-owned invariants. CI run `32941662288` PASS.

### ERR-50-007 — Production `git fetch --prune origin` left active branch remote-tracking ref stale
**Date:** 2026-08-26
**Environment:** `/home/sfkilvrs/3dprinthub`.
**Root Cause:** host `remote.origin.fetch` tracked only `+refs/tags/v0.33.0:refs/tags/v0.33.0`; normal fetch did not advance branch refs.
**Correct Fix:** verify `git ls-remote`, explicitly fetch active branch to `FETCH_HEAD`, verify exact SHA/ancestry, ff-only merge.
**Prevention:** never trust `origin/<branch>` on this host without checking refspec/upstream.

### ERR-50-008 — Legacy permanent Django filter column crushed modern Admin changelists
Keep native filter semantics but move node into an on-demand Velzon drawer; Product Admin CI `32955310832` PASS.

### ERR-50-009 — Velzon absolute footer and document-level active-menu scroll caused refresh flash/page jump
Correct fix: normal-flow footer, stable flex shell, 290px sidebar, internal sidebar/SimpleBar scrolling only. Admin CI `32958276378` PASS; deployed at `c283864290f9c989a9fcdf24ee8eef519560e917`.

### ERR-50-010 — cPanel Bash process substitution failed because `/dev/fd` was unavailable
Use Production Python or portable temp-file/pipeline enumeration; do not depend on `< <(...)` on this Host.

### ERR-50-011 — Variant API verifier executed JSON as Python source
Invoke `python - <json-path> ...` and parse data with `json.load`; JSON payloads are arguments/data, never executable source.

### ERR-50-012 — Profile Variant API treated `price_breakdown` callable as a dict
**Date:** 2026-08-27
**Environment:** Phase50 Profile Matrix CI.

**Symptom:** `/store/api/variant-commerce-options/` raised `AttributeError: 'function' object has no attribute 'get'` when the Profile Matrix test requested the selected Variant price.

**Root Cause:** `ProductVariant.price_breakdown` is the mature callable pricing contract. The new API serialization boundary read the method object with `getattr(...)` but did not execute it before using `.get("unit_price")`.

**Failed condition:** do not rerun the failing Profile Matrix CI unchanged; the failure is deterministic at the API boundary.

**Correct Fix:** resolve `price_contract = variant.price_breakdown`, execute it when callable, then serialize the returned pricing dict. This preserves the canonical Phase50 pricing policy wrapper and avoids duplicating price logic in the endpoint.

**Verification:** Profile Matrix/Checkout CI run `33051311828` PASS; profile fixed-price API regression returns the expected Variant price.

**Prevention:** API serializers must execute mature no-argument domain contracts before reading their returned mapping; do not treat bound methods as data.

### ERR-50-013 — Saved-address checkout was rejected by the new shipping policy wrapper
**Date:** 2026-08-27
**Environment:** Phase50 Checkout regression.

**Symptom:** checkout using a valid saved address returned HTTP 200 with form errors instead of the expected 302 success. Two immutable-checkout tests failed.

**Root Cause:** mature `CheckoutOperationsForm.clean()` intentionally returns early when `saved_address` is selected. The Phase50 commerce wrapper then validated `cleaned["address"]` / `postal_code` / location fields, which are empty in that mature saved-address flow.

**Correct Fix:** when `saved_address` exists, shipping scope/address/postal rules resolve province/county/city/address/postal code from that persisted address object; only new-address checkout uses raw cleaned form fields.

**Verification:** CI run `33051311828` PASS, including both immutable checkout tests and saved-address checkout redirect.

**Prevention:** wrappers around mature forms must honor the mature form's alternate data source/early-return semantics instead of assuming every field is populated in `cleaned_data`.

### ERR-50-014 — Downstream Profile state hid valid size/weight choices and could show another size's price
**Date:** 2026-08-27
**Environment:** Storefront dependent Profile selector.

**Risk/Symptom:** after a customer changed size, the currently selected downstream weight/build could constrain the option list for an upstream dimension. Price badges for a weight were also calculated from every Product Variant with that weight, so a 150 g price from size 20 could appear while viewing size 30.

**Root Cause:** option rendering used the complete current state for every dimension and calculated option-price pools globally by dimension value.

**Correct Fix:** each dimension now filters only by selections that occur **before** it in the configured Profile hierarchy. Clicking an upstream option clears downstream state before choosing a valid canonical Variant. Weight/Profile price badges are computed from the upstream-scoped candidate pool.

**Verification:** dedicated Node behavior gate `PHASE50_PROFILE_SELECTOR_HIERARCHY=PASS` plus full Store run `33051311828` PASS. The gate proves size 30 exposes all of its 150/200/300 g rows and uses the size-30 price for 150 g.

**Prevention:** dependent option matrices are prefix trees: later selections never determine the availability or price of earlier-level options.

### ERR-50-015 — Windows portable workflow did not watch mature Product studio publish-gate files
**Date:** 2026-08-27
**Environment:** GitHub Actions Windows portable release.

**Risk:** Profile Matrix publish-readiness fixes in `catalog_center/app/product_studio.py` and `catalog_center/app/epic49_product_studio.py` could pass targeted CI without automatically producing a fresh immutable Windows artifact.

**Root Cause:** `Catalog Center Windows Portable Release` path filters watched the newer 3I modules but omitted those two mature Product studio files even though the packaged application imports them.

**Correct Fix:** add both mature Product studio files to the Windows release workflow trigger.

**Verification:** Windows portable run `33051114515` PASS on `b3280dd67cd7772f337f6792036ea92d3f252747`; artifact ID `9637671099`; EXE SHA256 `32aed719e6d374447fc4b05f09a30fe12f0ce4dc05e570382f2e74036044900c`.

**Prevention:** immutable release workflows must watch every source boundary that materially changes the packaged runtime, including mature wrapped files.


### ERR-50-016 — `support_weight_grams` runtime metadata drifted from migration 0039
**Date:** 2026-08-27
**Environment:** GitHub Actions `Phase50 Variant2 + Profile Matrix CI`, failed run `33059803005`.

**Symptom:** `python manage.py makemigrations --check --dry-run` proposed an unapproved `0040_alter_productvariant_support_weight_grams.py`.

**Root Cause:** the mature `phase49_3f_pricing` runtime contributes `ProductVariant.support_weight_grams` before the newer Phase50 filament runtime sees the model. The field shape matched migration 0039 except its `verbose_name` was `وزن ساپورت (گرم)`, while migration 0039 declared `وزن ساپورت مصرفی`. Django therefore detected model-state metadata drift.

**Failed condition:** the failing migration gate was not rerun unchanged and no fake 0040 migration was accepted.

**Correct Fix:** align the mature runtime-contributed field metadata exactly with migration `0039_phase50_filament_offer_pricing`; keep one schema field and one migration authority.

**Verification:** commit `d519a360e65b79db4b62af206b95f63c3539bc12`; Phase50 run `33059883188` PASS, including no migration drift, migration through 0039 and 16 Store/Profile/Checkout tests.

**Prevention:** when a later formal migration owns a field that an older runtime layer may dynamically contribute first, field metadata (`type/max_digits/decimal_places/default/null/blank/verbose_name`) must remain identical. Always gate with `makemigrations --check --dry-run` before Production.

### ERR-49-056 — Catalog Center 8.9.1 Windows gate retained stale quick-price and package-version expectations
**Date:** 2026-08-27
**Environment:** GitHub Actions `Catalog Center Windows Portable Release`, failed run `33059799929`.

**Symptoms:**
- `test_phase49_3i33_operator_workflow` still required the removed `قیمت قطعی فروش (تومان)` quick-page authority,
- `test_v854_launcher` detected `config.example.json.package_version = 8.9.0` while Manifest/App/Launcher were already 8.9.1.

**Root Cause:** the 3I.35 redesign intentionally moved price/weight/Profile authority out of the quick page, but the older UI contract test still asserted the retired control. The release bump also updated App/Manifest/Launcher before the example config version.

**Failed condition:** the failing Windows command was not rerun unchanged.

**Correct Fix:** update the test to assert the new invariant — quick-page fixed-price authority is absent and price/weight/Profile live only in the order/pricing/options stage — and align `config.example.json.package_version` to 8.9.1.

**Verification:** exact runtime snapshot `2622818d898e19b745c61ff653b80c03d22288f1`; Windows run `33060047878` PASS through regression, launcher, source URL guard, one-file EXE, browser smoke, self verify and artifact SHA.

**Prevention:** a Catalog version bump is an atomic contract across `app/version.py`, `launch.py`, `PACKAGE_MANIFEST.json`, `config.example.json` and launcher tests. Contract tests must represent current business ownership, not require intentionally retired UI controls.


### ERR-49-057 — PowerShell multiline `python -c` DB probe stripped Python quotes in Local owner gate
**Date:** 2026-08-27
**Environment:** canonical Windows checkout `D:\projects\3DPrintHub`, owner Local QA wrapper at branch HEAD `35ab63105f30fdca42518d5273a424a3200977e3`.

**Symptom:** Local owner gate passed repository verification, live GitHub verification and Catalog SQLite backup, then failed before any new migration with:
`SyntaxError: unterminated string literal` while executing the embedded Python DB detector. The received Python text had lost quote characters around mapping keys/strings (for example `db.get(ENGINE)` instead of `db.get("ENGINE")`).

**Root Cause:** a PowerShell expandable multiline here-string was passed directly as a native `python -c` argument. Native argument quoting/serialization changed the embedded Python quoting. This is a wrapper/command transport defect, not a Django/database/schema failure.

**Failed condition:** do not repeat the same multiline `& $Py -c @"..."@` probe unchanged.

**Correct Fix:** feed a single-quoted PowerShell here-string to Python standard input (`... | & $Py -`) or use a simple one-line command whose quoting is unambiguous. Continue from the failed DB-verification boundary after re-verifying exact branch/head/clean worktree. Create a fresh backup of the effective Local Django SQLite file before applying any pending migration.

**Safety:** the failed owner run stopped before its migration stage, therefore that failed run did not apply `0039`. An earlier Local run at `ca9cc116...` had already applied `0034..0038` and passed 15 Store/Profile/Checkout tests.

**Prevention:** Windows operational runbooks must not pass nontrivial multiline Python source as an expandable native `-c` argument. Prefer stdin with a single-quoted here-string for read-only probes.


### ERR-49-058 — Local gate `CATALOG_CENTER_LAUNCHED=YES` did not prove visible owner UI launch
**Date:** 2026-08-27
**Environment:** Windows owner Local QA, Catalog Center 8.9.1.

**Symptom:** automated gate ended with `CATALOG_CENTER_LAUNCHED=YES`, but the owner did not see the new UI and could not perform visual acceptance.

**Root Cause:** `RUN_PHASE49_3I31_SMART_AI_GATE.ps1 -LaunchApp` uses PowerShell `Start-Process`, which starts Catalog Center as a detached process and immediately prints the launch marker. The marker proves the process-start command was issued; it does not prove the window was visible/focused or that owner visual QA occurred.

**Correct Fix:** for owner visual QA, launch the exact GitHub-synced source in the foreground with the canonical venv Python and `launch.py --debug`. Keep the terminal attached so startup/runtime errors remain visible. The 3I.35 UI is inside the Product workspace/order-pricing-options surface, not a replacement for the home screen.

**Prevention:** do not use `CATALOG_CENTER_LAUNCHED=YES` as evidence of visual acceptance. Automated launch verification and owner-visible UI QA are separate gates.


### ERR-49-059 — 3I.35 AI resilience panel mixed `grid` into the pack-managed Settings parent
**Date:** 2026-08-27
**Environment:** owner foreground Local launch of Catalog Center 8.9.1 on `D:\projects\3DPrintHub`.

**Symptom:** foreground `launch.py --debug` reached real application initialization and then aborted before any window became usable with:
`_tkinter.TclError: cannot use geometry manager grid inside ...!frame10 which already has slaves managed by pack`.

**Root Cause:** UX87 `settings_tab` is a pack-managed parent. Phase49.3I.35 created the new “پایداری AI گروهی — تنظیمات مادر” LabelFrame directly under `settings_tab` but called `panel.grid(...)`. This violated the existing `ERR-49-001` rule: one geometry manager per parent.

**Correct Fix:** keep the outer 3I.35 AI settings panel on the parent’s existing manager with `panel.pack(fill="x", padx=8, pady=8)`. Internal controls may continue using `grid` because they are children of the panel, not siblings in `settings_tab`.

**Regression:** `test_ai_resilience_settings_respects_pack_managed_settings_tab` asserts the outer panel uses `pack` and that the old direct `panel.grid(row=50,...)` contract does not return.

**Verification:** targeted Phase49.3I.31–35 run `33066472847` PASS; Single Active AI run on the final release head PASS; Windows one-file run `33066468014` PASS on runtime `9bd9d0b4cd070a35c82c6ecefd6f6b3027b20284`, including compile, Phase49 regression, launcher composition, source URL guard, one-file build/self-verify, manifest/SHA and artifact upload.

**Release:** Catalog Center `8.9.2` / build `2026.08.27.4`; artifact `9643957471`; EXE SHA256 `fac29fc610215cfc4115fcdb4c005fc69f99c3e6569b44c501d63ec82d6ba257`.

**Prevention:** any additive UI layer must inspect the final visible parent’s existing geometry manager before mounting widgets. A launch marker or `--verify-only` does not replace foreground owner startup QA.


### ERR-49-060 — Profile Matrix selection callback called an unbound short-name helper
**Date:** 2026-08-27
**Environment:** owner foreground Local QA of Catalog Center 8.9.2 after `ERR-49-059` startup geometry fix.

**Symptom:** Catalog Center 8.9.2 itself started successfully, but opening real Products 305 and 303 emitted repeated Tk callback failures and prevented the Profile/Order workspace from becoming usable:
`AttributeError: 'ProductWorkspace' object has no attribute '_profile_by_key'`.

**Evidence:** owner diagnostic generated at local 14:54:17 showed 8.9.2/build 2026.08.27.4 startup success, Product Workspace open events for 305 and 303, then four repeated callback failures at 14:53:54 and 14:54:00. The current-session hidden-model-scan warnings are expected safeguards, not this failure.

**Root Cause:** `phase49_3i34_profile_matrix.install_workspace()` defined local helper `_profile_by_key` but installed it on the wrapped class only as `_phase49_3i34_profile_by_key`. `_load_selected()` incorrectly called `self._profile_by_key(key)`, a name never installed on `ProductWorkspace`. Other Profile Matrix call sites already used the correct namespaced method.

**Correct Fix:** change the selected-profile lookup to `self._phase49_3i34_profile_by_key(key)`. No schema, Product data, Store migration or Host behavior changed.

**Regression:** `test_selected_profile_loader_uses_installed_namespaced_lookup` installs the real 3I.34 wrapper on a minimal class and executes the selected-profile loader without Tk; the old call raises and the corrected namespaced binding succeeds.

**Verification:** targeted Phase49.3I.31–35 run `33067612565` PASS; final-head Single Active AI run `33067618639` PASS; Windows one-file run `33067618679` PASS on runtime `9637829a255a1d09800bc062c2f049cf5d92b585`, including full Phase49 regression, launcher composition, source URL guard, one-file build/self-verify, manifest/SHA and artifact upload.

**Release:** Catalog Center `8.9.3` / build `2026.08.27.5`; artifact `9644438652`; EXE SHA256 `fd525fad977f592dc62e68fc3a4310bba98c7ed9689c5101cbdc35589fef7bed`; artifact ZIP digest `sha256:216b62072fd95a0a4d292b28ce99605fd60f3e4d9622d06987d6fe5b434e6141`.

**Rollback anchor:** `backup/pre-err49-060-profile-matrix-bind-fix-20260827` → `6f9334705c74a65d47473580944d79d61d501293`.

**Prevention:** nested UI helper methods must be called through the exact namespaced attribute actually installed on the final wrapped class. Static presence tests are insufficient for wrapped callback binding; execute callback contracts on a minimal installed class.

### ERR-49-061 — Commerce lock protected ledger JSON but missed legacy plural Profile transport
**Date:** 2026-08-27
**Environment:** Phase49.3I.36/3I.37 Catalog Center regression gate.

**Symptom:** the finalized-Commerce regression showed `sales_profile_ledger_json` stayed protected while the mature legacy transport `sales_profiles_json` could still be overwritten to `[]` after the Commerce stage was locked. This matched the owner-visible risk that a later AI/Save path could make previously registered Profiles disappear.

**Root Cause:** the stage ownership mapper recognized fields beginning with `sales_profile_`, but the older transport is plural `sales_profiles_json`; that key did not match the prefix and therefore escaped the Commerce write lock.

**Failed condition:** do not weaken the lock regression or treat only the newest ledger field as authoritative persistence protection. Both mature transports remain part of the current synchronization path.

**Correct Fix:** classify both `sales_profile_` and `sales_profiles_` prefixes as Commerce-owned. The final `Database.update_product()` guard now blocks both transports while Stage 2 is finalized.

**Regression:** `test_stage_field_ownership_keeps_profile_and_slider_separate` asserts both transports map to Commerce, and `test_finalized_commerce_protects_registered_profile_ledger` proves both remain unchanged under the lock.

**Verification:** Phase49.3I.31–37 run `33074245603` PASS with 77 tests; Single Active AI run `33074245489` PASS; Windows Portable run `33074245604` PASS on runtime `8d5e58a839c89eedbe258d9236889834fc02d9a9`.

**Prevention:** write-scope/lock mappings must cover every mature alias/transport that can persist the same business object, not only the newest authoritative field name.

### ERR-49-062 — Rejected/blocked Direct Link identity was checked only after acquisition
**Date:** 2026-08-27
**Environment:** Catalog Center Direct Link import.

**Symptom/Risk:** a Product that was already blocked/rejected could still enter `extract_direct_link()` and reopen browser/HTTP/image acquisition. The later DB upsert guard could prevent the Product record from becoming active, but local images/files might already have been downloaded again.

**Root Cause:** terminal Product identity was enforced at the persistence boundary, not at the network/binary acquisition boundary.

**Correct Fix:** resolve source code + external ID, query the permanent crawl/Product tombstone with `terminal_identity_state()`, and return before `extract_direct_link()` for terminal states. Successful Direct Link acquisition records `collected` in the mature discovery ledger.

**Regression:** 3I.38 static execution-order regression asserts the terminal identity check occurs before the Direct Link extractor; reject/purge integration proves a rejected identity remains terminal.

**Verification:** Phase49.3I.31–38 run `33077213590` PASS with 84 tests; Single Active AI `33077239617` PASS; Windows Portable `33077239660` PASS on runtime `c904193a7f0af9aad80365834ec3f0b856e77dc9`.

**Prevention:** any permanent skip/block/reject decision must be evaluated before browser, HTTP, image or file acquisition—not only before DB persistence.

### ERR-49-063 — Category/site crawl repeatedly exposed the same fixed first discovery window
**Date:** 2026-08-27
**Environment:** Catalog Center category/site crawl.

**Symptom/Risk:** `category/site_crawl` used one discovery pass with a fixed `scroll_rounds=8`. Although `discovered_urls` correctly rejected already-known Product identities, re-running the same Listing could repeatedly rediscover the first visible set instead of moving deeper to new Products.

**Root Cause:** deduplication was durable but Listing traversal depth was not. The mature discoverer had no persisted continuation state.

**Correct Fix:** keep `discover_classic()` unchanged and add a separate `crawl_listing_state` cursor. Same-Listing runs progress 8 → 16 → 24 … up to 96 scroll rounds. Every discovered identity still passes through the existing `add_discovered()` ledger, and four consecutive deeper no-growth attempts stop the current run.

**Regression:** the 3I.38 tests prove 100 previously collected IDs are skipped while 101–200 become the next 100 pending items, and prove the continuation cursor advances across runs.

**Verification:** Phase49.3I.31–38 run `33077213590` PASS; Windows Portable `33077239660` PASS.

**Prevention:** keep Product identity dedupe and Listing traversal progress as separate durable concerns; never replace a healthy parser/downloader just to continue past previously seen results.


### ERR-49-064 — 3I.35 legacy material actions aborted ProductWorkspace before 3I.39/3I.40 UI
**Date:** 2026-08-29
**Environment:** owner foreground Local QA, Catalog Center 8.9.8 / build 2026.08.29.2, canonical checkout `D:\\projects\\3DPrintHub`.

**Symptom:** the owner opened a real Product Workspace and still saw the older Stage-2/SEO surface even though launcher verification printed every 3I.39/3I.40 feature marker. Foreground diagnostics then raised:
`TclError: cannot use geometry manager pack inside ...!labelframe which already has slaves managed by grid`.

**Root Cause:** `phase49_material_color_picker` had already replaced the mature material/color Listbox surface with a grid-managed checkbox picker. During the later 3I.35 wrapper, `build_material_actions()` still treated the obsolete `material_color_list` parent as an active pack-managed host and tried to mount another Frame with `pack`. ProductWorkspace construction stopped inside the 3I.35 constructor, so the already-created older widgets remained visible while 3I.39 Professional Commerce and 3I.40 Commerce Precision never reached their UI-build steps.

**Failed condition:** do not interpret launcher feature markers or the 8.9.8 title as proof that the final wrapped ProductWorkspace constructor completed. A callback exception after partial construction can leave an older surface visible.

**Correct Fix:** when the modern checkbox picker is installed (`_epic49_materials_box` exists), 3I.35 now skips mounting the obsolete Listbox action row entirely. The 3I.35 business methods/data remain intact, and 3I.39 remains the final visible Stage-2 authority.

**Regression:** `test_operator_ledger_skips_obsolete_listbox_actions_when_modern_picker_is_installed` installs the real 3I.35 wrapper on a minimal workspace and proves no `ttk.Frame` is created for the obsolete action row when the modern picker marker exists.

**Git hotfix:** source fix `aa37dcf916dfab71409738f7087a171daffe4a0a`; regression `9a3ebd43b22a50ac1447b90cae159dcffb1ed451`.

**Rollback anchor:** `backup/pre-err49-064-stage2-geometry-20260829` → `c62df9dd1bbfee4cfa915beed6f9523efaa4937f`.

**Verification status:** GitHub source/regression update complete. Owner Local ff-only pull + targeted tests + foreground ProductWorkspace retest are still required before this incident is marked fully verified. Production untouched.

**Prevention:** every additive wrapper must inspect whether the surface it is extending is still the active visible generation. Never mount legacy controls into a parent that a newer layer has already replaced; and do not use feature-marker prints as a substitute for successful final constructor completion.


### ERR-49-065 — AI filled SEO fields but stale readiness/UI still showed them as missing
**Date:** 2026-08-29
**Environment:** owner foreground Local QA after ERR-49-064, Catalog Center 8.9.8 / Phase49.3I.40.

**Symptom:** the seven-stage AI completed and persisted Persian/SEO fields, but the Product Workspace still showed red/missing SEO items and stale stage icons. The owner correctly observed that the Product appeared to need a post-AI refresh before publish readiness reflected the saved fields.

**Root Cause:** the 3I.39 completion worker queued a generic `reload()` and one lock refresh after the AI loop. Multiple mature wrappers keep cached readiness/help state; the older guided-wizard painter could repaint its cached `ready/missing` state after the final 3I.40 data-readiness renderer. Persisted SQLite values were therefore newer than some visible readiness widgets.

**Correct Fix:** add one explicit post-AI reconciliation boundary that rehydrates the Product row from SQLite, reloads the workspace, refreshes stage locks and the guided wizard, and deliberately leaves the final `_phase49_refresh_readiness` call as the last painter. Run the same reconciliation again after a short UI-settle delay. Apply this to both whole-product and single-stage repair completion paths.

**Scope:** no Provider/model/source semantics, no AI field ownership, no Commerce/Profile/Offer mutation, no auto-finalization, no migration/schema, no Host or Production change.

**Git hotfix:** source `b9eb9d74b0c0c0be49ca8d04a4333750e68e93f4`; regression `375961a1621c43f168b7c3fd76523c6d3c9c9a26`.

**Regression:** `test_post_ai_refresh_rehydrates_db_and_leaves_final_readiness_as_last_painter` verifies DB rehydration and that final readiness is the last UI painter after reload/lock/wizard refresh.

**Rollback anchor:** `backup/pre-err49-065-seo-post-ai-refresh-20260829` → `3edda5ffe98d8c37dd66e3e7fc0d6eab3ec6c554`.

**Verification status:** Owner Local pulled `c679c66d8c6554ff14e5705b7eb3aada24495990`; the 3I.39/3I.40 targeted set passed 12/12 and foreground 8.9.8 launched correctly. The visible bug nevertheless persisted. The repaint fix is retained, but it was insufficient because a deeper checker/stage-ownership mismatch remained; see ERR-49-066. Production untouched.

**Prevention:** after background AI writes, do not assume one generic reload synchronizes every wrapped readiness surface. Rehydrate from persisted state and define one final painter for the visible readiness contract; then verify the checker and fixer use the same stage/field semantics.


### ERR-49-066 — Readiness checker, stage ownership and AI repair disagreed
**Date:** 2026-08-29
**Environment:** owner foreground Local QA on `c679c66d8c6554ff14e5705b7eb3aada24495990`, Catalog Center 8.9.8 / Phase49.3I.40.

**Owner evidence:** Local fast-forward and 12 targeted tests passed, then the real Product 63 run proved the remaining defect. The first visible full-AI action still executed the older 3I.31 path and persisted title/content/SEO/image fields. The later 3I.39 readiness loop reported `7` data defects / `5` AI-fixable defects, scoped only Stage 4, accepted a fallback AvalAI response, then reported `0` defects fixed and stalled with the same `5` AI-fixable defects.

**Root Causes:**
1. `title_fa` was checked in both Quick and Content even though final field ownership assigns it to Quick.
2. image Alt was checked in Content even though final field ownership assigns it to Images.
3. the persisted Persian readiness checker rejected every Latin character, while the title/description AI path legitimately permits the true source identity (for example `Flexi Gecko`) beside Persian text.
4. non-empty but invalid keyword/tag/hashtag lists were reported by readiness but `_field_needs_fill()` treated them as complete because it only used blank-value repair logic.
5. the guided wizard painted/navigation-gated on `ready` (operator-finalized) instead of `data_ready` (actual data completeness), so Stage 1 could remain X/★ even with all required values present.
6. some visible mature AI buttons still resolved to the older 3I.31/3E execution path rather than the final 3I.39 checker/repair authority.

**Correct Fix:**
- one authoritative readiness owner per field: title → Quick, Alt → Images, SEO/content fields → Content;
- persisted title/description may contain only Latin tokens that are actual tokens of `source_title`; SEO title/description and SEO keyword/tag/hashtag lists remain Persian-only;
- `_field_needs_fill()` now uses the same semantic checks as readiness, including non-empty invalid lists;
- guided-wizard red stars, Next gating and stage icons use `data_ready/missing_data` when available; operator `ثبت` remains a separate finalization lock;
- final 3I.39 installation rebinds mature full-AI/link/current-stage entry points to the same seven-stage repair engine.

**Touched surfaces:** `phase49_readiness_wizard.py`, `phase49_3c_persian_content.py`, `phase49_3b_guided_wizard.py`, `phase49_3i37_seven_stage_ai.py`, `phase49_3i39_completion_loop.py`, plus focused regressions.

**Must not touch:** Product Offer/Profile/pricing ownership, crawler/parser/download, source URL guard, Provider secrets/configuration, image binaries, Django schema/migrations, Host and Production.

**Git changes:**
- checker/source-identity alignment `3b4ad0c8741f794ee5c338e5ddba8971bf9c3487`,
- single field/stage ownership `2fff3f7edfecb2d6a0acc6c3d52c14817b177e82`,
- Persian defect ownership `046191ac562ecce878dfab263f4f6255d5f12bcf`,
- data-ready guided wizard `11dfefdbb02a6281c1b6a6721cbf254785e2e216`,
- checker/fixer agreement `39fcd2f9e335a57d76079f6f18ebaad3ac406f97`,
- final AI entrypoint authority `b9ef5f1f6d887520c1613f09cbcf947fc1058e12`,
- regressions `5a14318e52244fd0b9de8de15daafe03e204c5fb`, `b5f1a9d50435c04fc382e4783355f23e64987823`, `7c047c834163235455e24a58eb43c134b4ccecc0`, `8bb6e1f7b30039f709b627d3a5aaa7691ec004c3`, `7874dd2d63a8a8e51bd5d9f72668332e9d7c7861`.

**Rollback anchor:** `backup/pre-err49-066-readiness-checker-alignment-20260829` → `c679c66d8c6554ff14e5705b7eb3aada24495990`.

**Verification status:** GitHub source/regressions updated. No GitHub Actions run is attached yet to the current code head; owner Local targeted regression + foreground Product 63 retest is required before acceptance. Production untouched.

**Prevention:** a readiness defect must map to exactly one owning Stage and to at least one executable repair path when labeled AI-fixable. UI completion indicators must distinguish persisted data completeness from operator finalization.


### ERR-49-067 — Locked-stage regression fixture violated the new Persian SEO contract
**Date:** 2026-08-29
**Environment:** owner Local ERR-49-066 focused gate on `9f3b765e28f9b9adda1e7713dbc48c1255a52c1c`.

**Symptom:** compile passed, then the 43-test focused suite stopped with exactly one error in `test_locked_quick_and_content_are_not_rewritten_by_orchestrator`. The exception occurred before the lock assertion path:
`RuntimeError: خروجی AI برای seo_description_fa باید SEO فارسی باشد و متن لاتین نداشته باشد.`

**Root Cause:** ERR-49-066 intentionally strengthened the production SEO contract so `seo_title_fa` and `seo_description_fa` cannot contain Latin text. The older regression fixture still mocked its generated SEO description as `توضیح فارسی AI درباره ...`. The literal Latin token `AI` made the mock payload invalid, so validation correctly rejected it before the test could reach the behavior it was actually intended to verify: locked Quick/Content stages are not rewritten.

**Correct Fix:** keep the stricter runtime contract unchanged and repair only the stale test fixture. Replace the mock Latin `AI` wording with fully Persian generated-content placeholders. This preserves the purpose of the regression and avoids weakening real SEO validation merely to satisfy a stale fixture.

**Git:** test-fixture correction `38cb415bc12d7ec08943809fd14f3478b3ddac1b`.

**Rollback anchor:** `backup/pre-err49-067-seven-stage-test-fixture-20260829` → `9f3b765e28f9b9adda1e7713dbc48c1255a52c1c`.

**Verification status:** owner Local evidence before the correction: repository/branch/head verified, Catalog SQLite backup created with SHA256 `AE475E39040B8BF8F7BEF7B13D3176F2B83BBA956E2121D53CC2F5CC087F185F`, compile PASS, 43 focused tests ran with 1 deterministic fixture error, foreground launch correctly did not run. Owner must ff-only pull the corrected head and rerun the same focused gate; do not rerun the failed head unchanged. Production untouched.

**Superseded detail:** the fixture-only correction itself remains valid, but the interim assumption that SEO title/description must reject every Latin token was too strict for real product identity. Owner runtime evidence immediately after this gate showed legitimate source identity such as `Flexi Gecko` being rejected. ERR-49-068 replaces that rule with: Persian SEO may preserve exact Latin tokens from `source_title`; unrelated Latin remains invalid.

**Prevention:** regression fixtures that feed production validators must themselves satisfy the current production contract unless the test explicitly verifies rejection. A lock/immutability test must use a valid AI payload so validation does not mask the behavior under test.


### ERR-49-068 — Windows stage confirmation deadlock + stale Tk callbacks + AI fallback identity mismatch
**Date:** 2026-08-29
**Environment:** owner foreground Windows QA on exact Local head `0191a07f980d3cf5ba48ed1379a1c9da98c39e1b`, Catalog Center 8.9.8 / build 2026.08.29.2 / Product 63.

**Owner evidence:** the corrected ERR-49-067 gate passed the previously failing test and then all 43 focused tests. The canonical source launched successfully. In the real Product Workspace, Stage 1 fields could be visibly complete or manually edited but the Stage stayed unconfirmed/red, the expected bottom confirmation control was not available in the visible workflow, and the operator could not naturally advance. The same runtime trace also showed:
- initial readiness `6` data defects / `4` AI-fixable,
- OpenRouter returned no output text on repeated attempts,
- AvalAI returned structured output but legitimate source identity in SEO was rejected, then one request timed out,
- an OpenRouter-shaped key/model was later attempted under the OpenAI fallback and received HTTP 401,
- the failure UI then raised `cannot access free variable 'exc' where it is not associated with a value in enclosing scope`,
- a later explicit Product save persisted many fields successfully, proving the database write path itself was alive.

**Historical comparison:** the original 3B guided wizard commit `eb865e78c70b862f51e6918dee074c8bb9c0536f` had a persistent footer Next action and visible AI helper. 3I.36 commit `8d6e9ca1bee40da3ffbd57ec328ef77de451c781` introduced separate stage finalization/locking and moved `ثبت` into a seven-row rail panel. The mature 3B Next path still evaluated readiness before its later `save(silent=True)`; once readiness depended on persisted stage data/finalization, manual widget edits could never pass the pre-save gate. In current layout the rail finalization panel was not a reliable visible operator control, producing a practical deadlock.

**Root Causes:**
1. Manual stage progression evaluated persisted readiness before persisting current UI values.
2. Stage finalization existed only in the separate 3I.36 rail panel; the fixed footer no longer provided the old obvious confirm/advance workflow.
3. Older Tk Buttons captured bound callback objects when they were created. Later 3I.39 class alias reassignment did not change those already-created widget commands; the rebind scan covered only Content, not the whole Workspace.
4. SEO validation rejected every Latin token instead of allowing the exact real source identity tokens already present in `source_title`.
5. fallback candidate construction could reuse a key/model belonging to another Provider. The observed OpenAI attempt used an OpenRouter-shaped key and an OpenRouter/Nvidia model.
6. a deferred lambda closed over `exc` from an `except` block; Python clears that exception binding after the block, causing the secondary UI error.

**Correct Fix:**
- restore a persistent visible footer action `✅ تأیید و مرحله بعد →` that calls the 3I.36 stage-specific persist/finalize method first and advances only after success;
- add adjacent visible `✨ پرکردن ناقص‌ها با AI` and `✏ اصلاح مرحله` actions;
- wrap the mature Wizard refresh so later refreshes cannot silently replace the fixed confirm command/text with the old read-before-save Next behavior;
- rebind actual already-created legacy AI buttons across the whole Workspace to the final 3I.39 engine rather than relying only on class aliases;
- allow exact Latin tokens from `source_title` in Persian title/description/SEO fields while continuing to reject unrelated Latin; keyword/tag/hashtag lists remain Persian editorial text;
- skip positively identifiable cross-provider keys and require fallback models to be saved for that exact Provider rather than inheriting the primary model;
- freeze the redacted exception text before scheduling the deferred footer callback.

**Git changes:**
- source-aware SEO readiness `7e4fbd198af0252bb83f613a984e1bf675237158`,
- source-aware AI SEO validator/repair `e0e08c668acbed3cbb084b82728994ee3e22299d`,
- visible footer confirm/AI/edit + deferred exception fix `6ece94c2c8a9431517ee08c0ffd131863e844d0c`,
- actual legacy Tk button rebind `d0514357907a96c96edc4151cc845dd08f2a1bfc`,
- footer authority retained after Wizard refresh `d461ab981b7ce490fb24c68ac8ea92c39a8046fa`,
- cross-provider key guard `0856868ea057b2cc9f0081ceeef723df4fd95702`,
- provider-specific fallback model guard `c1746545f0fb8c591f01591c91487d9c721bbcc6`,
- regressions `8d31f0dd011028c407eb609e3a58b5e03e6430ce`, `21913aa409757e1b3a9b41136d434fc498801dc0`, `ef6b2f033cd4d0aac359df0497bd8e593ed9d2bc`, `3822d407438b21a1bccd9484805fe937bf789b51`, `e184e629d3ac55a62c1f501d1ab684bc8c212701`, `dbe10616c691292e4e74358a08a9de2d43fdf333`, `4d6426f8f2a4ea01643bb763cf00a2dae3947e3f`.

**Rollback anchor:** `backup/pre-err49-068-windows-stage-confirm-20260829` → `0191a07f980d3cf5ba48ed1379a1c9da98c39e1b`.

**Touched surfaces:** Windows Catalog Center stage footer/navigation, 3I.39 AI button routing, Persian/source-identity readiness and repair validation, fallback candidate safety, focused tests and documentation.

**Must not touch:** Stage-2 Offer/Profile/pricing ownership, crawler/parser/download identity, Product media binaries, Django schema/migrations, Production Host, secure key values themselves.

**Verification status:** GitHub hotfix/regressions are committed. The last owner Local runtime at `0191a07...` passed 43 focused tests but predates this ERR-49-068 delta. Current hotfix requires a new Local pull, compile/regression gate and foreground Product 63 QA. Production untouched.

**Prevention:** a visible Windows workflow must have an executable persist → validate → confirm → advance path in the same viewport; do not make progress depend on an off-screen/secondary control. Tk widget commands created before later wrappers must be explicitly rebound at the final visible composition boundary. Provider fallbacks must keep key and model identities provider-specific.


### ERR-49-069 — late Wizard repaint, incomplete stage ownership UI and AvalAI fallback after 60/60 Local PASS
**Date:** 2026-08-29
**Environment:** owner foreground Windows QA on exact Local head `3f43260db669b458a682f594b5d50eb5221b9ef3`, Catalog Center 8.9.8 / build 2026.08.29.2.

**Owner evidence:** the ERR-49-068 Local gate verified the canonical checkout, created backup `D:\projects\3dprinthub-backups\err49-068-20260829-174512\catalog-before-err49-068-qa.sqlite3` with SHA256 `5A6DB948ADACA81014DEDFA7FF117A0C4AF26364936575ACB15D21D632D4C321`, passed compile and 60/60 focused tests, then launched the exact 8.9.8 source. Real Product 63/295 QA still showed:
- the visible footer reverted to the old `مرحله بعد برای انتشار →` action after final composition,
- Stage 1 could be data-complete yet stay practically unconfirmed/not advance,
- Stage-1-owned Product type/dimensions/use-case controls were not all visible in Stage 1,
- Stage-5-owned source/license/technical controls were split across older Stage 2/7 surfaces,
- Stage-specific AI reported global defects from unrelated Stages, so a completed Stage 1 run could still claim 4 AI-fixable defects remained,
- Product 63 and Product 295 AI jobs overlapped,
- despite OpenRouter being the saved active Provider, resilient fallback still invoked AvalAI,
- OpenRouter primary model was intermittently 404/403/no-text but also produced valid 3–5k-token responses, so the correct policy is same-Provider fallback rather than changing Provider automatically.

**Root Causes:**
1. `phase49_3i26_operator_completion` scheduled an `after_idle` callback that captured the older `_phase49_3b_refresh_wizard` before 3I.39 finished installing. That late callback could repaint the footer after 3I.39 had configured it.
2. The old 3B Next handler still had a read-before-save fallback path. Rebinding the visible Button alone was therefore insufficient.
3. Canonical field ownership and visible stage composition had drifted: Quick owns `product_type/dimensions/use_case_class`, but those controls lived in the older Commerce form; Specs owns source/license/technical fields, but some controls remained elsewhere.
4. `persist_stage_from_ui()` did not persist every field declared/visible for Quick and Specs.
5. `repair_until_stable()` used global `ai_fixable_count` for stage-scoped completion, causing false retry/stall/incomplete reporting from defects outside the requested Stage.
6. AI busy state was per Workspace, allowing concurrent Product AI jobs in the same process.
7. 3I.35 resilience still treated AvalAI/Google/OpenAI as Product-AI fallback candidates even when the owner explicitly selected OpenRouter.

**Correct Fix:**
- make the base guided refresh itself call the final 3I.39 footer-sync hook, so even already-captured old callbacks finish by restoring `✅ تأیید و مرحله بعد →`;
- make legacy `_phase49_3b_go_next` delegate to final stage confirmation and, for any legacy-only fallback, persist before readiness evaluation;
- route the old title-only button through final Stage-1 AI when 3I.39 exists and freeze legacy exception text before deferred Tk callbacks;
- restore an additive Stage-1 identity panel with Product type, dimensions and use-case/class; persist all Quick-owned fields both in stage-specific finalization and normal Workspace Save;
- restore an additive Stage-5 panel for source/designer, commercial license, Persian technical summary and technical-features JSON; persist those fields before finalization and keep compatibility editors synchronized;
- make repair counts, terminal messages and 3I.40 progress scope-aware for single-stage AI while retaining global truth for whole-product AI;
- add one process/app-level Product-AI runtime guard so another Product Workspace cannot start a second Product AI job until the first finishes/cancels;
- make Product AI **OpenRouter-only**: exact saved OpenRouter model is Primary; optional fallback is only `openrouter/free` with the same OpenRouter key. AvalAI/Google/OpenAI are not Product-AI fallbacks. No model is guessed or silently changed.

**Git changes:** source changes begin at `3ea7033bfe46d892d72d96eb47cbe3e7c02b63d8` and currently extend through `136011971dea907ac777b3e66190dd27982a0c38`; focused regression updates are included in the same branch history.

**Rollback anchor:** `backup/pre-err49-069-stage-contract-openrouter-only-20260829` → `3f43260db669b458a682f594b5d50eb5221b9ef3`.

**Touched surfaces:** Windows Catalog stage footer/navigation, Stage 1 and Stage 5 operator controls/persistence, stage-scoped AI completion accounting, Product-AI concurrency guard, Product-AI Provider resilience, focused tests/documentation.

**Must not touch:** Stage-2 Offer/Profile pricing authority, crawler/parser/acquisition identity, Product media binaries, secure key values, Django schema/migrations, Host or Production.

**Verification status:** owner Local evidence on the rollback head is 60/60 PASS and foreground failure reproduced. ERR-49-069 source/tests are committed on GitHub but **have not yet been pulled/tested on the owner Windows checkout**. Production remains untouched.

**Prevention:** final visible composition must be tested against deferred callbacks, not only class method aliases. Every Stage must have a single ownership table that matches visible controls, stage-specific persistence and readiness. Stage-scoped AI must judge only its Scope. Product-AI Provider policy is explicit and must not silently cross providers.



### ERR-49-070 — clean Stage-5 schema/panel gap exposed by owner Local gate
**Date:** 2026-08-29

Owner Local on `382a34fa6e876dc7098c8152c98c7cb076d508e8` passed compile and the 4 OpenRouter-only tests, then the 67-test Windows contract stopped before launch with:
- `sqlite3.OperationalError: no such column: technical_summary_fa` on a clean temporary Catalog DB;
- missing Stage-5 visible contract text. Source review confirmed `add_specs_contract_panel` and `refresh_specs_contract` were referenced/assigned but not implemented.

Root cause:
1. `technical_summary_fa` became Stage-5 authority without being added to the canonical clean Catalog schema.
2. ERR-49-069 wired Stage-5 builder names without their function bodies.
3. Stage-specific finalization needed to translate the visible Persian license label to the stored license code.

Fix:
- add `technical_summary_fa` to Catalog self-schema;
- implement `منبع و مجوز کامل` in `specs_tab` with source/designer, Persian license selector, technical summary, and technical-features JSON;
- hydrate those controls from SQLite;
- persist the Persian license selector through `LICENSE_LABEL_TO_CODE`;
- extend regressions for clean schema and builder presence.

Git: `0da7ffead4401a6080226de1dbfc229176973af9`, `b84c33605fd22b32a3602707b84367f1ad431b04`, `db5948c23f8a7b55898e9aa42f4b4b6e587caf67`, `d0ddbc61820bca2b0222f1773de7cafd0c26cafa`, `1b2ed24dd67729855dda3714700f570f28c5619f`.

Rollback: `backup/pre-err49-070-stage5-schema-panel-20260829` -> `382a34fa6e876dc7098c8152c98c7cb076d508e8`.

Verification: GitHub updated; owner Local rerun pending. Production untouched.

Prevention: a new Stage-owned field must land together in clean schema, upgrade path, visible control, stage persistence and regression coverage.


### ERR-49-071 — 67/67 PASS but Stage confirmation UX still broken and false missing count exploded
**Executable checkpoint:** `6085ea70d1075c5a1abaca4b4b2efdebe1254829`. Stage-2 confirmation persists visible Product type/dimensions before locking. No current-head Actions run is attached; owner Local verification remains pending.

**Date:** 2026-08-29
**Environment:** owner foreground Windows QA on exact Local head `d4da99744659d06ebe5c04fd69532cd0e03db3e8`, Catalog Center 8.9.8 / build 2026.08.29.2.

**Owner evidence:** repository/branch/head verification PASS; fresh Catalog backup `D:\projects\3dprinthub-backups\err49-070-20260829-185545\catalog-before-err49-070-qa.sqlite3` with SHA256 `C1538C91C9F9E2173E7CA4E28B3F60DFCC1E38449A276F96845BC065CE689033`; compile PASS; exact two ERR-49-070 regressions PASS; OpenRouter-only 4/4 PASS; full Windows stage contract 67/67 PASS; foreground launch PASS. Visual QA nevertheless failed.

Observed UI/runtime:
- Stage 1 title and category were visibly filled but the rail still showed a red X and did not provide the simple explicit confirmation path the operator expects.
- ERR-49-069 had inserted `نوع محصول / ابعاد / کاربری` into Stage 1 even though those controls historically belong to the commerce/order surface; the owner explicitly rejected this relocation.
- explicit category `سایر محصولات` maps to `external-other`, but readiness treated that exact selected category as missing.
- every unlocked Stage appended `تأیید نهایی اپراتور (ثبت مرحله)` into its generic missing list; older/base readiness UI then counted pending confirmations as product-data defects, inflating the visible missing count to dozens.
- the visual rail used data completeness as a green check in some layers while the requested contract is: complete data may be pending, but the green check appears only after explicit `ثبت و تأیید`.
- the visible legacy Next button continued to be repainted by older layers, so rebinding that same widget remained fragile.
- while Product 63 Product-AI was still running, the visible title-only action on Product 286 started a second direct OpenRouter request. The title-only Tk callback had been created before the final runtime guard and was not included in the actual-widget rebind sweep.

**Root Cause:**
1. ERR-49-066 changed guided progress from confirmed `ready` to raw `data_ready`, which made visual completion semantics diverge from the operator's explicit approval workflow.
2. ERR-49-069 incorrectly moved Product type/dimensions/use-case into Stage 1 instead of preserving the historical visible stage layout.
3. 3I.36 and 3I.39 mixed operator-finalization markers into `state["missing"]`, so a confirmation workflow was reported as missing Product data.
4. Stage-1 category validation treated `external-other` as a placeholder even when `سایر محصولات` was a deliberate operator selection.
5. The final footer tried to mutate the legacy Next widget instead of owning an independent confirmation widget, allowing late callbacks to repaint it.
6. The title-only button retained a direct legacy callback and bypassed the app-level Product-AI runtime guard.

**Correct Fix — targeted rollback of the bad UX, not a broad source rollback:**
- restore Stage 1 to the historical visible responsibility: Persian title + site category; remove mounting of the added type/dimensions/use-case panel;
- keep Product type/dimensions/use-case in the existing Stage-2 commerce surface;
- stop mounting the added Stage-5 panel from ERR-49-070; retain the historical source/license surface and keep the additive DB column harmless;
- treat any explicit non-empty category, including `external-other / سایر محصولات`, as a valid Stage-1 category;
- separate real `missing_data` from `pending_finalization`; pending confirmation must never inflate the missing-data count;
- green `✅` means the Stage is data-complete **and explicitly confirmed**; data-complete but unconfirmed is `◌`;
- hide the repaint-prone legacy Next widget and create an independent permanent bottom action `✅ ثبت و تأیید مرحله →`; clicking it persists the current Stage, validates, writes the Stage lock, refreshes the rail, then advances;
- keep `✨ پرکردن ناقص‌ها با AI` and `✏ اصلاح مرحله` adjacent to the new confirmation action;
- rebind the actual visible `ترجمه فقط عنوان فارسی` Tk button to the same final Stage-1 AI runner so the app-level one-Product-AI-at-a-time guard and OpenRouter-only policy apply.

**Git source/test sequence:** starts at `a6f4d9d34d9a3963f34da7fe62fd206f0cd3364c` and currently extends through `950824d4104a7c0585ce417e9e57a498d5e2f4cf` before documentation commits.

**Rollback anchor:** `backup/pre-err49-071-stage-confirm-rollback-20260829` → `d4da99744659d06ebe5c04fd69532cd0e03db3e8`.

**Touched surfaces:** Windows guided Stage rail, Stage-1 readiness/category rule, stage ownership map/persistence, bottom confirmation controls, base/final readiness summaries, actual-widget AI callback rebinding, focused regressions and documentation.

**Must not touch:** Stage-2 Offer/Profile/pricing implementation itself, OpenRouter-only Provider policy, crawler/parser/acquisition, Product media binaries, secure key values, Django schema/migrations, Host or Production.

**Verification status:** owner proved the pre-fix head had 67/67 automated PASS but failed visual acceptance. ERR-49-071 code/regressions are on GitHub; new Local pull/test/foreground acceptance is mandatory. Production untouched.

**Prevention:** a visual acceptance gate must test the exact operator meaning of icons/actions, not just data persistence. A green Stage check is an explicit business-state transition and must not be inferred from field population. Pending approval and missing data are separate domains. Final-composition controls that must survive old callbacks should own independent widgets rather than repeatedly mutating legacy widgets.


### ERR-49-072 — new Stage-2 regression fixture used an incomplete clean Catalog schema
**Date:** 2026-08-29
**Environment:** owner Local Windows, exact branch/head `34c65bc9e39d851b4fd3f7e0d2d4ec9627aed5b9`, ERR-49-071 gate.

**Owner evidence:** canonical repo/branch/head PASS; fresh real Catalog SQLite backup created at `D:\projects\3dprinthub-backups\err49-071-20260829-193034\catalog-before-err49-071-qa.sqlite3` with SHA256 `0FA06AF7884F005A8820A420DBDC6C42B883E836A554F9C315E1D559854362F0`; changed-source compile PASS. The exact 7-test ERR-49-071 set stopped on one deterministic error before OpenRouter/full-suite/foreground launch:
`sqlite3.OperationalError: no such column: price_min`
inside `test_commerce_stage_persists_visible_product_type_and_dimensions`.

**Root Cause:** the new test reused the minimal `Database` bootstrap plus Profile/Ledger schema only. That fixture did not initialize the two real ProductWorkspace commerce schema layers:
- `epic49_desktop_schema.ensure_epic49_desktop_schema()` owns `price_min / price_max`;
- `phase49_3f_workspace.ensure_schema()` owns `pricing_strategy`.
The real ProductWorkspace initializes those schemas before Stage-2 editing, so this was a regression-fixture composition error, not evidence that the owner's existing Catalog database lost commerce columns.

**Failed condition:** do not rerun the same ERR-49-071 command on `34c65bc...`; its fixture is known incomplete.

**Correct Fix:** make the Stage-finalization test helper initialize the same Epic49 desktop + 3F pricing schemas as real ProductWorkspace construction before Profile/Ledger schemas. No runtime application source, Product data, Django schema/migration, Host or Production behavior is changed.

**Source/test fix:** `1307f4c438de184a930041d365976c2ce018bff8`.

**Rollback:** `backup/pre-err49-072-commerce-test-schema-20260829` → `34c65bc9e39d851b4fd3f7e0d2d4ec9627aed5b9`.

**Verification status:** GitHub updated; no current-head GitHub Actions run is attached. Owner must ff-only pull the new docs-final head, rerun the changed exact regression gate, then OpenRouter/full Windows suite, and foreground launch only if all pass. Production untouched.

**Prevention:** any clean temporary Catalog DB test that exercises a mature Workspace layer must initialize the same schema composition that the runtime initializes; do not assume the minimal `Database._init()` contains every additive Epic49/3F column.


### ERR-49-073 — image Stage confirms, then downstream Content/Source makes Metadata look stale while lock blocks refresh
**Date:** 2026-08-29
**Environment:** owner Windows foreground QA on exact `6d5897ecefc427c940c690daabc311f85cc6e044`, Catalog Center 8.9.8 / build 2026.08.29.2.

**Owner verification before defect:** exact ERR-49-071/072 regressions 7/7 PASS, OpenRouter-only 4/4 PASS, full Windows stage suite 71/71 PASS, foreground launch PASS. Stage 1/Content/Source/Slider confirmation worked. Owner intentionally left Stage-2 price/profile incomplete.

**Observed image defect:** Stage 3 could be finalized, but after later Content/SEO and Source/License stages changed, the image task surface reported `Metadata تصویر 1/2 • بروزرسانی Metadata`. The runtime repeatedly logged `stage_locked_write_blocked` around successful `images seo_finalize` events. Manual Metadata editor could also attempt a save against the already-confirmed image Stage.

**Root Cause:** image SEO signature intentionally includes later Product SEO/source facts. After those later stages change, deterministic image files are regenerated with the new facts, but `finalize_selected_images()` persisted its derived `image_metadata_json / image_alt_texts_json / selected_images_json / primary_image_url` through the normal guarded Product update. Because Images was already locked, the lock guard discarded those derived DB updates. Files were rebuilt, but the persisted signature stayed old, so the UI continuously reported stale Metadata. This is not a missing image-selection problem and not an AI-provider problem.

**Correct Fix:**
- add a strict derived-image persistence boundary that may use the existing raw DB updater only for the four finalizer-owned image fields;
- keep Stage lock protection for arbitrary operator/AI edits;
- when first confirming Images, run deterministic image finalization before readiness/lock;
- when Images is already confirmed and the owner presses `ثبت و تأیید مرحله` again, rebuild current SEO/Metadata under the derived-state exception and keep the Stage confirmed;
- in the final manual Metadata editor, block manual override saves while Images is locked and instruct the operator to use `اصلاح مرحله` for real edits; for stale derived Metadata, use Confirm or `نهایی‌سازی فایل‌های SEO`.

**Git changes:** derived refresh `b3eab828db5b09d1ac3a94fad4abdaa511e3c208`; image-confirm refresh `a1776471c773be3cdb221070d9b8f543d6701986`; locked editor guard `a97cf94772bb4422e5aa68fa2bed171f5a830ccf`; locked-image refresh regression `10b4dcd65407754deacc9bed45276623971f4dd9`; image-confirm finalization regression `b807cf837af6b6f46ca16149fec1acc031f4f890`.

**Rollback:** `backup/pre-err49-073-image-confirm-metadata-refresh-20260829` → `6d5897ecefc427c940c690daabc311f85cc6e044`.

**Must not touch:** Stage-2 pricing/Profile/Offer logic, OpenRouter-only AI, image selection itself, crawler/acquisition, secure keys, Django schema/migrations, Host/Production.

**Verification status:** code/regressions on GitHub; owner Local rerun required. Production untouched.

**Prevention:** distinguish immutable operator choices from deterministic derived artifacts. A Stage lock may block editing the approved inputs, but must not prevent the system from refreshing derived fingerprints/files when downstream authoritative metadata changes.

### ERR-49-086 — eager Product/Crawl reads and missing pre-Qt acquisition parity made the new Qt surface slower/incomplete on real Catalog data
**Date:** 2026-09-01
**Environment:** Qt Catalog Center branch `agent/phase49-3i18-operator-bulk-ai-rebuild`.

**Owner evidence / symptom:**
- Product/Crawl screens were expected to become faster than the old UI but still loaded large result sets eagerly;
- Product Gallery/Table did not provide the requested 5×10 / 20-row progressive loading behavior;
- persistent Crawl inventory could render thousands of rows at once;
- the new Qt acquisition screen did not expose several working controls/methods present before the Qt visual rewrite.

**Root cause:**
1. `ProductTableModel.refresh()` and `ProductGalleryModel.refresh()` were backed by full Product result sets.
2. Qt list surfaces paid for heavy Product JSON/text columns that cards/tables did not need.
3. Crawl inventory used a large one-shot query and broad Product identity join.
4. acquisition modernization preserved Classic/Hybrid internals but did not restore the full operator-facing method/action parity from the mature pre-Qt UI.
5. Listing continuation filtering needed an indexed `discovered_from` boundary for large ledgers.

**Correct fix:**
- add Product count/page APIs with lightweight list columns;
- use Qt `canFetchMore/fetchMore`: Gallery 50, Table 20;
- page Crawl inventory at 100 rows and resolve Product identities only for the current page;
- add planner indexes for lifecycle/source/status/listing access;
- expose mature old acquisition methods through headless `AcquisitionCore/acquisition_runtime`, never through Tk calls;
- preserve operator-owned Product edits during Source Refresh and record `source_refresh` history;
- retain compatibility full-row Product APIs for mature non-Qt callers.

**Verification:** exact code `a659155da4a4a41e01e926b2ac1263a1756c24e6`; runs `33500317538`, `33500317554`, `33500317788` PASS. Dedicated Windows tests cover 50/20/100 paging, Saved HTML, exact legacy routing, Source Refresh preservation and existing mature acquisition regressions.

**Rollback:** `backup/pre-phase49-3i46-catalog-lazy-acquisition-parity-20260901` → pre-change code checkpoint `e093bf8897aea06480fb62c05aa015d819cebf12`.

**Prevention:** list/view surfaces must request bounded DTO-style database pages; do not emulate lazy loading after a full SQL read. Any presentation migration must inventory working operator capabilities in the previous accepted runtime and preserve them through headless Core boundaries.


## OPEN / SEPARATE ITEMS
### ERR-OPEN-001 — Local `/api/v1/catalog/sitemap/` returns 404
Outside current release gate. Public SEO sitemap is `/sitemap.xml`; verify internal route/client contract before adding duplicate endpoint.

### ERR-OPEN-002 — AI request cost may be unknown
Never invent cost; use provider response/verified lookup or mark unknown.

### ERR-OPEN-003 — Historical image-limit inconsistency
Canonical controlled hard maximum is 20. New acquisition defaults to 5.

### ERR-OPEN-004 — Historical Product Admin 500
Resolved and Production verified; do not treat as open without fresh evidence.

## WARNING DEBT
- CKEditor4 security/maintenance warning.
- `store.W026`: in-memory realtime is not a production multi-process solution; Redis/polling is separate debt.
- Pillow `Image.getdata()` deprecation.
- Google membership credential warning when intentionally unset in CI.
- Social preview enhancement: dedicated `twitter:title`, `twitter:description`, `twitter:image` and `og:image:alt` remain open; core meta/OG/canonical/schema/sitemap are present.

## ERR-50-038 — Isolated release worktree had no private .env
**Date:** 2026-10-08
**Observed:** the first Django test attempt in the clean A2T release worktree stopped before tests because `DJANGO_SECRET_KEY` was absent.

**Root cause:** the selective release worktree intentionally does not copy the private project `.env`; non-debug settings fail closed without a secret.

**Resolution:** do not copy Production or primary-worktree secrets. Run isolated Local tests with `DJANGO_DEBUG=1`, which activates the repository's explicit unsafe-development-only key path. The same release was later verified on Production using the real protected environment.

**Prevention:** clean worktree tests must use documented CI/development-only environment values; never solve an isolated test secret error by copying Production secrets into another checkout.

## ERR-50-039 — Stale mobile Hero asset-version assertion in broad regression
**Date:** 2026-10-08
**Observed:** `test_mobile_caption_is_compact_and_description_is_hidden` expected Slicebox asset query version `50.8.0`, but the release tree contains `50.10.0`.

**Root cause:** stale test expectation. The exact untouched Production baseline `2b48a593...` reproduces the same failure before any A2T SEO delta.

**Resolution:** do not regress the accepted Hero to satisfy a stale literal asset-version test. A2T release acceptance used the current Slicebox contract suite and all SEO/schema-related tests; 55/55 current related tests pass.

**Prevention:** asset-cache version assertions must follow the owning Hero phase or test behavior rather than pin an obsolete literal version indefinitely. Prove suspected baseline failures against the exact pre-change commit before editing unrelated source.

## ERR-50-040 — PowerShell verification variable collided with built-in HOME
**Date:** 2026-10-08
**Observed:** one post-toggle verification script attempted to assign `$home`, which is case-insensitively the read-only PowerShell `$HOME` variable. The Home check in that command did not run, while the remaining checks completed.

**Resolution:** reran only the failed Home verification with a distinct `$homeResp` variable. Home returned HTTP 200, `index,follow` and apex canonical.

**Prevention:** Windows verification scripts must not reuse automatic/read-only PowerShell variable names. A failed verifier step is rerun only after changing the actual cause.


## ERR-50-041 — A2T read-only verifier context/quoting pitfalls
**Date:** 2026-10-08

**Observed:** two follow-up read-only verification commands failed without mutating Production: `git bundle verify` was first invoked while the shell was inside the backup directory rather than a Git repository, and one `manage.py shell -c` probe lost nested quotes through the Windows-to-Host command wrapper and raised `SyntaxError`.

**Root cause:** verifier execution context and multi-layer shell quoting, not application/runtime failure.

**Resolution:** rerun bundle verification from `/home/sfkilvrs/3dprinthub` while passing the absolute bundle path; it returned `SOURCE_CURRENT_BUNDLE=PASS`. Do not repeat the broken Django shell quoting form; public Home verification was used instead to confirm no `google-site-verification` meta is currently rendered, while the already-successful Host probe confirmed `allow_search_indexing=True`.

**Prevention:** Host verification commands that require repository context must `cd` to the repository explicitly. Avoid deeply nested quoted one-liners through the PowerShell→router→Bash chain; prefer repository scripts, simple single-purpose probes, or public read-only HTTP evidence.

## ERR-50-042 — Product snippets warning with variant-family AggregateOffer
Date: 2026-10-08
Environment: Search Console screenshot + read-only public pages + verified release code.
Symptoms: six Store Product names flagged with the critical Product-snippet warning "Either offers, review, or aggregateRating should be specified".
Read-only diagnosis: all six public Product URLs return 200 and currently contain a ProductGroup with 48–64 priced Product variants and positive IRR Offer prices. However ProductGroup also carried an AggregateOffer derived from catalog-profile min/max, using AggregateOffer for variants contrary to Google's current Product-variant guidance. Search Console's earlier Google-rendered document is not independently available; exact attribution of its warning to that redundant node remains unverified.
Corrective local change: leave actual Variant Product/Offer prices intact; remove AggregateOffer from the variant family; produce a standalone Product + direct Offer only for the explicitly fixed-price order mode with positive real price; produce review-only Product exclusively from approved real customer reviews; emit only BreadcrumbList for unknown-price/no-review products. Added fixed/variant/unknown/review tests.
Verification: 41/41 related Django tests PASS, py_compile, Django check, no migration drift, git diff --check PASS; known pre-existing warnings only. Production not yet mutated.
Prevention: never synthesize Google prices, discounts, shipping fees or rating values; do not use AggregateOffer to summarize product variants; verify raw Google-facing ProductGroup, priced hasVariant offers and fixed-mode schema before publication.

## ERR-50-043 — cPanel account quota blocked exact-SHA git fetch
Date: 2026-10-08
Environment: 3DPrintHub Production, dedicated authenticated project reverse tunnel.
Observed: `git fetch --no-tags origin refs/heads/release/phase50-a2t-google-indexing-20261008` aborted with `fatal: unable to write loose object file: Disk quota exceeded`, although underlying filesystem reported 509GB free, inode use 15%.
Root cause: cPanel account hard quota 2000MB; official `uapi StatsBar get_stats display=diskusage` reported 2040MB/2000MB (100%, maxed); `quota` command unavailable. Verified `pip cache info` documented 82.2MB regenerable cache.
Corrective condition: only `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python -m pip cache purge` executed; removed 442 HTTP/wheel cache files (82.2MB). cPanel recheck: 1961/2000MB (98%, not maxed). Product/source/media/DB/rollback backups were not deleted. Exact GitHub SHA fetch then succeeded.
Prevention: cPanel account quota is authoritative for source promotion, not filesystem `df`. Check `uapi StatsBar get_stats display=diskusage` before future deploy, reserve enough space for Git transfer and verified source+MySQL backup. Preserve owner data; request plan upgrade or approved retention cleanup if headroom is insufficient.

## ERR-50-044 — Deploy allowlist omitted historical documentation-only release commits
Date: 2026-10-08
Observed: Product snippet Host runner pre-mutation rejected `unexpected_delta:docs/DEPLOYMENT.md`.
Root cause: new runner compared actual Production HEAD `2b85a9c0` to newer release head, whose already approved docs-only commits also added `docs/DEPLOYMENT.md`, `docs/PATHS.md`, `docs/HOST_CONSTRAINTS.md` (42 added lines total). The first allowlist omitted these three inert documentation paths.
Resolution: reviewed exact target-vs-Production `git diff`; extended allowlist only for these three documented historical paths. No runtime file, migration, dependency, settings, environment or data permissions expanded.
Prevention: define allowlists from verified actual baseline-to-target delta, including any intervening docs-only commits; never loosen runtime surface acceptance generically. Do not retry failed runner until corrected code is committed/pushed.

### ERR-50-043 / ERR-50-044 closure — 2026-10-08
- Quota condition changed and reverified with cPanel StatsBar, not filesystem `df`; GitHub fetch exact `8e9f395b...` succeeded after regenerable `pip cache purge`.
- Verified old release documentation-only delta and expanded only those 3 paths in the allowlist; Bash syntax and exact diff-path checks PASS. Corrected runner was committed to GitHub before execution.
- Protected rollout on Production SHA `8e9f395b93f6a31802b951a71fcabbc8171985af` succeeded; pre-deploy source+MySQL backup checksum verified; Host clean; independent public 6/6 PASS.
- New prevention: check cPanel quota headroom before Git fetch or backup; do not delete customer/backups blindly. Check full Production-baseline-to-GitHub-target diff when constructing guarded allowlist.


### ERR-50-045 — Default public product price and Google variant Offer divergence (2026-10-09)
Environment: isolated Windows Google Product snippets release worktree; owner Search Console follow-up.
Symptoms: root Product URL did not preselect a real Variant; Product Schema used cached_unit_price but the customer HTML native selector used dynamic price_breakdown; Store ProductGroup could therefore advertise a stale value or an arbitrary initial option.
Root Cause: different default selection and pricing authority at the HTML/JSON-LD integration boundary. No Production defect attribution claimed without Google recrawl evidence.
Solution: select first positively priced/orderable material, sales/print profile and color by persisted sort orders, preserve explicit variant URL, and use one memoized live variant.price_breakdown per request for both HTML and Google Product/Offer. No invented ratings, zero prices, shipping or DB edits.
Local test notes: system Python lacked allauth, so the verified project venv is mandatory; its test suite defaults SECURE_SSL_REDIRECT=1, so run local tests with SECURE_SSL_REDIRECT=0. Inventory-less color fixtures must not be mistaken for orderable real spools.
Prevention: assert native selected option, visible default amount, Offer amount IRR conversion and existing checkout/variant orderability regressions together; no production deployment without cPanel quota and verified backup/rollback.


### ERR-50-046 — Default-Offer deploy quota parser failed closed (2026-10-09)
Symptoms: guarded deployment bootstrap fetched exact approved GitHub commit, then the new runner printed CPANEL_QUOTA_UNVERIFIED before attempting source/DB backup or touching Production Source.
Verified state: Host branch release/phase50-a2j-hero-20260915 and source HEAD 8e9f395b93f6a31802b951a71fcabbc8171985af unchanged/clean; read-only cPanel StatsBar still reports _count='1977', _max='2000' MB.
Root cause: accidental double-backslash escapes in the Python raw-string regex embedded in the new local Bash deploy runner; regex matched literal backslash-s instead of YAML leading spaces. Similar escaping affected the planned post-deploy default-price smoke regex.
Solution: replace numeric YAML and HTML capture patterns with explicit spaces and [0-9] character classes; run local parser/smoke syntax gates, commit/push the correction and never rerun the failed runner or mutate Host Source before the new exact GitHub SHA passes strict preflight.
Prevention: test embedded Bash heredoc Python against actual cPanel/YAML output shape and a real rendered Product HTML fixture, not only bash -n. Fail closed on unverified quota; no protected cleanup to free quota.

ERR-50-046 RESOLVED / PREVENTION VERIFIED 2026-10-09: offline selftest validates cPanel YAML parser accepted 1977/2000 with 22MB required, rejects insufficient/invalid, compiles embedded quota/DB/public smoke snippets; Bash -n PASS. New SHA 2b567c9485ec5b2950d2c2644eb8d19ab425fdea production rollout PASS with true cPanel quota gates and checksum-proven source+DB backup. First Google Offer parity six/six PASS; no further retries of prior broken runner.

### ERR-50-047 — Search Console still reports six invalid Product items on homepage (2026-10-09)
**Symptom:** after validated Store ProductGroup Offer releases REQ-50-039/040, owner ran Search Console inspection on `https://3dprinthub.ir/`, which detected six critical Product items even though each linked Store product detail carries real Variant Offers.
**Root cause:** `templates/website/partials/hero.html` wraps each curated Hero slide in `<li itemscope itemtype="https://schema.org/Product">` and labels name/image/description/url with itemprop, but homepage promotional tiles contain no Offer/Review/Rating. Google correctly parses these as six different incomplete Product microdata items independent of valid Store ProductGroup JSON-LD. Previous regression incorrectly required the Hero's invalid Product microdata.
**Solution:** make Hero product teaser slides plain semantic linked content (li/a/img/h3/p) with stable SEO titles, alt text and canonical product URLs; remove only the Product itemscope/itemtype/itemprop attributes. Preserve actual Product/Offer JSON-LD on individual Store pages. Update the obsolete Hero SEO regression to assert no Product microdata; add rendered six-slide SSR regression. Google documentation recommends Product rich-result schema on single-Product-focused pages rather than product listing/home pages.
**Prevention:** Google rich-result checks must include both the HOME HTML microdata parser and Store-detail JSON-LD. A six-of-six Store Offer smoke alone is insufficient. Release includes fresh scoped source+env/full DB rollback per ERR-49-213; Host quota 1994/2000 MB before deploy is unsafe without verified additional headroom.
**Status:** Local patch/test and guarded rollout in progress, NOT yet Search Console confirmed.

### ERR-50-048 — Post-Passenger-restart immediate homepage smoke read old markup (2026-10-09)
**Observed:** guarded REQ-50-041 GitHub-first Host fast-forward and protected scoped Source/Env/full MySQL backup completed, but the first automated HTTP fetch immediately after touching Passenger restart marker and waiting 4 seconds still received the previous six Product microdata scopes; the public smoke exited 1 on `homepage_incomplete_product_microdata`.
**Read-only recovery evidence:** Host checked clean at exact new SHA `c4cf19504081b8ccc9ed9cbeed392d44745a24ba`; tracked Hero template had no Product/itemprop fields; restart marker timestamp verified, Passenger WSGI workers still in startup period; a later independently fetched public root had zero Product scopes, all six Hero links, and all six Store detail ProductGroup entries. No source rollback/redeploy/re-publish or DB mutation was needed. Fresh backup of pre-change Hero, protected env and FULL MySQL gzip remained checksum-valid.
**Probable root cause:** short-lived stale response during Passenger worker propagation/restart, not an incorrect patched Hero template. This is an observation-based timing attribution, not proof of a specific LiteSpeed cache configuration.
**Prevention:** when the *post-deploy-only* public smoke fails after source/backups/fast-forward PASS, verify exact Host SHA, clean state, tracked template and Passenger state read-only; use a bounded fresh HTTP re-check after workers stabilize. Never blindly re-run deploy or overwrite clean exact SHA; improve future runners to wait for actual served-template readiness instead of assuming 4 seconds guarantees propagation.
**Resolution:** final independent public Home+six Store smoke PASS, checksum verification PASS; owner Google Live Test/Validate Fix still pending.

## ERR-50-049 — Thin indexed empty Store category pages + missing descriptive metadata (2026-10-09)
Observed read-only Production audit: 89 sitemap pages HTTP 200, 33 Category URLs, 26 with zero Product cards yet all in sitemap with index,follow. Twenty-five category meta description tags empty; 8 external categories share identical description copy. Forty-two pages lack OG preview image and Homepage lacks twitter:card. This is not a Search Console indexing failure claim; actual search impressions and CWV have not been measured.
Root cause: CategorySitemap.items used only active/index flags, not real public Product presence; Store Category robots flag didn't depend on actual Product inventory; Category template rendered empty description when database meta/description blank. Existing duplicate Category descriptions were output verbatim without distinguishing Category.name. Historical Product schema fixes were separate and remain valid.
Corrective Local change: unique bounded Category name-grounded meta/OG fallbacks, preserving explicitly saved SEO meta; real active/indexable Product check over current Category/direct active children to noindex empty pages while preserving navigation/HTTP 200; sitemap filters categories using the same public Product criteria and parent/child relationship. No DB writes or fake SEO claims.
Prevention: audit every live sitemap URL, assert no empty-indexed category and noindex/sitemap parity, regression that adding public Product restores inclusion and Product.robots_index=false removes it. Focused 29/29 and broad 62/62 PASS. Production not yet updated; cPanel 1996/2000 MB prevents guaranteed fresh rollback deployment. Later editorial/social image enhancement tracked in Phase50.A2U.

## ERR-50-050 — Misnamed historical Phase48 backup and stale cPanel usage cache (2026-10-09)
Owner authorized retention-aware deletion of old backups/extra images to free cPanel quota; active Product media/customer data, current full rollback and Git source are protected.
Read-only Host audit: backup root 501,992 KiB; five old media-before.tar.gz copies of exactly 46,832,890 bytes have identical SHA256 b4ce802ed8dfab5861056920be5cc2732a08cbec9f7fa7f5a77be6af25d9a136. Accepted media archive SHA e395e025... differs and must be retained. Five different MySQL historical database backup SHA values were all distinct, so deleting entire prepublish directories would lose valid unique DB restore points.
Safe correction: keep canonical 20260924-112026-a2z-628-final-prepublish/media-before.tar.gz, replace four exact duplicate media archive paths (20260923-225920, 20260923-230201, 20260924-104824 and 20260924-105351) with atomic hardlinks after verifying identical size, device, SHA and immutable permissions 0600. Retained paths and their original sha256sum manifests still verify, master link count 5, accepted archive untouched, all unique DB/source/environment backup artifacts retained. Backup physical size 501,992 → 319,036 KiB.
First attempt to purge historical cPanel .trash folder failed closed before deletion: file named database-before-phase48.sql.gz was not valid gzip. The file was actually plain UTF-8 MySQL dump text erroneously named .gz (header starts '-- MySQL dump'). Never blindly trust filename extension. Revised evidence-based check preserved latest Aug15 historical raw SQL and full valid Oct9 gzip; purged ONLY 2 separately dated >30-day-old Phase48 backups already in Trash, 20260815-121022 and 20260815-121125, exact expected three files each, while preserving 20260815-155617 and /home/sfkilvrs/.trash/3dprinthub. Trash 107,532 → 74,108 KiB. Initial wrong hardcoded file modification epoch threshold also failed closed; replaced with verified find -mtime +30 before the actual operation.
Post-cleanup cPanel StatsBar STILL reported 1996/2000MB, although actual physical backup/trash sizes fell significantly. Official cPanel docs note disk usage display may not reflect recent account changes. Deprecated cpapi2 DiskUsage clearcache attempt failed with 'setuids failed: Attempting to setuid as a normal user' (RUID 1178): no permission to refresh and do not retry same call. Independent bounded, fsynced 24MiB temporary write in actual account succeeded and file was verified/removed with trap. This is evidence of real transient write capacity, not a false claim that StatsBar refreshed.
Prevention: use cPanel stats + actual account write-reserve test when stale usage is evident; never disable or bypass exact GitHub/SHA/backup gates. Backup retention needs exact protected manifest, size+SHA+gzip validation and a rollback-preserving cleanup; never delete actively referenced Product media, private uploads, recent accepted backups, distinct historical DB backup copies or secrets. GitHub-first deploy cannot start without fresh verified MySQL backup and confirmed user-account write headroom.
## 2026-10-10 — A2V baseline mobile Hero test mismatch
- Symptom: legacy mobile Hero contract expects Slicebox version `50.8.0`, while unchanged Production-baseline template uses `50.10.0`.
- Classification: unrelated stale assertion on the exact A2V baseline; do not alter working Hero behavior as part of SEO release.
- Verification: A2V scoped SEO regression 39/39 and runner contract 4/4 pass; all other touched checks pass.
- Prevention: keep this test excluded from A2V acceptance unless its contract is separately reviewed and updated.
## 2026-10-10 — A2V Host public smoke transient HTTPS read timeout
- Symptom: deploy runner completed verified backup and fast-forward to `dc229de53db652ffe76464431c7271e5fbc25fae`, then its Host-originated concurrent public sitemap crawl raised Python `TimeoutError` on an unidentified URL; runner returned nonzero and did not claim deploy PASS.
- Root evidence: immediate read-only Host check proved exact SHA and clean worktree; Host curl of Home, Isfahan landing, robots and sitemap returned 200; independent same-script workstation crawl passed 64/64 sitemap URLs with all metadata/schema checks.
- Resolution/classification: deployment is independently PRODUCTION_VERIFIED for runtime/public content; retain the transient Host egress/read timeout as an operational warning, not a code/data failure. No rollback was needed; verified rollback remains retained.
- Prevention: future host-side crawler diagnostics should include the failing URL; keep independent external public crawl as a second verification path.

## ERR-50-051 — Legacy Product schema test expects unsupported AggregateOffer

## ERR-50-052 — A2W deploy allowlist omitted its own contract-test file
Date: 2026-10-10. Initial exact-SHA Host runner validation stopped at `unexpected_release_file:scripts/host/test_phase50_a2w_deploy_runner.py`. Fresh account StatsBar read 1795/2000 MB and the real 48 MiB reserve passed. No rollback directory, backup, merge, app file, database or runtime mutation was started. Root cause was a missing single path in the exact A2W allowlist. Corrective action: allow only this exact test file and assert it in the offline runner contract test; push a new exact SHA, recheck all gates from the unchanged Host baseline. Also, `/tmp` is noexec; execute the verified temporary runner as `bash /tmp/...`, not directly.
Resolution: exact allowlist correction was pushed at `5a1a6ea08abf6400661fbeb80dec03446500e158`; four runner contract tests and Bash syntax pass. Fresh rerun passed 48/32 MiB reserves, full rollback integrity, ff-only deployment and public new-page smoke; final Host is clean at successor SHA.

## ERR-50-053 — Raw Home Hero developer note repeated per slide
Date: 2026-10-10. Live `GET /` returned HTTP 200 but included the exact string `A home-page Hero is a visual navigation list` six times, one per slide in `#sb-slider`. The only matching source note was inside the Hero template's per-slide loop. This was visible text, not a Google structured-data validation report; changing the slide images made the same leaked text appear with each slide and amplified the symptom. The note was nonfunctional and did not affect the schema policy (Home remains a visual navigation list; Product/Offer structured data stays on Product detail pages).
Correction: removed only the developer note from the rendered partial; added a six-slide SSR regression requiring zero leaked marker/text and preserving slide links/images. Added exact-baseline GitHub-first deployment runner with strict file allowlist, current Host/GitHub SHA checks, quota reserves, MySQL identity/empty migration plan and integrity-checked source/env/full-DB rollback before promotion. Public smoke verified zero note occurrences and slide/image parity after Passenger restart.
Must not touch: product media data, gallery selection/deletion, screenshot capture, Home slide selection/order, Product detail schema, customer/order data or Google Search Console. Resolution: PRODUCTION_VERIFIED at `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8`; live HTTP 200, zero note, six slides/six images. Backup integrity PASS; no database change.

## ERR-50-054 — Isolated A2X Django test command missing test-only settings
Date: 2026-10-10. First focused test attempt exited before test discovery with `ImproperlyConfigured: DJANGO_SECRET_KEY must be configured in the environment.` This isolated worktree has no `.env` and production-mode settings fail closed by design.
Correct fix: run with process-scoped `DJANGO_DEBUG=1`, blank `DB_NAME` (to use the isolated Django test database), and `SECURE_SSL_REDIRECT=0` in the test process, using the verified project venv. Focused tests then passed 14/14. No production credential or DB was accessed.
Prevention: never copy a production secret into the worktree just to run tests.

## ERR-50-055 — A2Y deployment smoke expected plural rare-part title terms
Date: 2026-10-10. The first GitHub-first runner passed the dedicated tunnel, exact Host/GitHub lineage, cPanel quota, real 48/32 MiB reserves, MySQL identity/empty migration plan, verified source/env/full-DB backup and ff-only promotion from `06f37f75cf01c1de3ddfeb06aafe97536f69d5b8` to `be22597de43dde2ba42ffff2ade491f4e26790f9`. Post-restart smoke initially stopped at the rare-car title assertion because the canonical title says singular «قطعه» while the test expected «قطعات». It was a test expectation bug, not a public route failure; corrected smoke verified all eight routes. Successor `33b45d494def37db00cfed79d24b60f8e43fc81b` corrected the runner contract. A subsequent read-only inventory audit found figure products in `general`, so narrow successor `23c3c699fb277eb29f001b7ae50cf8abd02af05c` expanded only the figure-page filter; its guarded deployment and final all-eight-page public smoke passed, Host clean at exact SHA, rollback `/home/sfkilvrs/3dprinthub-deploy-backups/20261010-144531-phase50-a2w-service-seo`. Prevention: derive smoke assertions from rendered canonical SEO titles, audit real catalog category placement before asserting matching examples, and cover exact smoke vocabulary in offline runner tests.

## ERR-50-056 — Successor deploy gate incorrectly required runner self-modification
Date: 2026-10-10. The first deploy attempt for the owner-requested public equipment-disclosure removal stopped at `required_delta_missing:scripts/host/phase50_a2w_service_seo_deploy.sh`, before backup or Production mutation. The successor gate unconditionally required its own runner and contract test to change even when the source delta was an ordinary permitted template/content fix. Corrected the gate to require its contract test only when the runner itself changes, while preserving the runner/test pairing and all allowlist, baseline, exact GitHub SHA, backup, DB identity, no-migration, fast-forward and post-deploy smoke gates. Contract tests 6/6 and service regressions 22/22 passed. The subsequent deploy succeeded at exact SHA `f9d7968d0e157326bff3c060cfa67230432b91ac`; no source promotion occurred during the failed attempt.
# ERR-49-218 — Existing shared footer loses theme and empty feedback creates blank sections
- Symptom: Home appears to have a missing/white footer and shows a large customer-feedback empty state even when there are no reviews.
- Root cause: global light-theme CSS uses `!important` overrides on slate background/text utilities, overriding the existing dark footer; both feedback templates emitted empty-state sections.
- Correct fix: scope contrast styles to `.site-footer`; conditionally render each feedback section only when its records exist. Keep exactly one shared footer and real reviews before it.
- Verification: HomePageTests 10/10, runner contract 7/7, Django/migration/compile/Bash/diff checks PASS. Deployed at `dd1d679a9033146849283a7851dceaa6396fa695`; live public smoke PASS. Initial deploy attempt correctly failed closed before promotion due to missing two partials in the release allowlist; allowlist/test contract was fixed, then release passed.
- Prevention: never create a duplicate footer to address styling; test empty and non-empty review states and count the shared footer.
# ERR-49-219 — Social shortcuts duplicated in header and contact section
- Symptom: Instagram/WhatsApp appeared twice above the footer (header and Home contact cards), despite already being available in the footer.
- Correct behavior: remove only desktop/mobile header shortcuts; preserve Home contact cards and the existing shared footer links on every page.
- Verification: regression asserts no social URLs in the header and two Home links each (contact + footer); live public HTML and guarded smoke passed at runtime SHA `90011a529c74875faeebdefd583781645939cddb`.
## 2026-10-13 — Footer A/B misunderstanding and stale stylesheet cache
The original contact/map area A is the owner-designated footer; adding dark B duplicated the visual footer. Removed B, reused A across page shells, top-aligned map with branded links beneath it. Browser then exposed unversioned main.css cache (icons rendered at 538px); versioned CSS links corrected icons to 28px and map to 320px tall. Local 10/10 and runner 7/7, public smoke and browser verification passed at runtime 76f12e22c3ba62913ad0701abac986c9a7bbfb50. Prevention: follow the annotated owner layout and verify computed layout after publication.
## 2026-11-07 — Service Order #1 admin detail HTTP 500
**Observed:** dashboard lists service order #1, but `/admin/website/order/1/change/` returns HTTP 500.

**Production read-only reproduction:** order #1 exists with attachment records. `OrderAdmin.customer_summary` and `technical_preview` render; `OrderAdmin.media_gallery` fails when it checks `attachment.is_image`.

**Root cause:** `website.models.OrderAttachment.extension` uses `Path(...).suffix.lower()` without importing `Path`, causing `NameError` during admin page rendering.

**Fix:** import `Path` from `pathlib`; add focused extension/type regressions. No model fields, schema, or order/media data change. Local focused tests pass 2/2; Django check and no-migration check pass with existing warnings. Production deployment and live verification are pending; follow `docs/phases/PHASE50_ORDER_ADMIN_ATTACHMENT_500_20261107.md` and use its exact-baseline GitHub-first runner.
## 2026-11-07 — Order #1 uploaded reference images show Not Found
**Observed:** after the admin 500 was fixed, the order form loaded but four reference-photo previews were broken and direct `/media/orders/reference/...` links returned Not Found.

**Read-only Production verification:** order #1 has four `OrderReferencePhoto` images and one attachment; each file exists in its configured storage. Effective `MEDIA_ROOT` is `/home/sfkilvrs/3dprinthub/media`.

**Root cause:** Production's deliberately restricted public `/media/` route does not serve the `orders/` namespace. Admin gallery and thumbnail widgets incorrectly referenced `ImageField.url` as if these uploads were public files.

**Fix:** serve only validated image types through a login-protected route that authorizes the order owner or staff with `website.view_order`; update admin previews to use the protected URL. Keep public media allowlists unchanged. Local access tests 5/5 pass; production deployment and browser verification are pending. No data or file changes.

**Deployment probe correction:** the first Host promotion reached `505c3a46eaf03b31440152b15850620ee77541e6` and all four protected endpoints returned valid JPEGs. The runner then failed a gallery assertion because each card intentionally embeds one URL in both `href` and `img src`, yielding eight occurrences for four photos. Read-only Host rendering confirmed the cards and endpoints are correct. The follow-up changes the expected count to eight and validates the already-deployed runtime in its exact baseline; no rollback or data repair was needed.

**Browser verification follow-up:** after runtime `17d60f732797751e3ea09fa3e132e8682b9786e0` rendered the dedicated gallery through protected URLs, the order inline still showed legacy `/media/orders/...` links in the custom inline preview and Django's default clearable-file widget. Replace both with the authorized preview route, keeping upload/replace behavior available; add tests for the inline thumbnail and Current-file link. This narrow admin-only successor is Local-tested 6/6 and is not yet deployed.

**Resolution verified:** runtime `a8796c465e8139ee89e0f109350211e70bab1611` fixes the inline preview and current-file widget. Host runner verified 4/4 image responses, protected gallery/inline/widget rendering, empty migration plan and clean worktree. Authenticated browser confirmed four decoded images (720x1280) and zero `/media/orders/` references. Backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261107-155548-phase50-order-admin-media-preview`.

**Documentation-closeout runner guard:** an initial docs-only promotion stopped before backup or merge because `git show ... | grep -q` under `pipefail` treated grep's early pipe close as failure. No Host state changed. Replaced the pipe with `git grep` against the exact baseline; re-run the GitHub-first closeout runner.

## 2026-11-09 — Finance price-snapshot release stopped at Production draft-panel smoke
**Observed:** The guarded candidate `0368448385d7e49ba8200c2695b349772c51f323` passed exact Host/DB identity, one-draft-quote/zero-payment preflight, GitHub SHA allowlist, source + .env + full MySQL verified backup, fast-forward and additive migration `website.0025_quote_pricing_snapshot`. The read-only draft-order admin smoke then raised `TypeError: args or kwargs must be provided` in `website/order_finance_admin.py`. **The release did not reach Passenger restart or the PASS marker.** Verified backup: `/home/sfkilvrs/3dprinthub-deploy-backups/20261109-175502-order-finance-pricing-snapshot`.
**Cause:** A draft-only display branch used `format_html(static_html_without_arguments)`. Production's Django version rejects that call, whereas the earlier local regression tested only accepted quotes.
**Fix:** Render the constant message as an escaped interpolation using `format_html("<p><strong>{}</strong></p>", message)`. Add a regression covering an existing draft Quote and Order admin GET. Keep the already-applied additive migration; do not rerun it or modify real financial records. Use a new source/env/full-MySQL backed SHA-pinned forward-only hotfix runner, verify only the expected view/test/scripts/docs delta, and run the same draft-panel smoke **before Passenger restart**.
**Prevention:** All static `format_html` calls must receive a value or use a safe constant; test draft, sent, accepted and no-quote admin states against the Production Django contract. No production success claim until final version, UI check and public smoke succeed.

## 2026-11-09 — Money formatting test was locale-sensitive (time-basis suite)
**Observed:** One otherwise correct UI regression expected an English-format number literal (325,000) inside a Persian-localized quote HTML response; the format-dependent assertion failed while the numeric Quote model calculation and time scope labels passed.
**Root cause:** The project uses localized Django `intcomma` output, so hardcoding an ASCII thousands separator is not a stable contract.
**Correction:** Assert the raw `Quote.total_price == 325000` at the model boundary and independently assert that the quote detail renders the amount section and correct time-basis description; all tests pass. Do not change currency localization just to satisfy an English-format test.

## 2026-11-09 — Read-only in-process Host UI checks: transient User IDs and UTF-8 console text
**Observed:** Early ad-hoc RequestFactory audit built an unsaved Django User with no primary key; the site's customer context processor could not filter related records by that User and raised an exception, unrelated to live customer/admin behavior. Later, a literal Persian text assertion embedded in a Windows-to-Host shell command was mangled by the PowerShell transport encoding, causing a false negative despite Quote HTML status 200.
**Correct fix:** Use an in-memory test User with a synthetic non-null PK, without persisting or impersonating a real customer. Check stable HTML structural markers/attributes and numeric model state with ASCII-only remote command payloads; enable shell `set -e` so failed assertions do not get masked by later echo commands. The final production Admin Order #1 GET and private Quote GET both passed, quote draft panel visible, final price table absent, 0 receipts/ledger and unchanged 805000 Toman per-piece valuation. No application runtime defect or production financial mutation was caused by the ad-hoc probes.

## 2026-11-10 — Local Website PaymentAdmin action skips newly approved payments
**Symptom** old `mark_selected_paid` used a lazy queryset of awaiting receipts and recomputed skipped count after changing the same records to `paid`, spuriously emitting an Admin warning. In a RequestFactory test without messages middleware this raised `MessageFailure`. **Fix** materialize eligible IDs and skipped count BEFORE updating statuses; verify Store reconciliation suite and keep online gateway payments excluded.
## 2026-11-10 — Customer Quote wording compatibility
**Symptom** 1 previous time-basis regression expected substring `مبلغ نهایی` in customer Quote, while the new credit-note view relabeled it to `مبلغ پیش‌فاکتور اصلی`. **Fix** preserve `مبلغ نهایی پیش‌فاکتور اصلی`, show any subsequent credit note as a separate line and original frozen price unchanged. Re-run broad regression before deployment.

## 2026-11-10 — Known earlier commerce tests failing on UNMODIFIED e9a source
New RMA branch broad 189-case test run exposed: (1) old `store.test_phase39.Phase39CommerceTests.test_shipping_weight_rule` tries to insert Store ShippingMethod `code="post"` although seeded Store shipping already includes `post` (SQLite unique violation); (2) `test_variant_price_includes_color_bom_assembly_and_profit` expects 70000 vs current pricing authority returns 60000; (3) `store.test_phase49_3f_pricing...test_public_product_page_hides_internal_source_username_and_raw_codes` rejects generic `Username` in rendered HTML, not necessarily confidential source data. Independently re-ran the EXACT three tests on the original deployed e9a source worktree, all three FAILED IDENTICALLY (1 error, 2 failures, 3 tests). These issues predates RMA and are not a new return/inventory regression. Do NOT adjust production money calculations merely to satisfy stale expected values; fix fixture and specifically validate source-privacy separately in another safe patch.

## ERR-2026-12-07-A2S — oversized images in order admin
**Observed:** order admin image previews could render at source dimensions and expand the page. Focused tests failed for order images, reference photos, private attachments, and summary gallery.
**Root cause:** markup relied on an unconstrained shared thumbnail class without an effective size contract in this Admin rendering context.
**Fix:** render bounded inline thumbnail styles (120x120, responsive max width, contain) and constrain the summary gallery height; preserve secure preview endpoints.
**Verification:** four focused regressions pass; Django check passes with known warnings; diff hygiene passes. No Host mutation.
**Prevention:** test each admin inline and summary renderer separately and assert secure route usage alongside visual bounds.

## ERR-2026-12-07-A2S-PR — candidate PR used a non-aligned base
**Observed:** the first draft PR was based on a later finance/RMA branch and GitHub showed a large unrelated comparison plus `mergeable=false`.
**Root cause:** the candidate was recreated from the exact Production runtime commit, while the chosen PR base had a different descendant history and overlapping documentation changes.
**Correction:** rebuild the candidate as one commit directly on the reviewed base tip `4d6a344d04bf073f4a47ac2cc4bc9b6b5c6bd496`, preserving both documentation histories; verify GitHub compare reports one commit, six intended files, `ahead_by=1`, `behind_by=0`, and `mergeable=true`. Close the obsolete PRs unmerged.
**Prevention:** before opening a PR, verify base/head ancestry and the exact changed-file list against the intended Production baseline; treat initial `mergeable` snapshots as provisional and fetch them again after GitHub recalculates.

## ERR-2026-12-07-A2S-FILES — staff could edit an order but could not preview its uploads
**Observed:** order image preview returned HTTP 404 for a staff account that could open/change the order in Django Admin; the existing regression covered only a superuser and did not reveal the role-specific failure.
**Root cause:** `_can_access_order_file` required `website.view_order` for every staff user, while Django Admin permits access through `website.change_order` as well. The UI therefore rendered protected image/file URLs that the same operator was not authorized to fetch.
**Correction:** allow staff with either `view_order` or `change_order` to use the order's protected image/attachment endpoints; keep customer ownership and non-staff checks unchanged. The new change-only staff test failed first with 404, then passed after the permission contract was aligned. Combined order-media and thumbnail regressions pass 9/9.
**Prevention:** test each protected admin media path using least-privilege staff permissions, not only superuser fixtures; keep admin UI permission and preview endpoint authorization contracts aligned.
## 2026-12-07 — Reverse-tunnel watchdog log stalled with cron flock configured
**Observed:** Host crontab contains the required one-minute watchdog command, but the per-project watchdog log remained at `2026-11-29 16:09:12 +0330`. The dedicated authenticated bridge is healthy and the Host checkout is clean at the verified baseline.
**Likely cause:** both detached children in `phase50_reverse_tunnel_bootstrap.sh` inherited descriptor 3 from cron's `flock` wrapper. A long-lived bridge/SSH child can retain that descriptor and keep the lock held, causing later `flock -n` invocations to skip the bootstrap. The stale log alone does not prove which child held the lock.
**Correct fix:** close fd 3 on both detached child command lines (`3>&-`) after stdin/stdout/stderr are redirected; retain the same lock, cron schedule and project-only tunnel. Add static regression coverage for both launchers.
**Verification:** Local watchdog contract 3/3 PASS after the fix. Production recovery is not yet verified; after GitHub-first deployment, confirm the watchdog log timestamp advances on a subsequent cron minute and the lock is not held by a detached child.
**Prevention:** every process detached from the cron bootstrap must explicitly close the inherited lock descriptor; verify log freshness and lock behavior as part of tunnel recovery acceptance.


## ERR-50-ORDER-JOURNEY-001 — Existing order page had no journey wizard
**Date:** 2026-12-07
**Environment:** Production Admin order #1.

**Observed:** The order change page showed the existing order/finance fields but no numbered completed/current/pending stages.

**Root cause:** Read-only comparison confirmed the live Host revision `a547a2b3107ad7a8e518cc61b11bdf7cc004fbb4` did not contain order-journey source or migration 0029. The earlier local prototype was not in the deployed revision.

**Corrective implementation:** Isolated production-baseline branch `codex/order-journey-inline` adds seven editable/audited stages, inline admin progress, customer timeline/actions and migration 0029 for existing orders. Historical status mapping is conservative; extra-payment actions are blocked until ledger-backed allocation exists, preserving accepted quote totals and prior payment capacity.

**Verification:** Django check, migration drift check, compileall, 41 website/focused journey tests and `git diff --check` passed. No Host mutation; awaiting GitHub delivery and gated deployment.

**Prevention:** Verify the exact deployed SHA and migration ledger before inferring that a feature is live from a local checkout or previous chat work.


## 2026-12-07 — Stale GitHub release ref vs live Production lineage

Symptom: a PR targeting release/phase50-a2j-hero-20260915 showed 118 commits and 251 files. Root cause: that GitHub ref was 117 commits behind the verified Host HEAD a547a2b. Fix: preserve the exact live Host SHA as release/phase50-a2u-order-journey-base-20261207 and target the PR there; verify compare reports one app commit and only intended files. Prevention: compare Host SHA to target branch ancestry before opening or merging any deploy PR.

## 2026-12-07 - Phase50.A2U deploy runner drift-check invocation

Symptom: first guarded deploy exited 1 after code fast-forward and migration 0029 succeeded, before Passenger restart. Root cause: runner called `python makemigrations` instead of `python manage.py makemigrations`; Python treated `makemigrations` as a file path. The exact deployed DB then showed migration 0029 applied, no drift, and seven stages for order #1. Fix: one-line runner correction merged as `c65aef33a2903c6f555a5a00cbe8684fc9130ce5`; verified the existing full rollback package checksums, fast-forwarded only the corrected runner, confirmed migration plan empty and no schema drift, then restarted Passenger. Prevention: deployment-runner contract test and live output must assert the manage.py invocation; on partial deploy, inspect source, DB ledger, worktree and backup before retrying; never blindly rerun baseline-bound scripts.


## ERR-50-ORDER-JOURNEY-DELIVERY-001 — Delivered orders showed pending journey stages (2026-12-07)
**Symptom:** Live admin Order #1 showed stages 1–2 complete, stage 3 current and stages 4–7 pending, although the separate service delivery record was `delivered`.
**Root cause:** `legacy_completed_count` only consulted accepted quote / coarse order status and did not read `ServiceOrderDelivery.status`.
**Fix:** Treat an authoritative `delivered` record as completion of the seven-stage path unless the order is cancelled. Add idempotent migration 0030 to reconcile existing delivered rows and append an audit event; take the final stage timestamp from `delivered_at` only.
**Verification:** Live read-only DB evidence on Host `c65aef...`; Local 43/43 website regressions and runner contract pass. Deployed on runtime `6f2ec56d876889279a6a60f3abec2b2d0b4f8d15`; migration 0030, verified backup and Passenger restart passed. Authenticated live Admin page now shows all seven steps complete. Customer-side visual verification is still pending.
**Prevention:** Include separate fulfillment/delivery records when mapping legacy workflow state; never infer operational completion from `Order.status` alone.
## 2026-12-14 — Store payment Admin HTTP 500 report
**Observed:** Owner screenshots show HTTP 500 at `/admin/website/payment/` and `/admin/website/paymentledgerentry/`; earlier screenshots also named `/admin/website/payment/` and `/admin/website/paymentledgerentry/`. A prior report referenced `/admin/store/storepayment/`. Current Host stderr was stale relative to access logs and contained no correlated payment traceback, so the Production exception is not identified.

**Local reproduction:** On the verified release-base checkout, authenticated GET requests to the StorePayment, Payment, PaymentLedgerEntry, and SiteSetting Admin changelists all returned 200 in a disposable test DB. Existing Admin smoke is not evidence that the affected Production state is fixed.

**Prevention/next action:** Capture the first fresh exception correlated to a reproduced Production 500 before claiming root cause or deploying a fix. Preserve Host data and source; no direct Production edits. Track checkout gateway implementation and Admin 500 diagnosis separately.

## 2026-12-14 — cPanel Errors view and payment Admin 500 correlation
**New evidence (2026-12-14):** Authenticated cPanel Disk Usage showed 1,937.02 MB used of 2,000 MB (about 62.98 MB nominal free) and explicitly warned the figures may not reflect recent changes. Directory values listed 3dprinthub 818.23 MB, deploy backups 531.66 MB, virtualenv 274.15 MB, and public_html 193.30 MB. This is a fresh UI reading but not a trustworthy deploy-reserve proof. The cPanel Errors page's latest entries (through 12:17 local time) were Passenger restart-marker INFO messages; no payment/Admin traceback was present.

**Conclusion:** This does not identify or clear the reported 500s. The account was previously at 99.04%; an estimated ~31.8 MB was recovered while retaining rollback paths and log contents. The current cPanel UI reading implies about 62.98 MB free but may be stale; deploy reserve remains unverified.

**Next action:** Obtain a quota value that reflects the current account and can prove the repository's full rollback reserve, reproduce one affected Admin URL and capture its correlated exception; then fix that exact boundary locally and rerun targeted checks. Do not deploy based on this potentially stale display or Host `df`.
## 2026-12-14 — Reported Production Admin payment pages return HTTP 500 (root cause unconfirmed)
**Observed:** owner screenshots show `/admin/website/payment/` and `/admin/website/paymentledgerentry/` returning the generic Django 500 page. cPanel Errors visible during this work contained Passenger restart informational entries but no traceback correlated to either request. A fresh exact traceback is not yet available, so no database/schema cause is asserted.
**Safe handling:** reproduce locally with the existing Admin tests and capture a fresh Host traceback/request timestamp before changing Production. Keep all gateway credentials and customer/payment data out of diagnostics. Do not deploy a speculative fix.
**Additional Host evidence (read-only via the dedicated router):** the preserved compressed `/home/sfkilvrs/3dprinthub/stderr.log.20261214.gz` contains 3,638 traceback markers; 3,588 are repeated `ImportError: cannot import name filament_sync_view from catalog_bridge.unified_views`. Current Host source and its clean Git HEAD both define `filament_sync_view` at line 466, and the same function exists in Local. The archive has zero literal matches for the three reported Admin URL paths. The current `stderr.log` was 0 bytes at 14:28; the compressed archive remains as an untracked Host evidence artifact. This suggests a runtime/import-state mismatch in that archived period, but does not establish a cause for the payment Admin 500s. No raw application log content was copied into the repository or chat.
**Related local hardening:** this candidate adds saved-Authority Verify reconciliation and separates manual bank-transfer records from Gateway attempts. These changes do not claim to resolve the reported Admin 500.
**Status at the time of the cPanel-only review:** unresolved; superseded by the live read-only reproduction below. The archived `filament_sync_view` import mismatch remains separate and unexplained.

## 2026-12-14 — Admin 500s reproduced: MySQL timezone conversion and two display bugs
**Observed:** An authenticated browser reproduced HTTP 500 for `/admin/website/payment/`, `/admin/website/paymentledgerentry/`, and `/admin/store/storepayment/`; `/admin/website/sitesetting/` returned HTTP 200. cPanel's Errors view and current Passenger `stderr.log` had no correlated Python traceback, so the exact view was run read-only inside the deployed Django 6.0.7 environment against the Production database.

**Root cause 1 — shared MySQL timezone tables:** `USE_TZ=True`, `TIME_ZONE=Asia/Tehran`, and `SELECT CONVERT_TZ('2026-12-14 12:00:00', '+00:00', 'Asia/Tehran')` returned `NULL`. Payment, ledger, and StorePayment ModelAdmin use `date_hierarchy='created_at'`; rendering their change lists raised Django's `ValueError: Database returned an invalid datetime value. Are time zone definitions for your database installed?` Migration plan was empty. This is missing MySQL timezone data, not a pending application migration.

**Root cause 2 — StoreOrder profit display:** the read-only rendered changelist raised `TypeError: _store_order_profit() takes 1 positional argument but 2 were given`; the callable was attached to `ModelAdmin` as a bound display method but defined with one argument.

**Root cause 3 — ProductionJob profit display:** the read-only rendered changelist raised `ValueError: Cannot specify ',' with 's'.`; `format_html()` escaped the numeric value to text before the `:,` format specifier was applied.

**Corrective Local change:** replace timezone-dependent `date_hierarchy` on all 13 affected finance/order/source Admin lists with Django's date-range list filter, preserving date navigation without MySQL `CONVERT_TZ`; correct the bound method signature; format the profit number before passing it to `format_html`. The Local Admin suite asserts the filter contract, renders all 13 lists, and covers both profit helpers.

**Verification:** 46 Admin/checkout/ZarinPal regression tests PASS on Django 6.0.7; `manage.py check` PASS with existing optional Google/CKEditor warnings; `makemigrations --check --dry-run` reports no changes; compile and `git diff --check` PASS. A read-only in-process Host simulation applied the candidate corrections only to memory and rendered all 13 affected changelists with HTTP 200 against current Production data.

**Production safety/status:** no Host source, MySQL tables, settings, orders, payments, credentials, or cPanel state were changed. The actual live routes remain on the old deployed code and still need GitHub review, approved rollout, and post-deploy browser verification. cPanel quota reserve remains unverified. Do not directly alter shared MySQL timezone tables from the application account.


## 2026-12-14 — `/admin/store/storepayment/` still returns Production 500; candidate fix not deployed
**Observed:** Fresh authenticated browser navigation to the owner's exact StorePayment URL still renders the generic `Server Error (500)` page. This is expected because the date-range-filter correction is only in Draft PR #82 and Production was not changed. The earlier read-only in-process Production simulation rendered all 13 affected changelists with candidate changes applied in memory; that is not deployment evidence.
**Local verification:** 46 Admin/Store/checkout/provider regressions pass on Django 6.0.7; system check passes with known Google/CKEditor warnings; migration drift check and diff check pass.
**Rollout blocker:** the dedicated `project-host.ps1 -Project 3dprinthub -Health` request failed when the Host bridge forcibly closed the transport. No alternate route or direct Production edit was attempted. Current live failure remains open.
**Prevention/next action:** recover only the project-owned 22024 route and verify Host identity/quota/rollback before an approved GitHub-based deployment; after release, check StorePayment and each exact owner-supplied route in authenticated browser.

## 2026-12-14 — StorePayment Admin 500 confirmed; local correction tested
**Observed:** Production `/admin/store/storepayment/`, `/admin/website/payment/`, and `/admin/website/paymentledgerentry/` return HTTP 500; other financial/source changelists share the failure.
**Root cause:** Production MySQL timezone tables are unavailable: `CONVERT_TZ(..., 'Asia/Tehran')` returns NULL. Django `date_hierarchy` then fails converting the invalid database datetime. Two independent Store profit-display defects also raised during Django 6 rendering.
**Correct fix:** Use built-in date range list filters instead of `date_hierarchy`; correct the bound-method signature and format profit text before safe HTML rendering. Do not patch shared MySQL timezone tables as an app workaround.
**Verification:** Isolated from exact Host SHA `ffacd85efb97a056d5065207e02b9afaf02b0c25`; 6/6 Admin tests pass, covering 13 HTTP 200 changelists and both profit displays. Compile, Django check, no migration drift and diff hygiene pass with pre-existing optional integration warnings. Production remains unchanged.
**Quota:** cPanel UAPI reports 2,045,063,168 / 2,097,152,000 bytes used. The required reserve/full rollback cannot be assumed to fit. Existing same-phase backup source/DB checksums differ; none was deleted.

## 2026-12-14 — A3 deploy runner verification boundaries
**Observed:** this Windows workstation has no installed WSL distribution, so `bash -n` dispatches to WSL and cannot run locally. This is a local shell-tool availability limit, not a runner failure; no deployment shell was run on Host during authoring.
**Verification:** Python runner contract self-test, compile checks and `git diff --check` pass. The combined Django payment/Admin suite passes 47/47. Direct `RequestFactory` changelist rendering covers the same 13 ModelAdmins as the live smoke.
**Prevention:** execute the runner only after the tested commit is merged to the pinned release branch and via the dedicated 3DPrintHub router. The runner itself must pass actual 48/32 MiB reserve probes, exact Host/DB/SHA guards, and complete checksummed source/.env/MySQL rollback plus final 16 MiB headroom before promotion. On failure it stops; do not prune valid rollback evidence or use another Host route.

## 2026-12-14 — Store and Website payment Admin HTTP 500 resolved
**Observed/root cause:** Production MySQL timezone conversion tables were unavailable, causing date-hierarchy rendering to fail; two separate Store profit display methods also raised render errors.
**Correction:** Release `73087f04adff86a07aaaaf84c79cc0c357015227` replaces affected `date_hierarchy` usage with timezone-safe date filters and fixes the two display methods. Guarded GitHub-first deployment applied Store.0044 and passed all backups, state-preservation and post-migration checks.
**Verification:** authenticated live browser confirmed `/admin/store/storepayment/`, `/admin/website/payment/`, `/admin/website/paymentledgerentry/` and `/admin/website/sitesetting/` return their functional Admin pages. Guarded runtime smoke rendered 13 related Admin changelists HTTP 200; Home and Store HTTP 200. No payment state was changed.
**Unresolved separate item:** online gateway cannot start until Merchant ID is configured. `PAYMENT_GATEWAY_ENABLED=False`, Sandbox remains on; no credential was configured and no charge was made. Other alleged 500s require their exact route for diagnosis.
## 2026-12-14 — Merchant ID cannot be configured in web Admin by design (SUPERSEDED 2026-12-15)
**Historical observation:** Owner wants the supplied ZarinPal Merchant ID activated. The then-current code used Host environment values.
**Superseded handling:** The owner explicitly clarified that Merchant ID must be entered via the Admin UI and does not want file-based entry. The current candidate implements encrypted Admin storage and masked display. Do not copy the value into `.env`, source, logs, tests, or diagnostics. Keep Production payments disabled pending deployment and separate Sandbox/live acceptance gates.
**Current verification:** See the 2026-12-15 Admin-managed setup and payment-safety entries below.
## 2026-12-15 — Late verified callback could reactivate a cancelled service order
**Observed:** An isolated regression created a valid pending service payment, cancelled its Order, then returned a successful provider Verify. The callback marked Payment `paid`, created a ledger credit, and changed the cancelled Order state.
**Root cause:** `process_gateway_callback()` rechecked the Payment but `mark_payment_paid()` did not guard the parent Order's terminal cancellation state after the external Verify call.
**Fix:** Reacquire Quote then Payment locks after Verify; for a cancelled Order, retain provider reference and response with `verify_state=verified_order_terminal`, keep Payment pending, create no ledger entry, preserve the cancelled Order, and display a Finance reconciliation message.
**Verification:** The regression failed before the fix (`paid` observed instead of `pending`) and passed after the fix on an in-memory SQLite test database. Combined payment/Admin/Store regression passed 52/52, including temporary Verify retry and rejected Verify with zero ledger credits; Django check, no-migration check, syntax and diff checks passed.
**Prevention:** Treat callbacks as delayed/untrusted even after valid provider Verify; recheck parent order terminal state under the financial lock before recording a credit.


## 2026-12-15 — Service payment cancellation race at settlement boundary
**Observed:** A cancellation occurring after the callback's post-Verify order check but immediately before `mark_payment_paid()` could still let the separate settlement transaction mark the payment paid and create a ledger credit.
**Root cause:** Terminal-order validation existed in the callback but not at the final settlement boundary; cancellation could commit in the gap between those transactions.
**Fix:** `mark_payment_paid()` now rechecks the parent Order while holding the Quote/Payment settlement locks. If the order is cancelled/refunded, it retains the verified reference and state for Finance reconciliation, leaves the payment pending, creates no ledger credit, and preserves the order status. The callback reports reconciliation rather than success.
**Verification:** Added a regression that cancels the Order exactly between callback validation and settlement. It passes; the focused payment/Admin/Store suite passes 53/53 on Django 6.0.7 with an in-memory SQLite test database. Existing Google-credentials, CKEditor 4, and in-memory realtime warnings remain.
**Prevention:** Revalidate parent business-object terminal state inside the same transaction that changes payment status or writes financial ledger entries.


## 2026-12-15 — Verify race could override a cancelled Payment and stale creation time expired active verification
**Observed:** A payment could be cancelled while the provider Verify request was in flight; a late success could pass into settlement. Also, a newly active `verifying` attempt with an old `created_at` could be cancelled by the TTL cleanup while its current verification was still running.
**Root cause:** Callback initiation changed terminal Payment state to `verifying` without preserving its prior state; settlement only rechecked the Order, and stale-attempt expiry used attempt creation time rather than last activity.
**Correction:** Preserve terminal Payment state during provider Verify. A late successful Verify is stored as `verified_payment_terminal` for Finance reconciliation without ledger credit; unresolved holds block another charge. Expiry now uses `updated_at`, which is refreshed when verification begins. Terminal Orders are also rejected by new checkout attempts.
**Verification:** Added cancellation-during-Verify and old-created/recently-updated verifying regressions; both pass in the focused payment/Admin/Store suite.
## 2026-12-15 — ZarinPal credential entry moved to Admin form

**Status:** IMPLEMENTED / LOCAL_TESTED in PR #84 worktree; not deployed.

**Supersedes:** The older Phase50.A3 and Phase30 notes directing the owner to place `ZARINPAL_MERCHANT_ID` in Host environment. That was the former setup contract and is no longer the requested operator workflow.

**Correct flow:** Enter Merchant ID and gateway options at `/admin/website/sitesetting/payment-setup/`. The Admin form encrypts Merchant ID with AES-GCM before database storage, masks it on read, preserves it when left blank, and supports explicit clearing. The stable Django `SECRET_KEY` remains an infrastructure secret because it encrypts/decrypts the stored value; the owner does not enter Merchant ID into a source or environment file. Legacy environment fallback is only for compatibility.

**Verification:** 65 focused payment/Admin/provider/Store tests pass; Django check passes with known Google/CKEditor/Realtime warnings; migrations show no drift; `pip check` and `git diff --check` pass. Merchant ID was not entered; Production was not changed. Before rollout refresh quota and rollback proof on the dedicated tunnel. After deployment, enter the owner credential through the Admin page and run Sandbox checkout/callback/Verify/receipt/ledger/fulfillment acceptance. Keep live activation separately gated.

## 2026-12-15 — Payment attempt could verify against changed gateway settings (fixed locally)
**Observed:** callbacks used current Admin Merchant ID and Sandbox mode even though amount/currency were stored on payment. Editing gateway settings while a payment was pending could route Verify to the wrong merchant/environment. The regular setup form also allowed an enabled Live configuration in one save.
**Fix:** encrypt Merchant ID + Sandbox + currency into each new payment attempt; use that immutable snapshot for callback/operator Verify. Prevent the regular setup form from enabling non-Sandbox payments. Legacy attempts with no snapshot retain compatibility through current configuration; fresh Production audit had no gateway pending attempts at the time checked. New schema migrations are additive.
**Verification:** 50/50 focused Admin/service/store tests; Django system check, migration drift and `git diff --check` pass. Local only; Production unchanged and deploy remains quota-blocked.

## 2026-12-15 — Payment credential rotation and audit scope (fixed locally)
**Observed:** ciphertext could only be decrypted using the current Django SECRET_KEY, and Admin audit marked every setting changed on every save.
**Fix:** accept SECRET_KEY_FALLBACKS during key rotation; always encrypt newly saved values with the current key. Record only fields whose values actually changed and use a generic credential-change marker.
**Verification:** added focused regressions to the payment/Admin suite; Production remains unchanged.
## 2026-12-15 — Fresh cPanel quota read could not be verified
**Observed:** cPanel StatsBar HTTPS request to `127.0.0.1:2083` failed certificate hostname validation. The account-level `uapi --user=sfkilvrs` command failed because the Host bridge operator is not privileged to setuid.
**Root cause:** attempted read mechanisms do not provide an authenticated account-level cPanel context from this shell.
**Handling:** no TLS verification bypass, credential extraction, or quota inference from `df`. Keep the prior last-successful exact quota (~27.8 MiB free) as historical evidence only and mark current quota unverified. Retry via a valid authenticated read-only cPanel session or supported project-owned UAPI flow; preserve rollback backups and do not deploy until the required reserve is freshly proven.
## 2026-12-15 — Admin gateway settings allowed a disabled Live mode selection
**Observed:** regular Admin validation rejected only the combination enabled + Sandbox off; an operator could save Sandbox off while keeping online payments disabled.
**Root cause:** environment validation was conditional on the payment enable checkbox rather than on the ordinary form boundary.
**Fix:** reject Sandbox-off on every regular Admin save and direct operators to the separately implemented Live flow. Add a regression for disabled gateway + Sandbox off.
**Verification:** Admin settings suite 11/11 and combined payment/Admin/Provider/Store suite 60/60 pass on pinned Django 6.0.7 with in-memory SQLite. Production remains unchanged and payment enablement is not altered.

## 2026-12-15 — Re-entering an unchanged credential did not rotate stored ciphertext
**Observed:** Admin skipped encryption when entered Merchant ID equaled the decrypted stored value, so the documented re-entry procedure could not replace ciphertext encrypted under an old `SECRET_KEY`.
**Root cause:** the view compared plaintext values and treated an explicit nonblank Admin submission as a no-op.
**Fix:** always re-encrypt any nonblank submitted credential with the current key; blank continues to preserve it. Added a key-rotation regression using old-key fallback.
**Verification:** same-credential rotation regression passes in Admin suite 11/11; combined payment/Admin/Provider/Store suite passes 60/60 on pinned Django 6.0.7. No Production credential or setting was touched.
# ERR-2026-12-15 — Payment Admin route absent on current Production release

- Symptom: Authenticated navigation to `/admin/website/sitesetting/payment-setup/` on Production returns to `/admin/`; the shell reports the `payment-setup` target does not exist.
- Scope: Current Production is `73087f04adff86a07aaaaf84c79cc0c357015227`; candidate implementation is in PR #84 at `300ec6a23461695cd45c1276ba1f2000ef53e7c2`. This is a release gap, not evidence that the candidate route itself fails.
- Root cause: Candidate code and additive migrations `website.0031/0032` and `store.0045` are not deployed to Production.
- Correct fix: Review/CI the candidate, pass the existing quota/backup/rollback gates, deploy only from GitHub using the dedicated 3DPrintHub runner, then verify route, form permissions and migration state in authenticated browser.
- Verification: Read-only Production browser returned to `/admin/`; Host identity remains on the prior release SHA. Candidate route has focused local coverage; combined payment/Admin/provider/Store suite passes 60/60.
- Prevention: Do not tell the owner that Admin setup is ready before the exact Production route and schema are live. Do not copy Merchant ID into files or bypass quota/rollback requirements.

# ERR-2026-12-15 — Fresh cPanel quota probe unavailable

- Symptom: Host has no `quota` executable; `df -Pk /home/sfkilvrs` reports filesystem capacity only. cPanel StatsBar by loopback previously failed certificate hostname validation, and account-level UAPI CLI refuses normal-user setuid. The visible cPanel browser tab is at the login form.
- Root cause: No authenticated, TLS-valid cPanel quota channel is available to this session.
- Failed approaches: Filesystem `df` is not an account quota measure; do not disable certificate validation; do not run privileged UAPI as an unprivileged user.
- Correct fix: Use authenticated cPanel UI/StatsBar through a valid browser session or another documented read-only authenticated cPanel mechanism, then capture exact bytes and timestamp.
- Verification/status: Dedicated Host reverse bridge and Host identity pass. Exact fresh quota remains unverified; last valid evidence was about 27.8 MiB free, below required reserve. No backup or file was deleted.
- Prevention: Never infer account quota from disk-wide free space or delete retained rollbacks to force a deploy.
# 2026-12-15 — Fresh cPanel quota recheck and Admin-payment rollout remain gated
- The dedicated 3DPrintHub route and read-only identity succeeded. Fresh `Quota.get_local_quota_info` returned 2,068,000,768 bytes used of 2,097,152,000 (29,151,232 bytes, about 27.8 MiB free), below the Admin candidate's 48 MiB reserve.
- Production is still SHA `73087f04adff86a07aaaaf84c79cc0c357015227`; no files, database, backups, settings, or payment state changed. Preserve `stderr.log.20261214.gz`.
- Stop before any write, reservation probe, backup creation, migration, Git mutation or restart until a fresh valid quota gate meets reserve. Do not remove prior backups to obtain capacity.
- A candidate-specific runner is now present locally but is not yet CI-verified or pushed. It checks quota/reserve before writes and preserves additive schema/data on source rollback. Do not invoke it until its GitHub contract/syntax CI passes and the quota/rollback gates are freshly proven.
# ERR-2026-12-15 — Phase50.A3 runner does not cover Admin ZarinPal candidate
- Symptom: the existing `phase50_a3_store_online_payment_deploy.sh` requires historical baseline `ffacd85...`, enforces exactly one migration (`store.0044`), and its strict delta allowlist excludes the Admin-managed gateway code and migrations.
- Root cause: that runner was authored for Store callback-token deployment, before the Admin settings and per-attempt snapshots were added.
- Correct handling: do not run it for PR #84. First pass candidate-specific CI, then author and contract-test a runner pinned to the current verified Host SHA that handles the exact migrations `website.0031/0032` and `store.0045`, checks MySQL prestate, backups and rollback for all three apps, and preserves disabled Live mode.
- Verification: inspected the checked-in runner and candidate diff; it does not cover this change. Production remains unchanged. Fresh quota is still unavailable and last valid evidence (~27.8 MiB free) is below the 48 MiB gate.
- Prevention: runner applicability is proven by exact baseline, migration plan, allowlist and rollback inspection; never treat a prior Phase50 runner as generic deploy tooling.
# ERR-2026-12-15 — Payment CI inherited Production MEDIA_ROOT
- Symptom: the first GitHub Python 3.12 payment job reached all migrations and 77/78 focused tests passed; the manual receipt upload errored creating `/home/sfkilvrs/public_html/media`.
- Root cause: CI inherited the repository's Production default for `MEDIA_ROOT`, which is not writable on GitHub runners.
- Correct fix: set `MEDIA_ROOT` to a runner-temporary directory in the isolated CI environment; do not alter application or Production media paths for this test-only issue.
- Verification: rerun the identical CI suite with the temporary media path and require all checks to pass.
- Prevention: CI must define disposable database and media paths explicitly whenever tests upload files.
