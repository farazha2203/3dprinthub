# 3DPrintHub — Final Product Delivery Plan

Updated: 2026-12-15
Status: IN_PROGRESS
Repository: `farazha2203/3dprinthub`
Release lineage: `release/phase50-a2u-order-journey-base-20261207@78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e`

## Mission controls

- Production evidence is not inferred from backend code or an old screenshot; refresh identity and runtime before production verification.
- Preserve owner WIP. No reset, clean, broad staging, or deletion of worktrees/backups.
- Host access uses only the dedicated 3DPrintHub tunnel and project router.
- Never store credentials in Git, logs, tests, or documentation. No real charge or refund.
- A deployment requires verified capacity, backup, rollback, migration state, and an approved GitHub commit.

## G0 — Reconcile Local, GitHub, and Host (IN_PROGRESS; protected Windows application excluded)

### Verified Local and GitHub snapshot

| Source | Verified identity | Status |
|---|---|---|
| Canonical Local | `D:\projects\3DPrintHub`, last observed branch `wip/phase50-a2l-owner-qa-20260917`, HEAD `77067a0902669a47f40dbdd28e6b231b581ba723` | Historical snapshot recorded 96 dirty paths and six commits behind; not refreshed |
| GitHub Release base | `release/phase50-a2u-order-journey-base-20261207@78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e` | known integration base; compare again before promotion |
| PR #84 payment candidate | `codex/zarinpal-sandbox-uat-status-20261214@8e254c79064b9aef99fb5b153918c6bf28ea99ee` | open/Draft/mergeable; Admin-entered encrypted credential, per-attempt encrypted settings, key rotation fallbacks, accurate audit, 51/51 focused suite; not merged |
| PR #85 delivery docs | `codex/final-delivery-route-20261214@01e75970c2d384000f0dc6cf19f37fee732e62a6` | open/Draft/mergeable before this documentation update; refresh after push |
| Production | Last recorded evidence: `release/phase50-a2j-hero-20260915@73087f04adff86a07aaaaf84c79cc0c357015227` | stale relative to 2026-12-15; read-only refresh required |

Do not inspect, test, edit, or clean the owner's final Windows application or any possible runtime/data dependencies. Its checkout and related paths are deliberately excluded from this delivery inventory. The canonical dirty-file semantic map is also excluded from this work because it previously included that protected application; preserve the remaining owner WIP without staging or changing it.

### Worktree snapshot

Read-only Git worktree metadata inventory, 2026-12-14: partial inventory only. Any checkout associated with the protected Windows application is omitted; no complete worktree count is claimed. Owner prohibited Remote Desktop; continue with direct local command-line access only and do not invoke Remote Desktop tools.

| Worktree | Branch / HEAD | Dirty entries | Disposition |
|---|---|---:|---|
| `D:\projects\3DPrintHub` | `wip/phase50-a2l-owner-qa-20260917 @ 77067a09` | historical 96 | Preserve canonical owner WIP; not refreshed |
| `order-customer-polish\3DPrintHub` | `codex/order-customer-polish-release-20261208 @ 5eace091` | 0 | Trace PR and deployed parity |
| `order-journey\3DPrintHub` | `codex/a2u-docs-only-release-20261207 @ 82cc54bf` | 0 | Compare deployed order journey |
| `phase50-a2s-order-admin-thumbnails\3DPrintHub` | `codex/phase50-a2s-order-admin-thumbnails-release @ 0a585704` | 0 | Trace PR and deployed parity |
| `storepayment-admin-hotfix-20261214\3DPrintHub` | `codex/storepayment-admin-hotfix-20261214 @ ffacd85e` | 10 | Preserve; no upstream |
| `worker-mission-20261214\3DPrintHub` | `codex/phase50-worker-mission-20261214 @ 33ed2543` | 95 | Preserve; overlaps canonical |
| `zarinpal-sandbox-uat-status\3DPrintHub` | `codex/zarinpal-sandbox-uat-status-20261214 @ e9ff2c8c` | 0 | PR #84; 52/52 payment/Admin/Store regressions; Store and service Sandbox E2E pass; late/temporary/rejected Verify cases covered |
| `zarinpal-store-20261214\3DPrintHub` | `codex/a3-prod-closeout-20261214 @ bb03b090` | 0 | Trace PR/base and deployed parity |
| `D:\projects\3DPrintHub-a2z-a2r-converge-social-assets` | `social-assets-buffer @ ba948841` | 8 | Preserve; 7 docs, 1 other |
| `D:\projects\3DPrintHub-order-cycle-20261110` | `fix/website-service-order-cycle-20261110 @ b5687b81` | 8 | Preserve; docs |
| `D:\projects\3DPrintHub-order-hotfix-20261107` | `fix/phase50-order-admin-attachment-path-20261107 @ 12e319ac` | 2 | Preserve; no upstream |
| `D:\projects\3DPrintHub-order-media-fix` | `codex/fix-order-media-thumbnails @ 74c3b1a8` | 10 | Preserve; one commit ahead |

