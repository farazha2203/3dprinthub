# Next Work Package — Payment edge cases and release readiness

ID: 3DPH-G0-G6-2026-12
Status: IN_PROGRESS
Owner request: FINAL-DELIVERY-MISSION
Scope: isolated payment acceptance, partial GitHub/Host reconciliation, and delivery documentation.

## Verified state (2026-12-15)

- PR #84: open/Draft/mergeable, current head `8e254c79064b9aef99fb5b153918c6bf28ea99ee`. Latest focused Admin/service/Store regression passed 51/51; Store and service no-charge Sandbox E2E evidence remains valid for the earlier code path. No new Sandbox transaction was run after key-rotation/audit hardening.
- PR #85 was open/Draft/mergeable with no status checks at `d4b186ec06b4b99e04d47e71439716035caf5269` immediately before this documentation-only push. Refresh its live head from GitHub after the push.
- PR #80 is open/Draft. Its library docs are already present in the release worktree; its `AGENTS.md` adds a Remote Desktop requirement, conflicting with the owner's explicit prohibition. Do not import that file wholesale.
- PRs #79, #64 and #65 remain open; current GitHub metadata reports them nonmergeable. Four stale marker-only CI probes (#25/#26/#28/#34) were closed without merging.
- Last verified read-only Production source is `73087f04adff86a07aaaaf84c79cc0c357015227`; website migrations through 0030 and Store through 0044 are applied. cPanel Tools showed 1.93/1.95 GB (98.61%) with a near-limit warning; prior exact quota check showed ~27.84 MiB free, below the guarded reserve. Opening Disk Usage details expired the cPanel browser session; no re-login, deploy, or backup deletion occurred.
- Merchant ID must be entered via the Admin UI after deploy, per owner instruction; it has not been entered anywhere. Standard settings form blocks live activation. Per-attempt encrypted config snapshots and `SECRET_KEY_FALLBACKS` rotation support were added to PR #84.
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
- Do not put credentials in Git, logs, tests, documentation, or diagnostics. The owner explicitly wants Merchant ID stored encrypted through the Admin UI after deployment. Keep Production payments disabled until the documented live-activation gates are satisfied.
- Continue independent work when a gate is blocked; record the exact blocker and evidence.

## 2026-12-15 — Fresh Host gate evidence
Dedicated router Health passed. Host identity remains `sfkilvrs@nphost4.parsblog.com`, release SHA `73087f04adff86a07aaaaf84c79cc0c357015227`. Exact quota: 29,179,904 bytes (~27.82 MiB) free; reserved deploy gates require 32/48 MiB. Migrations through Website.0030/Store.0044 are applied. `phase30_payment_audit=OK`, with gateway disabled and no gateway payment attempts. No Host mutation. Continue independent local/GitHub acceptance; do not deploy or remove backups.
