## Permanent execution topology
- Local development, inspection and testing must run on the verified Windows workstation through Remote Desktop access against `D:\projects\3DPrintHub`.
- Production Host operations must use the dedicated 3DPrintHub reverse tunnel only: Windows loopback `127.0.0.1:22024` -> Host bridge `127.0.0.1:22224`. Do not ask the owner to paste routine deploy commands when this authorized tunnel is healthy.
- The Host-side one-minute cPanel cron watchdog is part of the required operations contract. If the tunnel drops, first recover/verify this watchdog and the repository-owned `phase50_reverse_tunnel_bootstrap.sh`; do not use another project's tunnel or broaden firewall exposure.
- Normal delivery is: Remote Desktop Local work -> test -> commit/push GitHub -> reverse-tunnel Host deploy from GitHub -> Production verify -> docs.

# PROJECT AGENT RULES

GitHub is the permanent source of truth. Do not rely only on chat history.
Before work, read `docs/CURRENT_STATE.md`, `docs/ROADMAP.md`, `docs/PATHS.md`, `docs/ERRORS.md`, `docs/HOST_CONSTRAINTS.md`, `docs/00_PROJECT_MASTER_ROADMAP_FA.md`, `PROJECT_CONTEXT.md`, and the active phase document.
Never guess paths, branch, commit, versions, database state, host configuration, installed software or previous fixes. Verify real state first and correct stale documentation.

## Mandatory workflow
GitHub -> Local pull -> Local tests -> Fix if needed -> Commit/Push -> Host pulls approved commit -> Deploy -> Production verification.
Do not deliver project ZIP/patch/source files through chat. Do not make permanent source changes directly on production.

## Before every change
Verify project/repository, current branch/HEAD, current phase, Local/Host paths, relevant dependencies, previous related errors, database/migration state when relevant, host constraints, backup and rollback needs.
On Windows, a dirty worktree means STOP/INSPECT; do not use reset/delete as a cleanup shortcut.

## Change discipline
Healthy existing behavior is preserved. Prefer Extend/Patch/Wrap over replacement. Fix the relevant boundary/contract instead of rewriting unrelated architecture.
Each meaningful change must define Requested Delta, Touched Surfaces, Must-Not-Touch, Regression Tests and DB/Media/Secret/Production Safety.

## Error prevention
Before troubleshooting read `docs/ERRORS.md`. Do not repeat a failed solution unless its underlying condition changed. Record important errors with symptoms, root cause, failed attempts, correct fix, verification and prevention rule.

## Safety
Read `docs/PATHS.md` before Local/Host commands. Never assume Local and Host paths match. Before database changes verify engine, database, environment, migrations and backup need. Avoid destructive Git/database/filesystem actions without verified target and rollback plan.
Never expose secrets in Git, logs, diagnostics, SQLite audit or chat.

## Testing
A feature is not complete because code was written. Run relevant syntax/compile, framework checks, migration checks, unit/integration/regression tests, launcher/runtime verification and Local QA. Do not deploy after an unexplained important failure.

## Documentation
After meaningful work update relevant docs: CURRENT_STATE, ROADMAP, CHANGELOG, ERRORS, REQUESTS and active phase. Update PATHS, DATABASE, DEPLOYMENT or HOST_CONSTRAINTS whenever those areas change.

## Phase status
Use PLANNED, IN_PROGRESS, IMPLEMENTED, LOCAL_TESTED, GITHUB_UPDATED, DEPLOYED, PRODUCTION_VERIFIED, ACCEPTED, BLOCKED. Do not mark ACCEPTED before required tests pass.

At session end `docs/CURRENT_STATE.md` must show what changed, what passed/failed, current branch/approved commit, production status, known issues, remaining work and exact next task.

READ DOCS -> VERIFY STATE -> CHECK PREVIOUS ERRORS -> IMPLEMENT -> TEST LOCAL/CI -> DOCUMENT -> COMMIT/PUSH -> DEPLOY FROM GITHUB -> VERIFY PRODUCTION