### GitHub pull request snapshot — refreshed from Codex GitHub 2026-12-15

- PR #84: open/Draft/mergeable, head `8e254c79064b9aef99fb5b153918c6bf28ea99ee`; authenticated Admin setup/readiness page, Store and service Sandbox evidence, attempt-level encrypted Merchant/Sandbox/currency snapshots, key rotation via `SECRET_KEY_FALLBACKS`, actual-change-only Admin audit, and live activation blocked in the regular settings form. Focused Admin/service/Store tests 51/51. No GitHub status checks were queried in this refresh.
- PR #85: open/Draft/mergeable at `01e75970c2d384000f0dc6cf19f37fee732e62a` before the current docs update. Its body references old PR #84 evidence and must be refreshed to the current PR head after push.
- PR #80: open/Draft worker UI/payment documentation; based on `main@834ba6c`, not the current release base. Do not retarget or merge by assumption.
- PR #79: open/Draft Enamad closeout.
- Several older CI/validation PRs still need individual classification by changed files, checks, and ancestry.

Six commits are on `origin/wip/phase50-a2l-owner-qa-20260917` but absent from canonical Local: `203afc15`, `e2cd7c79`, `2de71239`, `63add0a8`, `43a430d9`, `33ed2543`. The four project-specific guide blobs match between that remote branch and PR #80; `AGENTS.md` differs materially. Reconcile semantics before deciding whether PR #80 is duplicate or should be superseded.

G0 exit requires mapping in-scope worktrees/PRs to commits and deployed SHA, fresh Host identity, and selected coherent Release candidates. The protected Windows application is explicitly out of scope and must not be inventoried. No exit criterion is claimed complete yet.

## G1 — Deployment readiness and recovery (NOT_STARTED)

Recheck the project tunnel/watchdog, cPanel and database quotas, Django/MySQL health, migration recorder, backup/retention, static/media/log paths, critical-route latency, and recent 500 evidence. Retain the latest verified rollback and one justified historical recovery copy. Before any deletion, record exact path, byte count, age, duplicate/incomplete proof, and surviving restore coverage. Never delete merely to pass quota.

Exit: fresh health and restore/rollback evidence; migration and runtime parity explained; deploy reserve satisfied.

## G2 — SmartBase Admin UX (IN_PROGRESS; acceptance incomplete)

Preserve Django, SmartBase Admin, and Tailwind. Map current WIP before consolidation. Complete operator workflows and truthful empty/error/disabled states; verify keyboard/focus, RTL, responsive desktop/mobile, RBAC, system checks, and targeted regression. Record each repaired Admin 500 route with evidence.

## G3 — Store and service workflows (IN_PROGRESS; payment E2E passed, fulfillment acceptance incomplete)

With isolated test data, prove:
- Store item → valid variant/inventory → cart → address/shipping → payment → receipt → preparation/production → quality → dispatch/delivery.
- Service file upload → validation/privacy → quote → customer approval → payment → production → quality → delivery.

Preserve the existing seven-stage workflow, immutable financial ledger, canonical Catalog product/variant identity, and reconciliation. Do not use real orders, customer files, or social publication as test fixtures.

