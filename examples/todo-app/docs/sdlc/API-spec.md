# API Specification — todo-app
- `GET /api/health` -> `200 { "status": "ok" }`
- `POST /api/todos` (`REQ-002`) -> `201 { "id": "uuid", "title": "...", "dueDate": "..." }`
- `GET /api/todos?category=work` (`REQ-003`) -> `200 [...]`
