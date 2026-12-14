# Next Work Package — G0 source reconciliation

ID: 3DPH-G0-2026-12
Status: IN_PROGRESS
Owner request: FINAL-DELIVERY-MISSION
Scope: read-only GitHub/Local/Host reconciliation plus documentation in isolated delivery worktree.

## Verified baseline

- Canonical Local: `D:\projects\3DPrintHub`, branch `wip/phase50-a2l-owner-qa-20260917`, HEAD `77067a0902669a47f40dbdd28e6b231b581ba723`, 94 status entries.
- Canonical branch is six commits behind origin.
- Current `git worktree list` reports 14 checkouts; committed inventory CSVs still describe 13 and require a safe metadata-only refresh. Do not enter or inspect the protected final Windows Catalog Center checkout or its related paths.
- GitHub PR #84 is open/Draft at `ca8568459b29925a1bd0e583d633b4786156ce08`; it remains mergeable with no status/check runs. PR #80 and #79 remain open/Draft at the last verified snapshot; refresh before disposition. Older CI-probe PRs need classification.
- Release base: `release/phase50-a2u-order-journey-base-20261207@78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e`.
- Last historical Production evidence: `73087f04adff86a07aaaaf84c79cc0c357015227`; refresh required.
- Owner explicitly prohibited Remote Desktop. Use direct local command-line execution only; do not invoke Remote Desktop tools.

## Steps

1. Produce an exact per-path manifest for canonical modified/untracked entries and semantic owner mapping.
2. Compare canonical paths with worker-mission (95 dirty) and A2Z/A2R (57 dirty) without staging or altering those checkouts.
3. Reconcile the six missing commits and compare PR #80's `AGENTS.md` semantics with active project rules; worker guides already have matching Git blobs on remote WIP and PR #80.
4. Map all worktrees to commits, PRs, tests, and deployed runtime SHA; explain branch divergence.
5. Individually classify open PRs by changed files, checks, ancestry, and current relevance.
6. Refresh Host identity through the dedicated 3DPrintHub tunnel and Catalog Center checkout identity read-only.
7. Select one website Release candidate and one Catalog Center candidate; document dependencies and rollout order.

## Safety and verification

Do not reset, clean, stage, commit, or delete owner WIP. Do not mutate Production, database, payment, customer, or media state. Do not delete backups/worktrees. No deploy in this package. Continue independent G0 work if one evidence source is unavailable; mark unknowns explicitly.


## New evidence and corrections

- Exact canonical inventory is 96 unique paths (65 modified, 31 untracked); see docs/g0-canonical-wip-manifest.csv. It includes byte length and SHA-256 for each current working-copy file; it does not assert ownership or approval.
- Host refresh confirms clean tracked Production HEAD `73087f04adff86a07aaaaf84c79cc0c357015227` on `release/phase50-a2j-hero-20260915` via the project router. Current StatsBar reports 1,971/2,000 MB used (~29 MB free), below the 32/48 MiB deployment reserve; no deployment or backup deletion.
- The final Windows Catalog Center and possible runtime/data dependencies are excluded from inspection, testing, edits and cleanup by the owner's explicit instruction.


## Refreshed inventory / cleanup gate

- Exact current checkouts and dirty counts: `docs/g0-worktree-snapshot.csv` (13 registered worktrees including this route); branch-only PR state: `docs/g0-branch-snapshot.csv`.
- Canonical inventory is 96 unique paths (65 modified, 31 untracked). Worker-mission now has 97 dirty entries; social-assets-buffer has 23. Older 95/8 counts are superseded.
- Host refresh: clean Production at `73087f04adff86a07aaaaf84c79cc0c357015227`; filesystem 44%; 44 backup directories / 565284 KiB. `quota` utility is unavailable, so account quota remains unknown. No backup was deleted.
- Review exact rollback checksums and restore coverage before any cleanup. Catalog Center is a live data directory, not Git; do not remove its database, logs, diagnostics, evidence or social assets based on name alone.
- Semantic mapping and tests/PR/deploy attribution are still required before staging canonical or other dirty worktrees.


- Verified latest A3 DB/env/source/rollback-script manifests, gzip, and source tar read-only; all pass. Older A2U and Enamad source manifests reference source files absent from those directories; classify intended historical restore scope before any deletion.
- Filesystem is at 44% use. cPanel quota unavailable through Host shell (`quota` not installed); no cleanup is justified by capacity evidence alone.


- Categorized all ten currently open PRs with actual base/head/changed files in `docs/g0-pr-disposition.csv`; CI probes are explicitly non-merge, and no open PR was closed or merged.
- Next G0: finish line-level review of shared/hazardous paths, reconcile missing worker/library docs, map PR checks and worktree contents to deployed release; only then select tested, separable bundles.


- Shared UI/UX and Engineering references exist in current GitHub `main` / PR #80 but are absent from canonical WIP and Release base. Main and PR #80 blobs match for the UI index and Engineering Reference; PR #65 carries a different `shared/REGISTRY.md` and is nonmergeable. Consult the current main refs; prepare a release-lineage-compatible docs promotion after review.


- Windows data-store inventory: SQLite is 1,542,336,512 bytes; collected assets 3.26 GB, publish batches 242 MB, social media 215 MB, additional previews/evidence/logs/diagnostics. Local `backups` and `repair_backups` have zero files. Do not remove operational media; next inspect DB references read-only and establish runtime owner.


## Owner preservation boundary

