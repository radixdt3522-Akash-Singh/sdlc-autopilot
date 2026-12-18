# Phase 2: Architecture & Tech Stack

**Gate:** YES — User must approve the selected architecture, stack, and design artifacts before Phase 3 begins.

## Entry Criteria
- `approvals.phase_1 == true` in `.sdlc/state.json`.
- `docs/sdlc/PRD.md` and `docs/sdlc/user-stories.md` present.

## Execution Steps

### 1. Adapt or Propose Stack Options
- **Existing Codebase:** Inspect manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.) and follow the existing stack and conventions unless a change is explicitly required.
- **New Project:** Propose **2–3 viable tech stack options** with trade-offs (developer velocity, ecosystem, hosting cost, scalability, team fit), recommend one, and justify it against `REQ-*` and `NFR-*`.

### 2. Record ADRs (`docs/sdlc/ADRs/ADR-001-*.md`)
Using `templates/ADR.md`, record Architecture Decision Records for key choices:
- `ADR-001`: Primary tech stack & framework.
- `ADR-002`: Data storage & persistence strategy.
- `ADR-003`: Authentication & authorization approach (if applicable).

### 3. Produce System Design (`docs/sdlc/architecture.md`)
Include:
- **System Context & Component Diagram** (Mermaid `flowchart`).
- **Data Model / ER Diagram** (Mermaid `erDiagram` + table/collection schemas and indexes).
- **Folder Structure** (explicit directory layout adapted to the chosen stack).
- **Environments** (`local`, `staging`, `production`) and configuration/secret boundaries.
- **Database Lifecycle (`docs/sdlc/db-checklist.md`):** Use `templates/db-checklist.md` for migrations, seed data, backups, retention, and PII handling.
- **Cost & Infra Estimate (`docs/sdlc/cost-estimate.md`):** Use `templates/cost-estimate.md` so the user approves hosting, API, and domain budget at Gate 2.
- **Stack Playbook:** Select the matching guide in `references/stacks/` (`node-express.md`, `nextjs.md`, `flutter.md`, `swiftui-ios.md`, `django-fastapi.md`, `springboot.md`, `go-api-cli.md`, `rust-axum.md`, `react-native-expo.md`).
- **Monorepos (if multi-service):** Use `apps/` (deployables like `apps/web`, `apps/api`) and `packages/` (shared types, UI, config) with workspace tooling (`pnpm-workspace.yaml`, Turborepo, or Nx) and per-app CI/Docker targets.

### 4. Define API Contracts (`docs/sdlc/API-spec.md`)
Using `templates/API-spec.md`, specify all endpoints/commands/events, request/response payloads, auth requirements, standard error format, and `REQ-*` links. (For CLI apps, document command signatures, flags, exit codes, and stdin/stdout contracts.)

### Optional Stack-Specific Guidance
- **Web App:** Choose SSR vs SPA, state management, routing, and CORS/CSP strategy.
- **Mobile App:** Choose native vs cross-platform (React Native/Flutter), offline sync, and local secure storage.
- **Backend / API:** Choose REST vs GraphQL vs gRPC, pagination, idempotency, and background job queues.
- **CLI Tool:** Choose argument parser, config file path (`XDG_CONFIG_HOME`), and structured vs human-readable output (`--json`).

## Exit Criteria & Gate
1. `docs/sdlc/architecture.md`, `docs/sdlc/API-spec.md`, and at least one `docs/sdlc/ADRs/ADR-*.md` exist.
2. `stack` fields in `.sdlc/state.json` are populated (`category`, `language`, `framework`, `database`, `test_runner`).
3. Run `python3 <skill-dir>/scripts/check_gate.py --phase 2`.
4. Present stack choice, trade-offs, system design summary, and ADRs to the user.
5. **Pause and wait for explicit user approval.** Once approved, set `approvals.phase_2 = true` in `.sdlc/state.json` and advance to Phase 3.