## Shared UI/UX library — mandatory for meaningful interface changes

Before a meaningful Admin, customer portal, dashboard, form, wizard, navigation, table/card, or design-system change, read the applicable documents under `docs/library/ui-ux/`, starting with its index, engineering playbook, adoption checklist and topic map. Preserve this repository's current design system; verify RTL/LTR, responsive behavior, keyboard/focus, contrast, real operational states and actionable error/success feedback. Do not use placeholder operational data. Use screenshots and browser QA for meaningful visual changes.

## Shared engineering reference library

Before relevant engineering work, consult `docs/library/engineering/ENGINEERING_REFERENCE_LIBRARY_FA.md`, `shared/REGISTRY.md` and the official documentation for the installed version. Repository/runtime/Host evidence and current official docs outrank book examples. Do not import a new framework or dependency just because a reference suggests it.

## 3D Print Hub project-specific toolchain and delivery rules

Before meaningful admin, customer portal, wizard, order, quote, dashboard/report, 3D-file or payment work, read the applicable project library and master mission:
- `docs/library/3dprinthub/MASTER_WORKER_MISSION_FA.md`
- `docs/library/3dprinthub/TOOLCHAIN_AND_REFERENCES_FA.md`
- `docs/library/3dprinthub/ADMIN_UI_ORDERS_REPORTS_FA.md`
- `docs/library/3dprinthub/ZARINPAL_INTEGRATION_FA.md` for payment/finance work, alongside `docs/PHASE30_ONLINE_PAYMENT_GATEWAY_FA.md`.

Preserve SmartBase Admin and Django/Tailwind architecture unless a separately justified decision is approved. Use Context7/official versioned docs and Build Web Apps/Figma for meaningful design work where available, then verify actual browser flows with Browser/Playwright and relevant DevTools diagnostics. Prefer native SmartBase components and real data. Follow bounded specialist-review, security, visual and operational acceptance requirements. Do not expose secrets or perform live gateway transactions/Production activation without applicable explicit authorization. Tool availability must be verified; do not claim use of an unavailable integration.

## Owner execution precedence — 2026-10-01

This section governs repository-owned workflow policy and supersedes older/default repository wording when the Owner gives an explicit instruction.

1. The Owner's latest explicit instruction is authoritative for project scope, priority, execution cadence, requested phase/step count, reporting cadence, and whether an in-scope deploy/release should proceed.
2. Repository rules, roadmap text, phase STOP markers, NEXT_WORK_PACKAGE boundaries, and runbook approval language are defaults unless the Owner explicitly changes them for the current request.
3. If the Owner authorizes N consecutive phases/steps, execute all N sequentially without intermediate owner handoff or routine progress reports. Close/test/document each step internally, then continue immediately. In such a batch, STOP means scope boundary for that step, not conversational stop.
4. An explicit Owner request to deploy/release/update this project is deployment authorization for this project through its already-documented project-specific route. Do not require a second owner approval or unrelated infrastructure certification.
5. Do not invent approval gates. If the Owner has already said continue/go ahead/deploy/run the next N steps, that approval remains valid through the stated boundary.
6. Normal fixable failures (tests, lint, build, migration/code bugs, stale docs, ordinary Git cleanup) are handled in scope and do not require owner handoff.
7. Preserve unrelated local work and project isolation. Never reset/delete unrelated changes merely to obtain a clean worktree.
8. Preserve concrete safety/integrity protections that actually apply: do not expose secrets; do not silently destroy user data; verify before irreversible/destructive data changes; do not mutate another project's systems; preserve blind/sealed/no-future-read research rules where that project explicitly depends on them.
9. If an explicit Owner instruction conflicts with a higher-level platform/tool restriction that repository files cannot change, follow the higher-level restriction and report only the concrete blocker.
10. When repository documents conflict with this section on owner approval/cadence/deploy authorization, this section wins.
