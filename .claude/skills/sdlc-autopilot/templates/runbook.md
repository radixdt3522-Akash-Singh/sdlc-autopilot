# Operations & Incident Runbook

**Service:** `<Project Name>`  
**Health Endpoint:** `GET /health`  
**Owner:** `<Team / On-call>`

---

## 1. Key Alerts & Triage
| Alert | Meaning | Immediate Action |
|---|---|---|
| `HealthCheckFailing` | `/health` returning non-200 | Check container logs, DB connectivity, and recent deploy |
| `HighErrorRate (>2%)` | Spike in `5xx` responses | Inspect structured error logs; rollback if tied to latest release |
| `HighLatency (p95 > target)` | Slow queries or downstream timeout | Check DB connection pool and external API latency |

## 2. Standard Procedures
- **View Logs:** `<e.g., docker logs -f app | jq>`
- **Restart Service:** `<command>`
- **Rollback Release:** `<exact command to revert image/tag and DB migration>`