## G4 — ZarinPal Sandbox and financial integrity (IN_PROGRESS; Store and service Sandbox E2E passed, edge-case matrix incomplete)

Last verified evidence says Production gateway disabled and Merchant ID unset. PR #84 adds a secret-safe Admin form where the owner will enter Merchant ID after the candidate is merged/deployed; no value has been entered or transmitted. Never copy it to Git, logs, test fixtures, or diagnostics. The Admin stores it encrypted in the application database, as explicitly requested by the owner. Do not enable live mode or charge/refund real money before Sandbox and independent acceptance.

Test Store and service quote flows for request, cancel, provider failure, timeout/unknown, invalid amount/authority, duplicate/concurrent/late callback, manual-payment coexistence, receipt/ledger, and exactly-once fulfillment. Reconcile amount, currency, and reference against provider and application records.

## G5 — SEO, security, and performance (NOT_STARTED; evidence incomplete)

For public-page changes, follow SEO-first policy. Audit metadata, canonicals, schema, sitemap/robots, private URLs/media ALT, Persian search normalization, query count/N+1, Lab versus Field CWV, responsive layout, and accessibility. Verify Search Console/Analytics connection before claiming live evidence.

## G6 — Acceptance (NOT_STARTED)

Publish a requirement-by-requirement matrix for Store, service orders, production, finance, manual/Sandbox payment, authorization, private files, Catalog sync, search, responsive UI, SEO, Admin errors, migrations, backup/rollback, CI, exact Release commit, and Production SHA. Every PASS needs evidence; statuses are PASS/FAIL/BLOCKED/NOT_APPLICABLE. If payment activation or owner input is unresolved, report DELIVERY_READY or BLOCKED_PAYMENT_ACTIVATION, never FINISHED.

## Immediate next work package

1. Finish G0 PR/tree ancestry reconciliation and refresh Host identity/quota read-only; do not inventory or inspect the protected Windows application or its dependencies.
2. Complete remaining payment edge cases in isolated tests (provider failure, timeout/unknown, invalid amount/Authority, concurrent Verify and manual-payment conflict); keep production payments disabled.
3. Complete isolated end-to-end Store and service fulfillment journeys through production/quality/dispatch/delivery, then G2/G5 audits and evidence-backed G6 matrix.
4. Do not deploy while cPanel headroom is below runner reserve; do not delete backups to force a gate. Continue unrelated work that does not require Host writes.

## G0 historical inventory boundary

An earlier machine-generated inventory included paths from the owner's protected Windows application. Do not use that inventory to inspect, test, edit, delete, or clean those paths. It is not a valid complete G0 artifact under the current owner boundary. This plan makes no claim about that application's current identity or status.

## G0 refreshed worktree and backup evidence — 2026-12-14

The exact registered checkout inventory and dirty/upstream counts are in `docs/g0-worktree-snapshot.csv`; branch-only/open-PR state is separately recorded in `docs/g0-branch-snapshot.csv`. The current inventory is 13 Git worktrees including this delivery worktree: canonical has 96 dirty paths; seven other worktrees are dirty (10, 97, 57, 23, 8, 2, and 10 entries); five other worktrees are clean. The prior 95-entry worker count and 8-entry social count were stale; refreshed counts are 97 and 23. PR #84's branch remains remote and its PR is open/Draft, but no linked checkout was present in the current Git worktree list. All dirty checkouts remain untouched.

Fresh Host storage inspection through the dedicated router: filesystem use 44%; backup root `/home/sfkilvrs/3dprinthub-deploy-backups` totals 565,284 KiB across 44 directories. The current A3 payment rollback directory is present (20,864 KiB); earlier finance/order and phase recovery directories remain. The Host lacks the `quota` command, so the cPanel account quota is still unknown. No backup deletion is justified until each candidate's checksums, database gzip, source/environment coverage, age, overlap, and restore coverage are reviewed. Catalog Center local `backups` and `repair_backups` directories are empty; its data DB, logs, diagnostics, evidence and social assets remain operationally unclassified. No cleanup was performed.

