# Compliance Packs (Optional Reference)

Apply the relevant sections below when Phase 1 identifies privacy, regulatory, or accessibility requirements.

## 1. GDPR (EU / UK)
- **Lawful Basis & Consent:** Record explicit consent for non-essential cookies/analytics; provide a clear withdraw-consent mechanism.
- **Data Subject Rights:** Support data export (JSON/CSV) and account/data deletion (hard delete or anonymized tombstone).
- **Data Minimization:** Collect only required fields; define retention windows in `docs/sdlc/db-checklist.md`.

## 2. India DPDP Act (Digital Personal Data Protection Act) Basics
- **Notice & Consent:** Present an itemized, plain-language notice describing what personal data is collected and for what purpose before collection.
- **Consent Manager / Withdrawal:** Allow users to withdraw consent as easily as they gave it.
- **Grievance Redressal & Breach Notification:** Include a contact/grievance email in the privacy policy and log security/breach events in observability alerts.

## 3. Generated Legal & Accessibility Artifacts (`docs/legal/` or `/legal`)
When user-facing, generate starter drafts (marked for legal review):
- **Privacy Policy & Terms of Service** (`docs/sdlc/privacy-policy.md`, `docs/sdlc/terms.md`)
- **Cookie Consent Banner Spec** (strictly necessary vs analytics/marketing opt-in)
- **Accessibility Statement** (WCAG 2.1 AA target, known limitations, feedback email)
