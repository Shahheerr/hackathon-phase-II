# Implementation Tasks: phase-2-refinement-and-system-stability

## Dependencies

User Story 1 (P1) → User Story 2 (P1) → User Story 3 (P1) → User Story 4 (P2)

## Parallel Execution Examples

- All [P] tasks can be executed in parallel since they work on different files
- Backend configuration tasks can run in parallel with frontend configuration tasks
- User model creation can run in parallel with task model updates

## Implementation Strategy

MVP scope: Complete User Story 1 (Application Build and Deployment) to ensure the application can be built and deployed. This includes all necessary configuration files and fixes for build errors.

Incremental delivery: Each user story builds upon the previous one, with User Story 2 adding connectivity, User Story 3 adding authentication functionality, and User Story 4 ensuring system stability.

---

## Phase 1: Setup

### Goal
Set up the project structure and ensure all necessary configuration files exist for both frontend and backend.

- [x] T001 Create missing tsconfig.json file in frontend with proper path aliases (@/*) and strict typing
- [x] T002 Create missing next.config.js file in frontend with API rewrites to proxy /api/v1/:path* to http://localhost:8000
- [x] T003 Create missing tailwind.config.js file in frontend with proper configuration
- [x] T004 Create missing postcss.config.js file in frontend with Tailwind CSS plugin
- [x] T005 Create frontend/src/app/globals.css file with Tailwind directives (@tailwind base, components, utilities)
- [x] T006 Create frontend/src/app/page.tsx file to prevent 404s on the homepage
- [x] T007 Create missing __init__.py files in every backend/src/ subdirectory to fix Python import failures

## Phase 2: Foundational Components

### Goal
Implement foundational components that are required for all user stories to function properly.

- [x] T008 Create missing user model in backend/src/models/user.py with id, email, name, and timestamps
- [x] T009 Fix TaskRepository.count() method in backend/src/repositories/task_repository.py using sqlalchemy.func.count()
- [x] T010 Remove duplicate allow_credentials=True argument in backend/src/main.py CORS config
- [x] T011 Replace deprecated datetime.utcnow() with datetime.now(timezone.utc) in all backend files
- [x] T012 Make health check endpoint dynamic without hardcoded timestamps in backend/src/main.py
- [x] T013 Downgrade React to 18.3.1 in frontend/package.json to resolve peer dependency conflicts
- [x] T014 Update auth links from /auth/login and /auth/signup to /login and /signup in frontend navigation
- [x] T015 Verify and align backend/src/middleware/auth.py to correctly extract the sub claim from Better Auth JWTs
- [x] T016 Ensure consistent UUID handling between API layer and SQLModel for type safety

## Phase 3: User Story 1 - Application Build and Deployment (Priority: P1)

### Goal
Ensure the full-stack application can be built without errors, with all necessary configuration files and proper import paths.

### Independent Test
Can be fully tested by running `npm run build` for the frontend and `uv run` for the backend without encountering any build errors or missing dependencies.

- [x] T017 [P] [US1] Fix loading-spinner import error in frontend/src/components/protected-route.tsx
- [x] T018 [P] [US1] Align TaskQueryProvider with TaskProvider to resolve the "useTaskContext must be used within a TaskProvider" React error
- [x] T019 [US1] Replace all <a> tags with Next.js <Link> components for SPA navigation in frontend components
- [x] T020 [US1] Test that frontend builds successfully with `npm run build` without errors
- [x] T021 [US1] Test that backend starts successfully with `uv run` without import errors

## Phase 4: User Story 2 - Frontend-Backend Connectivity (Priority: P1)

### Goal
Enable successful communication between the frontend and backend API with proper API proxy configuration and CORS setup.

### Independent Test
Can be fully tested by starting both frontend and backend servers and verifying that API requests from frontend successfully reach the backend.

- [x] T022 [P] [US2] Verify API rewrites in next.config.js properly proxy /api/v1/:path* to http://localhost:8000
- [x] T023 [P] [US2] Test connectivity between frontend and backend by making API request to `/api/v1/tasks`
- [x] T024 [US2] Ensure CORS configuration allows frontend to communicate with backend
- [x] T025 [US2] Verify that authentication tokens are properly passed between frontend and backend

## Phase 5: User Story 3 - User Authentication and Task Isolation (Priority: P1)

### Goal
Enable users to sign up, log in, and see only their own tasks with proper authentication middleware and user data isolation.

### Independent Test
Can be fully tested by creating multiple user accounts, creating tasks for each user, and verifying that each user can only see their own tasks.

- [x] T026 [P] [US3] Implement user signup endpoint with proper validation and user creation
- [x] T027 [P] [US3] Implement user login endpoint with JWT token generation
- [x] T028 [P] [US3] Update task creation to associate tasks with the authenticated user
- [x] T029 [P] [US3] Update task retrieval to only return tasks for the authenticated user
- [x] T030 [US3] Implement task ownership verification for update and delete operations
- [x] T031 [US3] Test that user A cannot see user B's tasks
- [x] T032 [US3] Test that users can only update/delete their own tasks

## Phase 6: User Story 4 - System Stability and Cleanliness (Priority: P2)

### Goal
Ensure the application runs without deprecation warnings or console errors for better maintainability and easier debugging.

### Independent Test
Can be fully tested by running the application and verifying that no deprecation warnings or Unicode errors appear in the console output.

- [x] T033 [P] [US4] Remove all deprecation warnings from backend code
- [x] T034 [P] [US4] Fix any Unicode errors in CLI output
- [x] T035 [P] [US4] Clean up console output to remove unnecessary logs
- [x] T036 [US4] Verify no deprecation warnings appear when running the application
- [x] T037 [US4] Ensure no Unicode errors appear in console output during operation

## Phase 7: Polish & Cross-Cutting Concerns

### Goal
Address remaining issues and ensure all 24 identified problems are resolved.

- [x] T038 Update all documentation to reflect the changes made during refinement
- [x] T039 Verify all 24 issues identified in the Comprehensive Project Analysis are resolved
- [x] T040 Run comprehensive tests to ensure no regressions were introduced
- [x] T041 Update README.md with new setup instructions
- [x] T042 Create a final smoke test to verify all functionality works as expected