The 96-path manifest is a hash/size inventory, not yet a full per-hunk semantic/owner/test map. The largest mixed WIP is canonical/worker-mission (worker-mission has 97 dirty paths and one commit ahead) and A2Z/A2R converge (57 dirty paths, including Catalog and docs). The modified Catalog rejection flow reduces retained evidence and purges product payload; this is a destructive behavior boundary and requires focused review before any release commit. Keep these WIPs untouched while mapping.


### Semantic surface triage (candidate labels; not approval)

`docs/g0-surface-candidates.csv` joins every one of the 96 canonical paths to its status, current byte/hash snapshot, a tentative workstream, and the specific reason further hunk review is needed. The current coarse clusters are: Catalog A2R/A2Z 22; service-order A2U 12; Isfahan/store SEO A2V 5; Admin UI 18; project docs 20; public website 7; Store commerce 5; storefront 4; crosscut 3. These are candidate labels derived from path/surface plus inspected representative hunks, not sign-off. Shared files such as `website/models.py`, `store/admin.py`, and operational docs still need hunk-level separation and tests/PR attribution.

GitHub compare of the canonical WIP remote branch to current Release base is `diverged`: WIP has 77 commits absent from Release, while Release has 149 commits absent from WIP (merge base `b1caeba0f20e711b29dfa9e0ff92a2f5186fb08d`). The six-commit local-vs-origin gap is only the tip delta and does not describe this deeper divergence. Do not merge/rebase the canonical WIP wholesale; construct reviewed release bundles from exact changes after tests and dependency mapping. PR #80's worker guides overlap docs already on remote WIP, but its `AGENTS.md` differs and its base is `main`; it requires a semantic duplicate/authority decision before disposition.


### Rollback integrity check — read-only Host evidence

The newest A3 rollback `20261214-185639-phase50-a3-store-online-payment` was verified in place: database, environment, source archive, and rollback-script SHA manifests all pass; database gzip and source tar integrity checks pass. It contains a 4,142,231-byte compressed database and 17,169,285-byte source archive. The legacy `preserved-stderr.sha256` is a one-line evidence marker, not a sha256sum manifest; this does not invalidate the verified DB/env/source rollback.

The older A2U directory `20261208-103041-phase50-a2u-customer-journey-polish` has valid DB gzip and environment checksums, but its source-before manifest references 12 source files absent from that directory; it is not a self-contained source rollback. The Enamad directory `20261212-194758-phase50-enamad-home` has a source-before hash for a path absent from its directory and a source-absence record. These older snapshots may preserve historical data/phase evidence; do not delete them until their precise intended recovery scope and any surviving historical copy are reviewed. Host `quota` command was unavailable; filesystem `df` reported 44% use. This evidence does not establish cPanel account quota.


### Open PR disposition inventory — GitHub refreshed 2026-12-14

`docs/g0-pr-disposition.csv` records the ten open PRs returned for this repository, with base/head SHA, changed-file count, and evidence-based disposition. #85 is the active G0 draft; #84 is the ZarinPal setup candidate awaiting Sandbox UAT; #80 overlaps worker docs already on remote WIP but carries a distinct AGENTS.md change and targets `main`; #79 is a nonmergeable Enamad docs closeout whose owner-visible asset check was stopped; #65/#64 are nonmergeable shared-library/registry docs dependencies; #34/#28/#26/#25 are validation-only CI probes whose bodies explicitly say do not merge. No PR was merged or closed. Before closure or promotion, refresh each PR's changed files, checks, base ancestry and owner-visible acceptance.


### Shared-library source reconciliation

The shared references required by the worker rules are present in current GitHub `main` and PR #80's documentation branch, but absent from canonical Local WIP and the selected Release base. Verified GitHub blobs in `main` and PR #80 match for `docs/library/ui-ux/UI_UX_LIBRARY_INDEX_FA.md` (`c6ca037f…`) and `docs/library/engineering/ENGINEERING_REFERENCE_LIBRARY_FA.md` (`d599dc6e…`). `shared/REGISTRY.md` on current `main` is `8ed38e61…`; PR #80 uses that same blob. The stale PR #65 branch has a different registry blob (`00c672fc…`) and adds a separate web-engineering library file; PR #65 is nonmergeable. The exact `WEB_ENGINEERING_LIBRARY_2026-09-01_FA.md` exists on PR #65's branch only among refs checked. Read these source docs from their authoritative GitHub branches; do not infer them missing from the repository entirely, and do not silently copy the stale PR #65 registry into Release. Selecting and promoting the required shared refs needs an ancestry-compatible docs change with explicit review.


