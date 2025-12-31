# Data Model: Phase I - In-Memory Console Todo App

## Entities

### Task
| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| id | int | Unique auto-incrementing ID | Required, > 0 |
| title | str | Name of the task | Required, non-empty |
| description | str | Detailed notes | Optional |
| is_completed | bool | Completion status | Default: False |

## State Transitions
- **Pending** -> **Completed**: via `mark_complete()`
- **Completed** -> **Pending**: via `mark_incomplete()`
- **Any** -> **Deleted**: via `delete_task()`
- **Any** -> **Updated**: via `update_task()`
