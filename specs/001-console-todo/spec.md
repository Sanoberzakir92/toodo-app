# Feature Specification: Phase I - In-Memory Console Todo App

**Feature Branch**: `001-console-todo`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description for Phase I In-Memory Console Todo App.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Task Creation & Visibility (Priority: P1)
As a user, I want to add tasks with a title and description so I can keep track of my goals. I want to see them immediately in a list view.

**Why this priority**: Core functionality. Without adding and viewing, the app has no value.

**Independent Test**: Can be tested by selecting "Add Task" from the menu and then "View List" to see the new entry.

**Acceptance Scenarios**:
1. **Given** the app is running, **When** I enter a title "Grocery" and description "Milk, eggs", **Then** the task is added with ID 1 and status "Incomplete".
2. **Given** multiple tasks exist, **When** I select "View All", **Then** I see a numbered list showing titles and completion icons.

---

### User Story 2 - Task Lifecycle Management (Priority: P2)
As a user, I want to update, delete, and complete tasks to maintain an accurate list of work.

**Why this priority**: Necessary for CRUD compliance and list maintenance.

**Independent Test**: Can be tested by adding a task, then performing update/toggle operations and verifying the state in the list view.

**Acceptance Scenarios**:
1. **Given** a task with ID 1 exists, **When** I choose "Update" and enter a new title, **Then** the list shows the updated name for ID 1.
2. **Given** a task with ID 1 is "Incomplete", **When** I choose "Mark Complete", **Then** its status indicator changes to "Complete".
3. **Given** a task with ID 1 exists, **When** I choose "Delete", **Then** ID 1 is removed and no longer appears in the list.

## Edge Cases

- **Non-existent ID**: Attempting to update or delete ID 999 when only 1-5 exist. Expected: Friendly error message "Task ID not found".
- **Empty Inputs**: Pressing Enter without typing a title. Expected: Validation warning "Title cannot be empty".
- **Special Characters**: Using emojis or non-ASCII characters in titles. Expected: System displays them correctly if terminal supports, or sanitized if not.

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST provide a persistent interactive menu (CLI) for user navigation.
- **FR-002**: System MUST allow adding tasks with mandatory 'title' and optional 'description'.
- **FR-003**: System MUST auto-generate unique numeric IDs for each task.
- **FR-004**: System MUST allow updating the title and description of an existing task by ID.
- **FR-005**: System MUST allow marking a task as "Complete" or "Incomplete".
- **FR-006**: System MUST allow deleting a task by its numeric ID.
- **FR-007**: System MUST display a list of all tasks including ID, Title, and a visual status indicator.
- **FR-008**: System MUST store all data in volatile memory (no file/DB persistence).

### Key Entities
- **Task**: Represents a single todo item.
  - Attributes: id (Int), title (String), description (String), is_completed (Boolean).

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: User can add a task and view it in the list in under 10 seconds of interaction.
- **SC-002**: List view clearly distinguishes between complete/incomplete tasks using distinct characters (e.g., [x] vs [ ]).
- **SC-003**: Attempting to update or delete a non-existent ID results in a graceful error message rather than a crash.
- **SC-004**: System handles at least 100 in-memory tasks without any perceptible delay in CLI response.

## Assumptions
- The application terminates when the user selects an "Exit" option from the menu.
- Since storage is in-memory, all data is lost upon closing the script.
- The UI is strictly text-based (standard out/in).
