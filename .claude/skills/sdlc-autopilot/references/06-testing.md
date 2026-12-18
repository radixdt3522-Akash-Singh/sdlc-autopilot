# Phase 6: Testing

**Gate:** No — Execute autonomously; **all tests and coverage targets must PASS before advancing**.

## Entry Criteria
- `current_phase == 6` and all `Must` development tasks are complete.

## Execution Steps

### 1. Author Test Plan (`docs/sdlc/test-plan.md`)
Using `templates/test-plan.md`, map every `REQ-*` and `US-*` acceptance criterion (`Given/When/Then`) to concrete test cases (`TC-001`, ...).

### 2. Implement & Run Test Suite
- **Unit Tests:** Test pure domain logic, validators, edge cases, and error paths.
- **Integration Tests:** Test API endpoints, database persistence/migrations, and mocked external services.
- **End-to-End (E2E) Tests:** Verify critical user journeys end-to-end (browser/Playwright for Web, CLI subprocess tests for CLI, API workflow tests for Backend).
- **Regression Tests:** For every bug found during testing, write a failing regression test first, fix the bug, and verify the test passes.

### 3. Coverage & Non-Functional Verification
- **Coverage Target (default 80%):** Run tests with coverage enabled and verify via:
  ```bash
  python3 <skill-dir>/scripts/coverage_report.py --min 80
  ```
- **Performance Smoke Test:** Verify key endpoints/commands meet `NFR-*` latency/resource targets (use `templates/perf-k6.js` for APIs or `templates/lighthouserc.json` for web Core Web Vitals).
- **Accessibility Check (Web/Mobile):** Verify keyboard navigation, semantic landmarks, contrast, and automated a11y checks (e.g., axe/Lighthouse) where applicable.

### Optional Stack-Specific Guidance
- **Web:** Playwright/Cypress for E2E, Vitest/Jest + Testing Library for unit/component, axe-core for a11y.
- **Mobile:** Detox/Maestro for E2E, unit tests for state/viewmodels.
- **Backend:** Supertest/pytest/httptest against a test DB (SQLite/Testcontainers), contract validation against `API-spec.md`.
- **CLI:** Subprocess tests asserting `stdout`, `stderr`, exit codes, and temp-dir file side effects.

## Exit Criteria
1. `docs/sdlc/test-plan.md` exists and is up to date.
2. `bash <skill-dir>/scripts/run_checks.sh` passes with **zero failures**.
3. `python3 <skill-dir>/scripts/coverage_report.py --min 80` passes (or documented justification if an integration-only project uses a different threshold).
4. Run `python3 <skill-dir>/scripts/check_gate.py --phase 6`.
5. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `7`.
