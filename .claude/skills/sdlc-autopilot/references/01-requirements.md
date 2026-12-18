# Phase 1: Requirements Gathering

**Gate:** YES — User must approve `docs/sdlc/PRD.md` and `docs/sdlc/user-stories.md` before Phase 2 begins.

## Entry Criteria
- `.sdlc/state.json` exists with `current_phase == 1` and `docs/sdlc/intake.md` present.

## Execution Steps

### 1. Ask Focused Clarifying Questions
- Ask **at most ~8 questions at a time**, grouped cleanly by topic (skip topics already answered in the initial prompt):
  1. **Users & Roles:** Who uses the product (roles, permissions)?
  2. **Core Features:** What are the must-have workflows vs nice-to-haves?
  3. **Platforms:** Web, mobile (iOS/Android), desktop, API-only, or CLI?
  4. **Data & Storage:** What entities are stored, retention, import/export needs?
  5. **Integrations:** Third-party APIs, webhooks, payments, email, storage?
  6. **Auth & Security:** Sign-up/login method (email/password, OAuth, SSO, none)?
  7. **Scale & Performance:** Expected users/traffic, offline needs, latency targets?
  8. **Compliance, Budget & Deadline:** GDPR/HIPAA/SOC2, hosting budget, target date?
- **No Invented Requirements:** Never silently invent business rules. If the user is unavailable or defers a choice, record a labeled `[ASSUMPTION-XXX]` in `.sdlc/state.json` and `docs/sdlc/PRD.md`, and highlight it at the gate.

### 2. Author the PRD (`docs/sdlc/PRD.md`)
Using `templates/PRD.md`, produce:
- Executive summary, problem statement, personas.
- Numbered functional requirements (`REQ-001`, `REQ-002`, ...) with **MoSCoW** priority (`Must`, `Should`, `Could`, `Won't`).
- Non-functional requirements (`NFR-001`, ...) covering performance, security, reliability, and accessibility.
- Explicit **Out of Scope (v1)** list.
- Labeled **Assumptions** and **Open Questions**.

### 3. Author User Stories (`docs/sdlc/user-stories.md`)
Using `templates/user-stories.md`, produce:
- Stories (`US-001`, ...) mapped 1-to-1 or N-to-1 to `REQ-*` IDs.
- Acceptance criteria in **Given / When / Then** format for both happy paths and key edge/error cases.

## Exit Criteria & Gate
1. `docs/sdlc/PRD.md` and `docs/sdlc/user-stories.md` exist and contain `REQ-` and `US-` IDs.
2. Run `python3 <skill-dir>/scripts/check_gate.py --phase 1`.
3. Present a concise summary of the PRD, MoSCoW scope, and any `[ASSUMPTION]` items to the user.
4. **Pause and wait for explicit user approval.** Once approved, set `approvals.phase_1 = true` in `.sdlc/state.json` and advance to Phase 2.
