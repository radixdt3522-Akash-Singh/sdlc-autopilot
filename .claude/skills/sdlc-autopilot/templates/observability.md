# Observability & Alerting Specification

## 1. Structured Logging
- **Format:** JSON lines (`timestamp`, `level`, `service`, `request_id`, `user_id`, `message`, `duration_ms`).
- **Redaction:** Never log passwords, tokens, API keys, or unmasked PII.

## 2. Metrics (RED / USE)
- **Rate:** Requests/sec by route and status code.
- **Errors:** `5xx` error rate (%) and unhandled exception count.
- **Duration:** `p50`, `p95`, `p99` latency per endpoint/job.

## 3. Error Tracking (Sentry / Equivalent)
- Capture unhandled exceptions with release tag (`SENTRY_RELEASE`), environment (`SENTRY_ENVIRONMENT`), and request context.
- Configure `tracesSampleRate` (e.g., `0.1` in prod) and PII scrubbing.

## 4. Uptime Checks & Alert Rules
| Alert | Condition | Severity | Notification |
|---|---|---|---|
| `ServiceDown` | `/health` fails 3 consecutive checks (1m interval) | `Critical` | Pager / Slack |
| `High5xxRate` | `5xx` > 2% over 5 minutes | `High` | Slack / Email |
| `HighLatency` | `p95` > NFR target over 10 minutes | `Warning` | Slack |
