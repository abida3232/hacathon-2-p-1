---
description: "Task list for implementing the Todo App Phase I"
---

# Tasks: Todo App Phase I

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: Single file at repository root
- Paths shown below assume single file implementation

<!--
  ============================================================================
  IMPLEMENTATION: Actual tasks for Todo App Phase I implementation
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create single file todo.py with basic structure and main function
- [ ] T002 Initialize basic menu loop structure with welcome message
- [ ] T003 Set up imports for required standard libraries (os, sys, json if needed)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create in-memory task storage as empty list in global scope
- [ ] T005 Create Task data structure (dictionary with id, description, completed)
- [ ] T006 Implement auto-incrementing ID mechanism that doesn't reuse deleted IDs

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks and view them with status indicators

**Independent Test**: Can be fully tested by adding a task and viewing the list to confirm it appears with an incomplete status indicator

### Implementation for User Story 1

- [ ] T007 [P] [US1] Implement add_task function that accepts description and creates task with auto-incremented ID
- [ ] T008 [US1] Implement view_tasks function that displays all tasks with numbered list and status indicators
- [ ] T009 [US1] Add menu option 1 to trigger add_task functionality
- [ ] T010 [US1] Add menu option 2 to trigger view_tasks functionality
- [ ] T011 [US1] Connect menu options to their respective functions in the main loop

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Allow users to mark tasks as complete and toggle them back to incomplete

**Independent Test**: Can be fully tested by marking a task as complete and viewing the list to confirm status change

### Implementation for User Story 2

- [ ] T012 [P] [US2] Implement mark_complete function that finds task by number and sets completed to True
- [ ] T013 [P] [US2] Implement mark_incomplete function that finds task by number and sets completed to False
- [ ] T014 [US2] Add menu option 3 to trigger mark_complete functionality
- [ ] T015 [US2] Connect menu option 3 to mark_complete function in the main loop

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 4 - Menu Navigation (Priority: P1)

**Goal**: Provide clear menu navigation with numbered options that handles user input properly

**Independent Test**: Can be tested by navigating through all menu options without crashes

### Implementation for User Story 4

- [ ] T016 [P] [US4] Implement clean menu display with numbered options (1=Add, 2=View, 3=Complete, 5=Exit)
- [ ] T017 [US4] Implement input validation to handle non-numeric menu inputs gracefully
- [ ] T018 [US4] Implement range validation to handle out-of-range menu inputs gracefully
- [ ] T019 [US4] Add clear screen functionality between menu interactions using os module
- [ ] T020 [US4] Implement option 5 to exit the application cleanly

**Checkpoint**: Menu navigation is fully functional with proper input validation

---

## Phase 6: User Story 3 - Delete Tasks (Priority: P2)

**Goal**: Allow users to remove tasks from their todo list when they are no longer needed

**Independent Test**: Can be fully tested by deleting a task and viewing the list to confirm it's gone

### Implementation for User Story 3

- [ ] T021 [P] [US3] Implement delete_task function that removes task by number and preserves other IDs
- [ ] T022 [US3] Add menu option 4 to trigger delete_task functionality
- [ ] T023 [US3] Connect menu option 4 to delete_task function in the main loop

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T024 Error handling for empty task list when trying to view/complete/delete (US1, US2, US3)
- [ ] T025 Input validation for invalid task numbers (too high, negative, non-numeric) (US1, US2, US3)
- [ ] T026 Handling of very long task descriptions (US1)
- [ ] T027 Graceful handling of Ctrl+C interruption (US4)
- [ ] T028 Validation for non-empty task descriptions during add (US1)
- [ ] T029 Clean error messages that return user to main menu (US1, US2, US3, US4)
- [ ] T030 Run quickstart.md validation to ensure all functionality works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US4 but should be independently testable

### Within Each User Story

- Core implementation before integration
- User Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- All tasks within User Story 1 marked [P] can run in parallel
- All tasks within User Story 2 marked [P] can run in parallel

---

## Implementation Strategy

### MVP First (User Stories 1, 2, and 4)
1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 (Add and View Tasks)
4. Complete Phase 4: User Story 2 (Mark Complete/Incomplete)
5. Complete Phase 5: User Story 4 (Menu Navigation)
6. **STOP and VALIDATE**: Test core functionality independently
7. Deploy/demo if ready

### Add User Story 3
1. Complete Phase 6: User Story 3 (Delete Tasks)
2. Test all functionality together

### Polish Phase
1. Complete Phase N: Polish & Cross-Cutting Concerns
2. Final validation

---