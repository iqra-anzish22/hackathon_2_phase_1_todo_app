---

description: "Task list template for feature implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Unit tests are included per user request for "Quality: unit tests for all features"

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure from plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (src/, tests/, models/, services/, fixtures/)
- [x] T002 Initialize Python 3.13+ project with UV environment
- [x] T003 [P] Configure pytest for unit testing

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 [P] Create Task model in src/models/task.py (dataclass with id, title, description, is_complete)
- [x] T005 [P] Create custom exceptions in src/services/exceptions.py (TaskNotFoundError, ValidationError)
- [x] T006 [P] Implement task manager skeleton in src/services/task_manager.py (in-memory list structure)
- [x] T007 Implement console UI skeleton in src/services/console_ui.py (menu system structure)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Create new tasks with title/description and view all tasks with their status

**Independent Test**: Can add multiple tasks and verify they appear correctly in task list

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Create test fixtures in tests/fixtures/task_fixtures.py (sample task data)
- [ ] T009 [P] [US1] Write unit tests for Task model in tests/unit/test_task.py (dataclass validation, __str__ method, field attributes)
- [ ] T010 [P] [US1] Write unit tests for add_task in tests/unit/test_task_manager.py (FR-001, FR-002, FR-003 - validate title, auto-increment ID, default status)
- [ ] T011 [P] [US1] Write unit tests for get_all_tasks in tests/unit/test_task_manager.py (FR-004, FR-005 - return list, format display)
- [ ] T012 [P] [US1] Write unit tests for console UI add flow in tests/unit/test_console_ui.py (mock input/output, prompt handling)

### Implementation for User Story 1

- [ ] T013 [US1] Implement add_task method in src/services/task_manager.py (title validation, auto-increment ID, append to list)
- [ ] T014 [US1] Implement get_all_tasks method in src/services/task_manager.py (return list of tasks)
- [ ] T015 [US1] Implement console add task flow in src/services/console_ui.py (prompt for title and optional description)
- [ ] T016 [US1] Implement console view tasks flow in src/services/console_ui.py (format tasks with status, handle empty list)
- [ ] T017 [US1] Integrate add and view with main menu in src/services/console_ui.py (menu options 1 and 2)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Mark tasks as complete or incomplete to track progress

**Independent Test**: Add tasks, mark them complete/incomplete, and verify status updates correctly

### Tests for User Story 2 ⚠️

- [x] T018 [P] [US2] Write unit tests for mark_complete in tests/unit/test_task_manager.py (FR-009 - change status to True)
- [x] T019 [P] [US2] Write unit tests for mark_incomplete in tests/unit/test_task_manager.py (FR-009 - change status to False)
- [x] T020 [P] [US2] Write unit tests for console UI mark flow in tests/unit/test_console_ui.py (mock input/output, status toggle)

### Implementation for User Story 2

- [x] T021 [US2] Implement mark_complete method in src/services/task_manager.py (validate task ID, set is_complete=True)
- [x] T022 [US2] Implement mark_incomplete method in src/services/task_manager.py (validate task ID, set is_complete=False)
- [x] T023 [US2] Implement console mark complete flow in src/services/console_ui.py (prompt for task ID, update status)
- [x] T024 [US2] Implement console mark incomplete flow in src/services/console_ui.py (prompt for task ID, update status)
- [x] T025 [US2] Integrate mark complete/incomplete with main menu in src/services/console_ui.py (menu options 5 and 6)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Tasks (Priority: P3)

**Goal**: Modify task title and/or description to correct errors or add information

**Independent Test**: Add a task, modify its title/description, and verify changes persist

### Tests for User Story 3 ⚠️

- [x] T026 [P] [US3] Write unit tests for update_task in tests/unit/test_task_manager.py (FR-006, FR-007 - selective field updates)
- [x] T027 [P] [US3] Write unit tests for console UI update flow in tests/unit/test_console_ui.py (mock input/output, selective updates)
- [x] T028 [P] [US3] Write unit tests for edge cases in tests/unit/test_task_manager.py (non-existent ID, empty fields, length validation)

### Implementation for User Story 3

- [x] T029 [US3] Implement update_task method in src/services/task_manager.py (validate task ID, update title/description selectively, validate lengths)
- [x] T030 [US3] Implement console update task flow in src/services/console_ui.py (prompt for ID, title, description; handle empty inputs)
- [x] T031 [US3] Add validation messages for update operations in src/services/console_ui.py (FR-010 error messages)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Remove tasks no longer needed to keep task list clean