### Catalog Center data-store inventory — Windows read-only

`D:\projects\3dprinthub-catalog-manager` is not a Git checkout and no matching named Catalog Center process/service was found in the process/service path scan; runtime ownership is still unknown. Its SQLite file is 1,542,336,512 bytes with a zero-byte WAL at observation time. Recursive file inventory: `collected` 11,550 files / 3,257,503,624 bytes; `publish_batches` 1,154 / 242,044,996; `social` 176 / 214,826,897; `discovery_manifests` 577 / 1,637,667; `discovery_previews` 487 / 6,922,287; `rejected_thumbnails` 494 / 5,940,206; `evidence` 1 / 762,285; `logs` 121 / 9,982,050; `diagnostics` 7 / 7,429,287. Both `backups` and `repair_backups` contain zero files. These are potential business/source/publication artifacts and may be DB-referenced; no files were removed. Next cleanup evidence must correlate file paths/hashes with read-only SQLite references and prove a reproducible backup/restore first.


### Owner boundary — final Windows Catalog Center

Owner clarification (2026-12-14): the final Windows application is `D:\projects\3DPrintHub-a2z-a2r-converge\catalog_center`, launched by its repository-owned `RUN_QT.ps1`. Do not modify, delete, clean, rename, migrate, test against, or inspect its source, database, media, backups, logs, configuration, or related runtime/dependencies. Preserve it exactly. Earlier work only read Git status/diff metadata for the parent worktree; no file, database, backup, or runtime in that final Windows application was changed or deleted. This scope exclusion supersedes the earlier G0 proposal to compare its 57 dirty paths and inspect Catalog Center data references. Continue website/Admin/Store payment work independently and keep Catalog Center only as an owner-preserved boundary.


### Clarification on Catalog Center data path

The earlier read-only SQLite and directory-size inventory was performed against `D:\projects\3dprinthub-catalog-manager`, not the final Windows source path named by the owner. It may be the runtime data dependency of that final application. Under the owner's preservation instruction, treat that directory and its SQLite/media/log/backup dependencies as excluded as well: no further queries, scans, tests, cleanup, or mutations. The recorded inventory is historical evidence only and does not authorize follow-up actions.


### Production migration recorder refresh — read-only, 2026-12-14

Using the documented Host Python `/home/sfkilvrs/virtualenv/3dprinthub/3.12/bin/python` through `D:\projects\.chatgpt-gateway\project-host.ps1 -Project 3dprinthub`, `manage.py showmigrations website --plan` exited 0. Website migration recorder shows applied through `website.0030_reconcile_delivered_order_journey`; the displayed Store dependency chain is also applied through `store.0042_phase49_3i51_filament_registry_descriptions`. No pending item appeared in this plan output. This was read-only; it does not prove source parity or payment acceptance. Django emitted existing warnings: CKEditor 4.22.1 is unsupported, and Store realtime uses an in-memory channel layer which cannot relay events across production processes. No migration or database write was run.

The final Windows Catalog Center and its possible runtime/data dependencies remain completely excluded from further inspection and action per owner clarification. All future implementation and tests must stay on independently verified website/Admin/Store checkout paths.

### Current verified continuation — 2026-12-15

