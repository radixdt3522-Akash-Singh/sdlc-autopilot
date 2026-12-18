# Test Plan

**Project:** `<Project Name>`  
**Coverage Target:** `80%` (line/branch)  
**Linked PRD:** `docs/sdlc/PRD.md`

---

## 1. Scope & Test Strategy
- **Unit Tests:** `<Pure logic, validators, domain services>`
- **Integration Tests:** `<API endpoints, database queries, external mocks>`
- **End-to-End (E2E) Tests:** `<Critical user journeys>`
- **Non-Functional Checks:** `<Performance smoke test, accessibility check (WCAG AA)>`

## 2. Environments & Test Data
- **Test Runner:** `<e.g., vitest / pytest / go test>`
- **Fixtures / Seeding:** `<How deterministic test data is created>`

## 3. Test Case Traceability Matrix
| Test ID | Linked REQ / US | Type | Scenario | Expected Result | Status |
|---|---|---|---|---|---|
| `TC-001` | `REQ-001 / US-001` | `Unit` | `<Happy path>` | `<Pass>` | `Pending` |
| `TC-002` | `REQ-001 / US-001` | `Integration` | `<Invalid input>` | `<400 validation error>` | `Pending` |
| `TC-003` | `REQ-001 / US-001` | `E2E` | `<Full user flow>` | `<Persisted & rendered>` | `Pending` |

## 4. Regression & Exit Criteria
- All unit, integration, and E2E tests pass with zero skipped/broken critical assertions.
- Coverage meets or exceeds target (`80%`).
- Every bug discovered during testing has an accompanying regression test.
- Performance smoke test and accessibility check pass without critical issues.