**Independent Test**: Add tasks, delete them, and verify they're removed from task list

### Tests for User Story 4 ⚠️

- [x] T032 [P] [US4] Write unit tests for delete_task in tests/unit/test_task_manager.py (FR-008 - remove task, handle non-existent ID)
- [x] T033 [P] [US4] Write unit tests for console UI delete flow in tests/unit/test_console_ui.py (mock input/output, confirmation)
- [x] T034 [P] [US4] Write unit tests for ID validation in tests/unit/test_task_manager.py (FR-011 - TaskNotFoundError)

### Implementation for User Story 4

- [x] T035 [US4] Implement delete_task method in src/services/task_manager.py (validate task ID, remove from list)
- [x] T036 [US4] Implement console delete task flow in src/services/console_ui.py (prompt for task ID, delete confirmation)
- [x] T037 [US4] Integrate delete task with main menu in src/services/console_ui.py (menu option 4)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T038 [P] Create main entry point in src/main.py (import and run console UI)
- [x] T039 [P] Add validation for empty task list view in src/services/console_ui.py (display "No tasks" message)
- [x] T040 [P] Add validation for non-existent task IDs across operations in src/services/console_ui.py (FR-011 error messages)
- [x] T041 [P] Add length validation for titles and descriptions in src/services/task_manager.py (max 100/500 characters)
- [x] T042 Code cleanup and PEP8 compliance (flake8 check, format with black if needed)
- [x] T043 Run all unit tests and ensure 100% pass rate (pytest tests/)
- [x] T044 Update README.md with setup and usage instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if team capacity allows)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on Task model and manager (shares from US1), but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on Task model and manager (shares from US1/US2), but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Depends on Task model and manager (shares from US1/US2/US3), but independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation (TDD approach)
- Foundational models (Task, exceptions) before story-specific services
- Services before console UI flows
- Console UI flows before menu integration
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1**: T002 and T003 can run in parallel (environment setup)
- **Phase 2**: T004, T005, T006, T007 can all run in parallel (different files)
- **Phase 3 (US1)**: T008, T009, T010, T011, T012 can all run in parallel (all test files)
- **Phase 4 (US2)**: T018, T019, T020 can all run in parallel (all test files)
- **Phase 5 (US3)**: T026, T027, T028 can all run in parallel (all test files)
- **Phase 6 (US4)**: T032, T033, T034 can all run in parallel (all test files)
- **Phase 7**: T038, T039, T040, T041 can all run in parallel (different files)
- **Across Stories**: Once Foundational complete, multiple developers can work on different user stories in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Create test fixtures in tests/fixtures/task_fixtures.py"
Task: "Write unit tests for Task model in tests/unit/test_task.py"
Task: "Write unit tests for add_task in tests/unit/test_task_manager.py"
Task: "Write unit tests for get_all_tasks in tests/unit/test_task_manager.py"
Task: "Write unit tests for console UI add flow in tests/unit/test_console_ui.py"

# Once tests written and failing, implement:
Task: "Implement add_task method in src/services/task_manager.py"
Task: "Implement get_all_tasks method in src/services/task_manager.py"

# Then implement UI flows (depends on manager):
Task: "Implement console add task flow in src/services/console_ui.py"
Task: "Implement console view tasks flow in src/services/console_ui.py"
Task: "Integrate add and view with main menu in src/services/console_ui.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Complete Phase 7: Polish
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add and View Tasks)
   - Developer B: User Story 2 (Mark Complete/Incomplete)
   - Developer C: User Story 3 (Update Tasks)
   - Developer D: User Story 4 (Delete Tasks)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability (US1, US2, US3, US4)
- Each user story should be independently completable and testable
- Verify tests fail before implementing (TDD approach)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Task FR references map to functional requirements in spec.md
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 44
**By Phase**:
- Phase 1 (Setup): 3 tasks
- Phase 2 (Foundational): 4 tasks
- Phase 3 (US1 - MVP): 10 tasks
- Phase 4 (US2): 8 tasks
- Phase 5 (US3): 8 tasks
- Phase 6 (US4): 6 tasks
- Phase 7 (Polish): 7 tasks

**By Type**:
- Test tasks: 17
- Implementation tasks: 27

**Parallel Opportunities**: 18 tasks marked [P] can run in parallel within their phases
