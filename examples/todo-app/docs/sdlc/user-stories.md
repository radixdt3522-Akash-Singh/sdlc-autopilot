# User Stories — todo-app

### US-001: User Sign-In (`REQ-001`)
- **Given** a registered user on `/login`
- **When** they submit valid credentials
- **Then** they are redirected to `/todos` with an active session.

### US-002: Manage Todos (`REQ-002`)
- **Given** an authenticated user on `/todos`
- **When** they submit a title and due date
- **Then** the todo is persisted and rendered in the list.