- Payment worktree `C:\Users\Emad-PC\.codex\worktrees\payment-readiness-check\3DPrintHub`, branch `codex/zarinpal-sandbox-uat-status-20261214`, clean at `181849a308819c3f4130122bc663488d5af11840`; remote branch matched after push.
- PR #84 metadata/body refreshed to this exact head; open, Draft, mergeable. It records 56/56 focused tests and no live charge/Production mutation. PR #85 body was refreshed to cite this payment evidence; its current head must be re-read after its next docs push.
- Re-read required/current docs in the payment worktree. `docs/NEXT_WORK_PACKAGE.md`, `docs/AI_EXECUTION_RULES.md`, and `docs/SEO_FIRST_DEVELOPMENT.md` do not exist on that PR branch; the final delivery plan is this branch's canonical next-work record. The shared UI/UX and engineering reference files and named payment/mission docs exist.
- Local identity: canonical `D:\projects\3DPrintHub` is branch `wip/phase50-a2l-owner-qa-20260917` at `77067a0902669a47f40dbdd28e6b231b581ba723`; preserved, not modified. The isolated payment worktree is separate. Current `git worktree list` reports 14 checkout entries; prior surface-level manifests are historical/partial and must not be used to inspect the protected app.
- Production/Host was not refreshed in this continuation. Last valid documented Host SHA remains `73087f04adff86a07aaaaf84c79cc0c357015227`, quota about 29 MiB free, below required 32/48 MiB reserves; no Host mutation/deploy is authorized by insufficient rollback capacity.
- No schema changes, real payment/refund, credential use, backup cleanup, protected Windows app inspection, or Remote Desktop occurred.
- G0/G1 and full G2/G3/G5/G6 remain IN_PROGRESS/NOT_STARTED as marked above. The next concrete task is isolated payment edge-case and fulfillment acceptance, while refreshing read-only GitHub/Host evidence when needed.

### Current Production and payment closeout — refreshed 2026-12-14

- GitHub PR #82 is closed/merged (head `f114b303a6a31cc04a90c02cc73350a4e87e211e`, 46 changed files); its merge commit is Production SHA `73087f04adff86a07aaaaf84c79cc0c357015227`. The current release ref is `release/phase50-a2u-order-journey-base-20261207@78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e`; GitHub compare confirms Production is an ancestor, two commits behind that ref.
- Fresh authenticated browser verification: `/admin/store/storepayment/`, `/admin/website/payment/`, and `/admin/website/paymentledgerentry/` each render their changelist and records; no HTTP 500 was present. These were read-only visits; no payment, receipt, or ledger action was submitted.
- Fresh cPanel UAPI quota: 2,067,648,512 / 2,097,152,000 bytes used; 29,503,488 bytes free (about 28.1 MiB). This is below the documented 32/48 MiB real reserve probes. No deploy or backup deletion is justified.
- PR #84 remains open/Draft at `ef8c7c8a05c91d4240ab6e1b25492e69fb42fc1a`, mergeable, with no GitHub status/check runs. Its isolated Admin suite was freshly run against an in-memory SQLite test database: 9/9 PASS on Django 6.0.7. Existing CKEditor 4 and in-memory realtime warnings remain. Sandbox end-to-end UAT is still unverified.
- The owner previously supplied the Merchant ID in chat; it has not been applied to Production Host configuration. Never copy its value to repository, logs, or documentation. Online payment remains disabled at the environment gate; no real charge was attempted.
- Owner boundary remains in force: the final Windows Catalog Center and its possible runtime/data dependencies were not inspected, tested, changed, or deleted.

Exact next work: resolve the insufficient cPanel deploy reserve through an authorized capacity/retention decision while preserving verified rollback copies; continue read-only Admin 500 triage for exact URLs not yet supplied; then complete secret-safe Sandbox setup and isolated request/callback/Verify/receipt/fulfillment UAT before any live enablement.

### Live-state continuation — 2026-12-15

