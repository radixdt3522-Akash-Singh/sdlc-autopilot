# Database & Data Lifecycle Checklist

- [ ] **Migration Strategy:** All schema changes use versioned migrations (forward + tested rollback/down migration).
- [ ] **Zero-Downtime Safety:** Additive column/table changes first; backfill before dropping legacy columns.
- [ ] **Seed Data:** Deterministic, idempotent seed script exists for local dev and test environments.
- [ ] **Backup & Restore:** Automated daily backups configured; restore procedure tested and documented.
- [ ] **Data Retention:** Retention periods defined per entity (e.g., audit logs, soft-deleted records, inactive accounts).
- [ ] **PII & Encryption:** Sensitive fields encrypted at rest/in transit; PII excluded from logs and non-prod dumps (anonymized).
