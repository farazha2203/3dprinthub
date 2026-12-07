# Phase50 A2S Order Media Release Implementation Plan

> **For agentic workers:** execute each checkbox in order; retain exact Host and GitHub SHA evidence.

**Goal:** Prepare a fail-closed GitHub-first release for the order preview permission and thumbnail fix.

**Architecture:** Add a dedicated bash runner pinned to the currently verified Production SHA and intended GitHub branch. Before fast-forward, verify source lineage, allowlisted delta, MySQL identity, no pending migrations, existing Order #1 media, and a checksum-verified source/.env/MySQL rollback bundle. After promotion, perform read-only permission and media checks, Django checks, Passenger restart, and clean-tree verification.

**Tech Stack:** Bash, Git, existing Django 3.12 virtualenv, MySQL backup helper, Python unittest contract checks.

**Spec:** `docs/phases/PHASE50_A2S_ADMIN_ORDER_MEDIA_THUMBNAILS.md`; project execution contract in `AGENTS.md` and `docs/operations/REVERSE_TUNNEL_REMOTE_MANAGEMENT.md`.

## Global Constraints

- Host baseline is exactly `0ae8d7851b803ddc8ab75be3adf35ac2a2d76a5a` on `release/phase50-a2j-hero-20260915`.
- GitHub release candidate comes from `fix/store-variant-rma-20261110` and must be an exact descendant of that baseline.
- No schema migration, DB data write, media mutation, dependency change, settings change, or collectstatic.
- No Production source promotion before a verified full rollback bundle and exact live GitHub target SHA.
- Preserve Order #1, payment, and uploaded-media state; only update code after every preflight passes.

## Review Focus

- Wrong repository, branch, baseline, dirty checkout, or stale GitHub target must stop before backup/promotion.
- Any unexpected file, migration, dependency, settings, or environment delta must fail closed.
- A failed/incomplete source, `.env`, or MySQL backup must prevent fast-forward.
- Missing media or changed order inventory must stop before promotion.
- Post-promotion access, media, Django, restart, or clean-tree failure must be reported with the exact backup root and deployed SHA.
- Detached bridge/tunnel processes must not inherit the cron watchdog's `flock` descriptor and block later recovery runs.

---

### Task 1: Pin the release-runner contract

**Files:**
- Create: `scripts/host/test_phase50_order_media_thumbnail_deploy.py`
- Create: `scripts/host/phase50_order_media_thumbnail_deploy.sh`
- Modify: `scripts/host/phase50_reverse_tunnel_bootstrap.sh`
- Create: `scripts/host/test_phase50_reverse_tunnel_bootstrap.py`

- [x] Write the offline contract tests for the pinned baseline/branches, strict allowlist, full backup before fast-forward, no-migration policy, Order #1 media invariants, permission smoke, restart, and final clean-tree receipt; confirmed 5/5 pass after implementation.
- [x] Write the watchdog regression asserting both detached bridge and SSH children close inherited descriptor 3; confirmed 3/3 fail before the source patch and pass after it.
- [x] Confirmed the deployment contract failed before the runner existed, then passed after implementation.

### Task 2: Implement the guarded deployment runner

**Files:** `scripts/host/phase50_order_media_thumbnail_deploy.sh`

- [x] Implement exact repository/branch/SHA/worktree guards and live GitHub target fetch.
- [x] Implement allowlist, MySQL identity, migration-plan, and read-only Order #1 media preflight.
- [x] Implement source, `.env`, and MySQL backup verification before fast-forward; production execution still pending.
- [x] Require fast-forward and no migration/application-data writes.
- [x] Implement change-only staff preview authorization, existing media checks, Django checks, Passenger restart, and clean Host worktree receipt; run only after merge.
- [ ] Verify the cron watchdog log advances on schedule after deployment and its lock is released.
- [ ] Run the runner contract test, Git Bash syntax check, Django/system checks and no-migration check; confirm all expected guards and ordering.

### Task 3: Close phase documentation and deliver

**Files:** `docs/CURRENT_STATE.md`, `docs/ROADMAP.md`, `docs/ERRORS.md`, `docs/CHANGELOG.md`, `docs/REQUESTS.md`, `docs/PATHS.md`, `docs/HOST_CONSTRAINTS.md`, and the A2S phase document.

- [ ] Record the recovered tunnel, verified Host identity/baseline, two removed old backup directories, fresh cPanel quota, runner contract, and exact next release gate.
- [ ] Push the exact candidate, verify PR ancestry/files/checks, then use the authorized GitHub-first Host runner only if the PR target is merged and all preflight gates pass.
- [ ] Record the exact rollback root, deployed SHA, and production verification result; keep acceptance pending until the owner-facing protected image is visibly confirmed.
