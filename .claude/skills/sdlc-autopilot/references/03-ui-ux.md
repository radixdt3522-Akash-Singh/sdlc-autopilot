# Phase 3: UI/UX Design

**Gate:** YES — User must approve the UI/UX specification (and prototype, if applicable) before Phase 4 begins.

## Entry Criteria
- `approvals.phase_2 == true` in `.sdlc/state.json`.
- `docs/sdlc/architecture.md` and `docs/sdlc/API-spec.md` present.

## Execution Steps

### 1. User Flows (`docs/sdlc/ui-ux.md`)
- Map every `US-*` story to step-by-step user flows using Mermaid `flowchart` diagrams, including decision branches and error paths.

### 2. Wireframes & Prototype
- Create wireframes for every primary screen/view (ASCII/Markdown layout or Mermaid).
- Where the project has a visual UI (Web/Mobile), build a **clickable HTML/CSS prototype** (starting from `templates/prototype.html`) or static preview screens under `docs/sdlc/prototype/` when helpful so the user can inspect layout and navigation before coding.

### 3. Design Tokens & Component Inventory
- **Design Tokens:** Define color palette (primary, neutral, semantic success/warning/error with contrast ratios), typography scale, spacing scale, border radii, and elevation.
- **Component List:** List reusable components (buttons, forms, modals, tables, navigation) and their props/variants.

### 4. States, Accessibility & Responsiveness
- **UI States:** Explicitly define **empty**, **loading** (skeleton/spinner), and **error** (inline + retry) states for every data-driven view.
- **Accessibility (WCAG 2.1 AA):** Keyboard navigation order, focus rings, semantic landmarks, `aria-*` labels, and ≥ 4.5:1 text contrast.
- **Responsive Behavior:** Define breakpoints (mobile, tablet, desktop) and layout adaptations.

### Optional Stack-Specific Guidance
- **Web / Mobile:** Specify touch targets (≥ 44x44px on mobile), form validation timing (on blur/submit), and toast/alert patterns.
- **Backend / API-only:** Document developer UX: Swagger/OpenAPI docs UI, error message clarity, and pagination/filtering ergonomics.
- **CLI:** Document command hierarchy, `--help` output layout, interactive prompts vs non-interactive flags, progress indicators, and colored/plain output (`NO_COLOR`).

## Exit Criteria & Gate
1. `docs/sdlc/ui-ux.md` exists covering flows, wireframes, tokens/conventions, components, accessibility, and empty/loading/error states.
2. Run `python3 <skill-dir>/scripts/check_gate.py --phase 3`.
3. Present flows, wireframes, design tokens, and prototype (if built) to the user.
4. **Pause and wait for explicit user approval.** Once approved, set `approvals.phase_3 = true` in `.sdlc/state.json` and advance to Phase 4.
