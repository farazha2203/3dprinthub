# Next Work Package — Payment edge cases and release readiness

ID: 3DPH-G0-G6-2026-12
Status: IN_PROGRESS
Owner request: FINAL-DELIVERY-MISSION
Scope: isolated payment acceptance, partial GitHub/Host reconciliation, and delivery documentation.

## Verified state (2026-12-15)

- PR #84: open/Draft, head `e9ff2c8ccc925c9c20eeed06495e043e257d1473`, mergeable, no GitHub status checks. Combined payment/Admin/Store regression passed 52/52, including late cancelled-order Verify, temporary Verify retry, and rejection without ledger credit. Store and service no-charge Sandbox E2E paths passed.
- PR #85 was open/Draft/mergeable with no status checks at `d4b186ec06b4b99e04d47e71439716035caf5269` immediately before this documentation-only push. Refresh its live head from GitHub after the push.
- PR #80 is open/Draft. Its library docs are already present in the release worktree; its `AGENTS.md` adds a Remote Desktop requirement, conflicting with the owner's explicit prohibition. Do not import that file wholesale.
- PRs #79, #64 and #65 remain open; current GitHub metadata reports them nonmergeable. Four stale marker-only CI probes (#25/#26/#28/#34) were closed without merging.
- Fresh read-only Production source is `73087f04adff86a07aaaaf84c79cc0c357015227`; website migrations through 0030 and Store through 0044 are applied. cPanel StatsBar is 1,971/2,000 MB (~29 MB free), below the guarded reserve. Payment gateway remains disabled; do not deploy or delete backups on that evidence.
- The owner's final Windows application and every possible related runtime/data dependency are strictly excluded from inspection, testing, inventory, comparison, editing and cleanup. No Remote Desktop. Keep work in isolated, in-scope web worktrees.

## Next executable sequence

1. Review and close the remaining isolated service/Store payment cases: provider request failure and timeout, amount/currency/Authority mismatch, duplicate and concurrent callback, late verification, manual-transfer coexistence, and ledger/fulfillment exactly-once behavior.
2. Record each pass/fail against the existing phase acceptance requirements; use disposable database/provider fixtures only.
3. Refresh Host identity, cPanel quota and rollback readiness through the dedicated 3DPrintHub router only. Stop before deployment if the required capacity/rollback reserve is not proven. Preserve all backups.
4. Continue G2-G6 acceptance: Admin routes, complete Store/service order fulfillment, finance, permissions/privacy, responsive RTL/accessibility, SEO/performance evidence, migration/backup checks, and exact Release/Production SHA parity.
5. Keep the delivery matrix honest: Sandbox success is not Production activation or overall acceptance. Never claim completion while required evidence is missing.

## Guardrails

- Never use Remote Desktop or another project's Host/tunnel.
- Do not inspect or compare the protected Windows app, its checkout, or possible dependencies.
- Do not stage canonical owner WIP, reset/clean worktrees, delete backups, or mutate Production/customer/payment state.
- Do not put credentials in Git, logs, tests, documentation, database, or chat. Keep Production payments disabled until the documented live-activation gates are satisfied.
- Continue independent work when a gate is blocked; record the exact blocker and evidence.