- Canonical `D:\projects\3DPrintHub` is still branch `wip/phase50-a2l-owner-qa-20260917` at `77067a0902669a47f40dbdd28e6b231b581ba723`, 94 status entries and six commits behind origin. It remains untouched. `git worktree list` currently reports 14 checkouts; prior CSV inventories record 13, so the inventory needs a fresh metadata-only refresh. Do not query or inspect the protected final Windows Catalog Center checkout or its runtime/data dependencies.
- Historical 2026-12-15 observation: PR #84 was open/Draft with no status/check runs. The current head and 50-test result are recorded in the latest continuation above; a late verified callback for a cancelled service order now goes to reconciliation without a ledger credit.
- Official no-charge Sandbox UAT now proves both Store and service paths. Store: `Status=OK`, server Verify, paid receipt/order, exactly one fulfillment event and idempotent duplicate callback. Service: fresh isolated SQLite and browser-reachable local callback, `Status=OK`, Verify code 100 with reference, paid Payment/Order, one ledger entry, and duplicate callback preserved one entry. The earlier testserver/expired-Authority result was inconclusive and superseded. No Production/customer data or real charge was involved.
- A fresh read-only Host router Health passed. Host remains `nphost4.parsblog.com`, release branch `release/phase50-a2j-hero-20260915`, HEAD `73087f04adff86a07aaaaf84c79cc0c357015227`. cPanel StatsBar reports 1,971/2,000 MB and 99% used, leaving about 29 MB, below the guarded 32/48 MiB deployment reserves. No deployment or backup deletion occurred.
- Direct system execution used no Remote Desktop. The final Windows Catalog Center and its related paths were not opened, tested, edited, or cleaned.
- The fresh diagnostic-script attempt selected system Python 3.13 (missing `allauth`) and then Python 3.12 (missing `pymysql`, Django 5.2.16); both stopped before Django setup/provider request. No new Sandbox transaction was created. The exact temporary script was removed. Use the already verified project test environment; do not install duplicate dependencies to force a diagnostic.
- Next: identify the established Django 6.0.7 test interpreter without inspecting protected app paths; rerun service Sandbox diagnostics with a new Authority and safely captured provider error code/message. Continue G0 by refreshing metadata-only worktree/PR inventories and advancing the acceptance matrix. Keep payments disabled and preserve all backups/WIP.

### PR #84 payment regression refresh — 2026-12-15

The combined isolated regression at exact PR #84 head `ef8c7c8a05c91d4240ab6e1b25492e69fb42fc1a` ran 49 tests and passed 49/49 on Django 6.0.7. It covered the Admin readiness UI, service online payment, ZarinPal provider, Store gateway, and Store checkout using an in-memory SQLite test database. It made no real provider call and no business or Production state change. Sandbox UAT was pending when this code-only regression ran; the later real Sandbox retests are documented below.

### Service Sandbox retest — 2026-12-15

- Used the established `D:\projects\3DPrintHub\.venv\Scripts\python.exe` (Django 6.0.7) with a disposable SQLite database under `%TEMP%` and a temporary settings overlay; no app source or owner WIP was changed.
- Browser completed official ZarinPal Sandbox checkout and returned to local callback `127.0.0.1:8765`. Provider Verify code 100 and reference were persisted. Independent DB inspection confirmed Payment=paid, Order=paid, one ledger row; a repeated callback preserved paid state and ledger count 1. The browser displayed the success message.
- Test server is stopped. The narrow temporary folder `D:\projects\expert-runtime\temp\3dprinthub-service-sandbox-uat-20261215` remains because the filesystem safety review rejected its removal outside the repository; it contains only the isolated SQLite file, temporary settings, and seed/audit scripts. No user/customer data or real payment is present.
- No Remote Desktop. Protected final Windows Catalog Center and its related paths were not touched. Production gateway is still disabled; Host quota remains below the documented deploy/rollback reserve.

### G0 PR disposition refresh — 2026-12-15

- Historical snapshot: delivery worktree was `codex/final-delivery-route-20261214@90e6095b8718e8b315cf1c0aabd7fbb94016d81c`; payment worktree was `codex/zarinpal-sandbox-uat-status-20261214@ca8568459b29925a1bd0e583d633b4786156ce08`. These are superseded snapshot values, not current PR heads.
- PR #80 was compared by tree content against the Release integration worktree. `ADMIN_UI_ORDERS_REPORTS_FA.md`, `TOOLCHAIN_AND_REFERENCES_FA.md`, and `ZARINPAL_INTEGRATION_FA.md` are byte-identical; `MASTER_WORKER_MISSION_FA.md` differs only by two trailing-space cleanups. Its `AGENTS.md` patch adds Remote Desktop as mandatory and removes 96 existing lines/rules, so the PR cannot be cherry-picked wholesale under the owner's explicit no-RDP instruction. Keep #80 Draft pending a safe branch/AGENTS reconciliation; no library doc is missing from this Release worktree.
- GitHub PRs #34, #28, #26 and #25 were confirmed as marker-only validation probes explicitly labeled “do not merge”; all had no status checks. Closed them without merging or deleting their branches. PRs #79, #80, #84 and #85 remain open; #64 and #65 remain open for separate registry/library reconciliation.
- Worktree list currently reports 14 checkouts. The old canonical manifest's changed-file inventory and protected Catalog parent row are historical only; no refreshed file-level status was collected for that protected checkout. Do not inspect or refresh it. The canonical `D:\projects\3DPrintHub` checkout itself remains owner WIP; its current branch/HEAD and six-behind relation were read earlier, but no file changes were made.


