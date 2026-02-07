---

description: "Task list for Authentication & API Security implementation"
---

# Tasks: Authentication & API Security

**Input**: Design documents from `/specs/2-auth-security/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Full-stack**: `frontend/src/`, `backend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume full-stack - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create frontend directory structure per implementation plan in frontend/
- [X] T002 Create backend directory structure per implementation plan in backend/
- [X] T003 [P] Initialize frontend project with Next.js and Better Auth dependencies in frontend/package.json
- [X] T004 [P] Initialize backend project with FastAPI, python-jose, and SQLModel dependencies in backend/requirements.txt
- [X] T005 [P] Configure linting and formatting tools (ESLint, Prettier, black, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T006 Setup database schema and migrations framework in backend/src/models/database.py
- [X] T007 [P] Create base models/entities that all stories depend on in backend/src/models/user.py
- [X] T008 [P] Setup frontend authentication configuration in frontend/pages/api/auth/[...nextauth].js
- [X] T009 Create backend JWT utilities in backend/src/auth/jwt_handler.py
- [X] T010 Create backend security dependencies in backend/src/api/deps.py
- [X] T011 Configure environment variables for JWT signing in backend/.env
- [X] T012 Configure environment variables for Better Auth in frontend/.env.local

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Secure User Authentication (Priority: P1) 🎯 MVP

**Goal**: Enable users to securely sign up and sign in to the Todo application using Better Auth, with JWT tokens issued upon successful authentication

**Independent Test**: The system can successfully register a new user via Better Auth, issue a JWT token, and allow the user to access protected endpoints using that token.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T013 [P] [US1] Contract test for POST /api/auth/login in backend/tests/test_auth.py
- [ ] T014 [P] [US1] Contract test for POST /api/auth/signup in backend/tests/test_auth.py
- [ ] T015 [P] [US1] Integration test for user authentication flow in backend/tests/test_auth.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Implement Better Auth configuration in frontend/pages/api/auth/[...nextauth].js
- [X] T017 [US1] Implement signup page in frontend/pages/signup.js
- [X] T018 [US1] Implement login page in frontend/pages/login.js
- [X] T019 [US1] Implement JWT token retrieval after authentication in frontend/utils/auth.js
- [X] T020 [US1] Implement JWT token storage in frontend/utils/auth.js
- [X] T021 [US1] Implement JWT token issuance on login/signup in backend/src/auth/jwt_handler.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Secure API Access (Priority: P2)

**Goal**: Allow users to access their Todo data through the API using their JWT token, with the system verifying the token and ensuring the user can only access their own data

**Independent Test**: The system accepts a valid JWT token from the frontend, verifies it, and allows access only to resources belonging to the authenticated user.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US2] Contract test for GET /api/{user_id}/tasks with valid JWT in backend/tests/test_auth.py
- [ ] T023 [P] [US2] Contract test for GET /api/{user_id}/tasks with invalid JWT in backend/tests/test_auth.py
- [ ] T024 [P] [US2] Integration test for JWT verification in backend/tests/test_auth.py

### Implementation for User Story 2

- [X] T025 [P] [US2] Implement JWT verification utility in backend/src/auth/security.py
- [X] T026 [US2] Implement security dependency for token validation in backend/src/api/deps.py
- [X] T027 [US2] Update API endpoints to require JWT authentication in backend/src/api/main.py
- [X] T028 [US2] Implement token extraction from Authorization header in backend/src/auth/security.py
- [X] T029 [US2] Add JWT token attachment to API requests in frontend/utils/auth.js
- [X] T030 [US2] Add error handling for authentication failures in frontend/utils/auth.js

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - User-Scope Enforcement (Priority: P3)

**Goal**: Prevent cross-user data access by validating that the user_id in the route matches the user_id in the JWT token

**Independent Test**: The system compares the user_id in the API route with the user_id decoded from the JWT token and rejects requests where they don't match.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US3] Contract test for route user_id vs token user_id validation in backend/tests/test_auth.py
- [ ] T032 [P] [US3] Integration test for cross-user access prevention in backend/tests/test_auth.py
- [ ] T033 [P] [US3] Integration test for valid user-scoped access in backend/tests/test_auth.py

### Implementation for User Story 3

- [X] T034 [P] [US3] Implement user_id comparison utility in backend/src/auth/security.py
- [X] T035 [US3] Update security dependency to enforce user_id matching in backend/src/api/deps.py
- [X] T036 [US3] Add validation to all user-scoped endpoints in backend/src/api/main.py
- [X] T037 [US3] Implement proper error responses for unauthorized access in backend/src/api/main.py
- [X] T038 [US3] Add frontend handling for 403 Forbidden responses in frontend/utils/auth.js

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T039 [P] Documentation updates in docs/
- [ ] T040 Code cleanup and refactoring
- [ ] T041 Performance optimization across all stories
- [ ] T042 [P] Additional unit tests (if requested) in backend/tests/ and frontend/tests/
- [ ] T043 Security hardening
- [ ] T044 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for POST /api/auth/login in backend/tests/test_auth.py"
Task: "Contract test for POST /api/auth/signup in backend/tests/test_auth.py"
Task: "Integration test for user authentication flow in backend/tests/test_auth.py"

# Launch all components for User Story 1 together:
Task: "Implement Better Auth configuration in frontend/pages/api/auth/[...nextauth].js"
Task: "Implement signup page in frontend/pages/signup.js"
Task: "Implement login page in frontend/pages/login.js"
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

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Add User Story 1 → Test independently → Deploy/Demo (MVP!)
   - Add User Story 2 → Test independently → Deploy/Demo
   - Add User Story 3 → Test independently → Deploy/Demo
3. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence