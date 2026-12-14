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

## Central Windows-MCP / Host Access Workflow

- Gateway project ID: 3dprinthub.
- Dedicated access route: Windows loopback 127.0.0.1:22024, belonging only to 3DPrintHub.
- Windows local development -> local test -> project router -> correct Host -> backup -> transfer/deploy -> verify -> documentation.
- Use D:\projects\.chatgpt-gateway\project-host.ps1 with -Project 3dprinthub for this project's Host access. Never use another project's tunnel, SSH alias, credential, Host, or deploy command as fallback.
- If the dedicated loopback route is unavailable, stop and report the blocked gate; do not broaden exposure or invent a direct Windows-to-Host path.
- Do not store secrets or token values in this repository or its documentation.
- For the full backup, verification, secret-handling, and documentation-closure contract, read docs\CENTRAL_WINDOWS_MCP_WORKFLOW.md.

## 3D Print Hub — mandatory project-specific toolchain and delivery rules

Before meaningful admin, customer portal, wizard, order, quote, dashboard/report, 3D file or payment work, read the applicable project library and master mission:
- `docs/library/3dprinthub/MASTER_WORKER_MISSION_FA.md`
- `docs/library/3dprinthub/TOOLCHAIN_AND_REFERENCES_FA.md`
- `docs/library/3dprinthub/ADMIN_UI_ORDERS_REPORTS_FA.md`
- `docs/library/3dprinthub/ZARINPAL_INTEGRATION_FA.md` for payment/finance/integration work, alongside phase30.

Preserve SmartBase Admin and Django/Tailwind architecture unless a separate justified decision is approved. Use Context7/official versioned docs and Build Web Apps/Figma for meaningful design work where available, then verify actual browser flows with Browser/Playwright and relevant DevTools diagnostics. Use native SmartBase reporting components first; never invent metrics. Follow the master mission's bounded specialist-agent rules, visual and operational acceptance gates, and tool availability reporting. No paid services, secret disclosure, live gateway transactions, or production activation without the applicable explicit authorization. Existing shared-core rules and release workflow remain mandatory. These documents specify requirements, not proof of installation or completed implementation.