### 2026-12-15 — Direct GitHub refresh

- Immediately before this documentation-only push, GitHub confirmed PR #84 open/Draft/mergeable at `e9ff2c8ccc925c9c20eeed06495e043e257d1473` and PR #85 open/Draft/mergeable at `d4b186ec06b4b99e04d47e71439716035caf5269`; neither had status checks. The prior `6b88a96...` #85 SHA is historical. The pushed documentation commit advances PR #85, so read its live head again after the push.
- This check used direct Codex GitHub and local checkout access. Remote Desktop was not used. No protected Catalog Center path, Host state, Production setting, payment record, customer data, or backup was accessed or changed.
- PR #84 payment/Admin/Store regressions: 52/52 PASS; isolated no-charge Store and service Sandbox E2E pass. Full fulfillment acceptance and Production activation remain open.

### Payment/Admin continuation — refreshed 2026-12-15

- PR #84 now points to `8e254c79064b9aef99fb5b153918c6bf28ea99ee`, open/Draft/mergeable; latest focused Admin/service/Store suite passed 51/51, migration drift none, Django check passed with known optional warnings.
- Owner's credential-entry requirement is Admin UI only; do not ask for file-based entry. The credential has not yet been entered because the changes are not deployed. The standard settings form blocks live payment activation; separate authorized Live workflow remains outstanding.
- Each newly created payment attempt now seals Merchant ID, Sandbox mode, and currency. Verify uses its captured config. Django `SECRET_KEY_FALLBACKS` supports controlled rotation; Admin audit lists actual changed fields without secret values.
- cPanel Tools showed Disk Usage 1.93/1.95 GB (98.61%) and a near-limit warning. Opening Disk Usage details invalidated the browser session and displayed cPanel login; no login/credential entry or Host mutation followed. Last exact quota API reading remains about 27.84 MiB free, below the runner's 32/48 MiB reserves.
- Production remains unchanged at last verified SHA `73087f04adff86a07aaaaf84c79cc0c357015227`; no deploy, migration, cleanup, secret entry, real payment or refund was performed. Protected Windows application and possible dependencies remain excluded; no Remote Desktop used.
- Immediate next: resolve account capacity through a permitted cPanel/account-support route while preserving verified rollback data; then refresh Host identity/quota/rollback. Continue G0-G6 acceptance independently.

### 2026-12-15 — Dedicated Host read-only refresh (fresh)
- Router health PASS. Identity verified as `sfkilvrs@nphost4.parsblog.com`, `/home/sfkilvrs/3dprinthub`, branch `release/phase50-a2j-hero-20260915`, HEAD `73087f04adff86a07aaaaf84c79cc0c357015227`; tracked worktree clean; `stderr.log.20261214.gz` remains preserved/untracked.
- Fresh exact Quota UAPI: 2,067,972,096 of 2,097,152,000 bytes used; 29,179,904 bytes (~27.82 MiB) free. StatsBar rounds this to 1972/2000 MB. Below the required 32/48 MiB reserve.
- Website migrations through 0030 and Store through 0044 applied. `phase30_payment_audit=OK`; gateway_ready=0, all provider transaction counts and payment-integrity counters zero; global gateway disabled, Sandbox enabled.
- No database/source/config/filesystem changes, no credential entry, no backup cleanup and no deploy.
