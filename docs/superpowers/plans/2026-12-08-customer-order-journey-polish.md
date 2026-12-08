# Customer Order Journey Polish Plan

> **Implementation plan:** execute each scoped task, run the focused Django regression, and verify exact GitHub and Production revisions.

**Goal:** Make the existing seven-stage customer order workflow read like a clear, responsive wizard while preserving admin-controlled progression and owner-scoped customer actions.

**Architecture:** Keep `OrderJourneyStep` and its lifecycle service authoritative. Add a small server-computed progress summary, present current/completed/pending/skipped states in the existing customer detail template, and isolate visual rules in one versioned stylesheet.

**Tech stack:** Django templates/views, project CSS, Django `TestCase`, guarded Host deployment.

**Spec:** `docs/phases/PHASE50_A2U_ORDER_JOURNEY.md` and owner direction in chat.

## Constraints
- Do not alter journey transition, payment, address ownership, quote, order, or migration behavior.
- Keep internal notes private and all customer actions scoped to the active stage and owning account.
- Preserve unrelated dirty canonical checkout; only publish from the isolated release worktree.
- Deploy only the exact tested GitHub revision through the dedicated 3DPrintHub Host route after verified rollback.

## Review focus
1. Delivered/cancelled orders show terminal states without an active action.
2. Customer action stays available only on the active waiting stage.
3. Internal notes never enter the rendered customer response.
4. Progress semantics distinguish closed stages from the currently active stage.
5. Narrow/mobile screens retain readable state labels, touch-sized actions and no horizontal overflow.

## Tasks
- [x] Add customer presentation regressions for progress, completed states, and internal-note privacy.
- [x] Compute progress summary in the existing owner-scoped detail view.
- [x] Replace the plain list with the responsive seven-step timeline and scoped stylesheet.
- [ ] Run focused and related Django tests, checks, migration drift and browser layout review.
- [ ] Update phase/status docs, commit and push to the release branch.
- [ ] Deploy through the existing guarded Host route with a fresh rollback package and verify public runtime assets.
- [ ] Verify the actual customer-owned order page in the rightful customer session.
