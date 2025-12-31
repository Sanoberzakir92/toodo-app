# Tasks: Phase I - In-Memory Console Todo App

**Input**: Design documents from `/specs/001-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Included as per requirement for `pytest` in plan.md.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure using `uv`

- [x] T001 Initialize Python project using `uv init` and configure `pyproject.toml`
- [x] T002 [P] Create directory structure: `src/`, `tests/unit/`, `tests/integration/`
- [x] T003 [P] Configure `pytest` and `ruff` for code quality in `pyproject.toml`
- [x] T004 Create `CLAUDE.md` with project-specific instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for Task data and Service logic

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create `Task` data model in `src/models.py`
- [x] T006 Implement base `TodoService` with in-memory storage (dict) in `src/services.py`
- [x] T007 [P] Implement base error handling for ID lookups in `src/services.py`

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Task Creation & Visibility (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks and see them in a list

**Independent Test**: Add two tasks via CLI and verify they appear in the numbered list with IDs 1 and 2.

### Tests for User Story 1
- [x] T008 [P] [US1] Write unit tests for `TodoService.add_task` and `TodoService.list_tasks` in `tests/unit/test_service.py`
- [x] T009 [US1] Write integration test for "Add and List" user journey in `tests/integration/test_lifecycle.py`

### Implementation for User Story 1
- [x] T010 [US1] Implement `add_task` method in `src/services.py`
- [x] T011 [US1] Implement `list_tasks` method in `src/services.py`
- [x] T012 [US1] Build interactive menu loop and "Add Task" UI in `src/app.py`
- [x] T013 [US1] Build "View List" UI with status indicators in `src/app.py`

**Checkpoint**: User Story 1 functional (MVP).

---

## Phase 4: User Story 2 - Task Lifecycle Management (Priority: P2)

**Goal**: Enable users to update, delete, and toggle completion

**Independent Test**: Use CLI to update a task title, complete it, and then delete it. Verify state at each step.

### Tests for User Story 2
- [x] T014 [P] [US2] Write unit tests for `update_task`, `delete_task`, and `toggle_complete` in `tests/unit/test_service.py`
- [x] T015 [US2] Write integration test for "Full Lifecycle" (Update -> Complete -> Delete) in `tests/integration/test_lifecycle.py`

### Implementation for User Story 2
- [x] T016 [US2] Implement `update_task` method in `src/services.py`
- [x] T017 [US2] Implement `toggle_complete` method in `src/services.py`
- [x] T018 [US2] Implement `delete_task` method in `src/services.py`
- [x] T019 [US2] Build "Update Task" UI prompts in `src/app.py`
- [x] T020 [US2] Build "Mark Complete" and "Delete Task" UI prompts in `src/app.py`

**Checkpoint**: All user stories functional.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final polish and validation

- [x] T021 [P] Implement input validation for empty titles in `src/app.py`
- [x] T022 [P] Implement graceful error display for non-existent IDs in `src/app.py`
- [x] T023 Final code cleanup and docstring verification across all files
- [x] T024 Run `quickstart.md` validation to ensure setup works in WSL 2

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: Must be first.
- **Foundational (Phase 2)**: Depends on Phase 1 - Blocks User Stories.
- **User Stories (Phase 3-4)**: Depend on Phase 2.
- **Polish (Phase 5)**: Final step.

### Parallel Opportunities
- T002, T003 can run together.
- T008 and T014 can be written in parallel by different roles.
- Once Foundational is done, Service logic (T010, T016) can start in parallel with UI setup (T012).

---

## Implementation Strategy

### MVP First (User Story 1 Only)
1. Complete Setup + Foundational.
2. Complete User Story 1 (Add/List).
3. **STOP and VALIDATE**: Verify the core value loop works.

### Incremental Delivery
- Add Story 2 functionality sequentially.
- Polish UI/UX after core logic is verified by tests.