The owner clarified that the final Windows application is `D:\projects\3DPrintHub-a2z-a2r-converge\catalog_center` and its `RUN_QT.ps1` launch path. Do not modify/delete/test/inspect that application or its database, media, backups, logs, config, runtime, or dependencies. The previous status/diff reads were metadata-only; no changes or deletions occurred. Remove Catalog Center comparison/data cleanup from the active package; continue independent website/Admin/Store tasks.


## Production migration recorder refresh — 2026-12-14

- Read-only Host command used the exact documented Python venv via the dedicated 3DPrintHub project router: `manage.py showmigrations website --plan`.
- Website recorder is applied through `website.0030_reconcile_delivered_order_journey`; visible Store dependency chain through `store.0042_phase49_3i51_filament_registry_descriptions` is applied. No DB writes/migrations were run.
- Existing warnings: unsupported CKEditor 4.22.1 and production in-memory realtime channel layer. Track these as runtime risks; do not silently claim cross-process events work.
- Next: refresh GitHub candidate/source ancestry and payment readiness PR #84; select a separable website/Admin/Store candidate and run its project-required local checks in a safe isolated checkout. No deployment until exact candidate SHA, backup/capacity, rollback, migration plan, and approval scope align.
- Owner preservation boundary: final Windows app `D:\projects\3DPrintHub-a2z-a2r-converge\catalog_center` and its data/runtime/dependencies are excluded from all further inspection, testing, edits, and cleanup.

## Refreshed Production and payment evidence — 2026-12-14

- PR #82 is merged; Production is `73087f04adff86a07aaaaf84c79cc0c357015227`. Current GitHub release ref `78de356aa93ba999c23da4b6d3d21ec1e8ea8c4e` descends from Production by two commits.
- Authenticated live browser GETs now render StorePayment, service Payment, and PaymentLedgerEntry lists with records; these exact previously failing routes no longer show 500.
- cPanel UAPI now reports 2,067,648,512 / 2,097,152,000 bytes used, only 29,503,488 bytes (28.1 MiB) free. This is below documented 32/48 MiB reserve probes; no rollout or backup deletion.
- PR #84 remains Draft and has no status/check runs. Fresh isolated `website.test_phase50a_admin_command_center`: 9/9 PASS on Django 6.0.7 using in-memory SQLite. Sandbox UAT is still pending.
- Owner supplied the Merchant ID in chat, but Production Host has not been configured with it. Keep the environment gateway disabled and do not copy the value into Git, logs, or documentation.
- Final Windows Catalog Center plus possible runtime/data dependencies remain completely excluded from inspection, tests, changes, and cleanup.

### Refreshed Sandbox and execution evidence — 2026-12-15

- Store Sandbox path passed through provider checkout, `Status=OK`, real server-side Verify, paid receipt/order, one fulfillment event and idempotent duplicate callback. Test used disposable UUID settings and in-memory SQLite; no Production/customer data or real-money charge.
- Fresh service quote Sandbox E2E passed through a browser-reachable callback: Verify code 100 with reference, paid Payment/Order, exactly one ledger entry, and idempotent duplicate callback. Earlier testserver/expired-Authority attempt was inconclusive and is superseded.
- The first environment probes using system Python 3.13/3.12 failed before setup; the documented project venv at `D:\projects\3DPrintHub\.venv` is Django 6.0.7 and was used successfully for the isolated UAT.
- Fresh project-router Health and read-only StatsBar passed. Production SHA remains `73087f04adff86a07aaaaf84c79cc0c357015227`; cPanel reports 1,971/2,000 MB and ~29 MB free, below required reserve. Preserve all rollback copies.
- Direct local access only; no Remote Desktop. Protected final Windows Catalog Center remains untouched.

Next executable sequence: continue G0-G6 acceptance; refresh metadata-only GitHub/worktree inventories, resolve remaining exact-route Admin reports, and verify deployment capacity/rollback before any release consideration. Both Store and service Sandbox UAT now pass. Keep online payments disabled until live activation requirements and quota gates are met.

### Full payment regression — 2026-12-15

Fresh full combined suite on exact PR #84 head `ef8c7c8a05c91d4240ab6e1b25492e69fb42fc1a`: 49/49 PASS on Django 6.0.7 with in-memory SQLite, covering Admin readiness, Phase30 service payment, ZarinPal provider, Store gateway, and Store checkout. No external provider call or real transaction. Proceed to isolated Sandbox UAT only after resolving deployment capacity and using the protected credential path.

### Service Sandbox retest — 2026-12-15

Fresh official no-charge Sandbox checkout completed from an isolated SQLite database with a browser-reachable local callback. Provider returned `Status=OK`; server Verify code 100 with reference; Payment and Order became paid; one ledger entry remained one after duplicate callback. The browser displayed the success message. No Production/customer data or owner-supplied Merchant ID was used. The disposable test folder remains under `D:\projects\expert-runtime\temp\3dprinthub-service-sandbox-uat-20261215` after safe cleanup outside the repository was rejected; test server is stopped.

### G0 PR review update — 2026-12-15

PR #80 substantive library docs are already present in the current Release worktree. Its AGENTS diff is not safe to import wholesale because it mandates Remote Desktop and deletes existing cross-project rules; the user's no-RDP instruction controls. Leave #80 Draft until a safe, scoped reconciliation is ready. Four old CI-probe PRs (#25, #26, #28, #34) were closed without merging; their one-file markers explicitly prohibit merge and GitHub reports no checks. PR #64/#65/#79/#80/#84/#85 remain open with the classifications in `docs/g0-pr-disposition.csv`.