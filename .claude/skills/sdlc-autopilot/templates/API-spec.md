# API Specification

**Project:** `<Project Name>`  
**Base URL:** `/api/v1`  
**Auth Scheme:** `<Bearer JWT | Session Cookie | API Key | None>`  
**Content-Type:** `application/json`

---

## Standard Error Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description",
    "details": []
  }
}
```

## Endpoints

### `GET /health`
- **Purpose:** Liveness / readiness check.
- **Auth:** Public
- **Response `200 OK`:**
  ```json
  { "status": "ok" }
  ```

### `<METHOD> /resource`
- **Linked Requirement:** `REQ-001`
- **Auth:** `<Required role / scope>`
- **Request Body / Query Params:**
  ```json
  {
    "field": "value"
  }
  ```
- **Response `200 OK` / `201 Created`:**
  ```json
  {
    "id": "uuid",
    "field": "value"
  }
  ```
- **Error Responses:** `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`
