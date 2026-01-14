# Tasks: Fix Authentication and State Management Errors

**Feature**: Fix Authentication and State Management Errors
**Branch**: `004-fix-auth-errors`
**Generated**: 2026-01-07
**Input**: `/specs/004-fix-auth-errors/spec.md`, `/specs/004-fix-auth-errors/plan.md`

## Implementation Strategy

This implementation will fix authentication and state management errors in the full-stack web application. The approach is to fix the critical issues first, starting with backend authentication endpoints, followed by frontend state management, then implementing tests to ensure functionality. The tasks are organized to deliver an MVP with working signup and login functionality first, followed by protected page access.

**MVP Scope**: Complete User Story 1 (Signup) and User Story 2 (Login) to enable basic authentication flow.

## Dependencies

- User Story 1 (Signup) must be completed before User Story 2 (Login) can be fully tested
- User Story 2 (Login) must be completed before User Story 3 (Protected Pages) can be fully tested
- Foundational tasks (TypeScript/ESLint fixes) should be completed before user story-specific tasks

## Parallel Execution Examples

Each user story contains tasks that can be worked on in parallel:
- **User Story 1**: Backend signup endpoint (T010-T015) can be developed in parallel with frontend signup form fixes (T020-T025)
- **User Story 2**: Backend login endpoint (T030-T035) can be developed in parallel with frontend login form fixes (T040-T045)
- **User Story 3**: Frontend auth state management (T050-T055) can be developed in parallel with protected route fixes (T060-T065)

---

## Phase 1: Setup

**Goal**: Prepare development environment and establish baseline for authentication fixes

- [X] T001 Create frontend test directory structure at `frontend/tests/unit/`
- [X] T002 Create backend test directory structure at `backend/tests/unit/`
- [X] T003 [P] Set up Jest configuration for frontend authentication tests in `frontend/jest.config.js`
- [X] T004 [P] Set up pytest configuration for backend authentication tests in `backend/pytest.ini`

---

## Phase 2: Foundational Fixes

**Goal**: Resolve underlying technical issues that block all user stories

- [X] T005 Fix TypeScript compilation errors in auth-related files (`src/contexts/auth-context.tsx`, `src/app/page.tsx`)
- [X] T006 [P] Resolve ESLint error for 'any' type in `src/app/page.tsx` line 8
- [X] T007 [P] Update type definitions to match better-auth API in auth context files
- [X] T008 [P] Verify backend dependencies for bcrypt password length handling

---

## Phase 3: User Story 1 - Anonymous User Can Successfully Sign Up (Priority: P1)

**Goal**: Enable users to create accounts without encountering errors

**Independent Test**: Navigate to the signup page, fill in valid credentials, and successfully create an account without receiving a 500 server error.

- [X] T010 [US1] Fix backend signup endpoint to handle bcrypt password length issues (max 72 bytes) in `backend/src/api/auth.py`
- [X] T011 [P] [US1] Add proper error handling to signup endpoint for meaningful error messages in `backend/src/api/auth.py`
- [X] T012 [P] [US1] Implement password validation/truncation before hashing in `backend/src/services/auth_service.py`
- [X] T013 [P] [US1] Update User model validation rules for password handling in `backend/src/models/user.py`
- [X] T014 [P] [US1] Add bcrypt password length validation to signup request schema in `backend/src/schemas/user.py`
- [X] T015 [P] [US1] Test backend signup endpoint with various password lengths in `backend/tests/unit/test_auth_api.py`
- [X] T020 [US1] Fix Jotai/Better-Auth integration in signup form component in `frontend/src/app/(auth)/signup/page.tsx`
- [X] T021 [P] [US1] Update signup form to handle backend error responses properly in `frontend/src/app/(auth)/signup/page.tsx`
- [X] T022 [P] [US1] Add frontend validation for password length matching backend limits in `frontend/src/app/(auth)/signup/page.tsx`
- [X] T023 [P] [US1] Test signup form submission with various password lengths in `frontend/tests/unit/test-signup-form.tsx`
- [X] T024 [P] [US1] Update signup page UI to show proper error messages in `frontend/src/app/(auth)/signup/page.tsx`
- [X] T025 [P] [US1] Verify signup form integration with better-auth in `frontend/src/hooks/use-auth.tsx`

---

## Phase 4: User Story 2 - Anonymous User Can Successfully Log In (Priority: P1)

**Goal**: Enable existing users to authenticate successfully

**Independent Test**: Navigate to the login page after account creation, enter valid credentials, and successfully authenticate.

- [X] T030 [US2] Verify backend login endpoint handles user authentication properly in `backend/src/api/auth.py`
- [X] T031 [P] [US2] Add proper error handling to login endpoint for authentication failures in `backend/src/api/auth.py`
- [X] T032 [P] [US2] Update login request schema validation in `backend/src/schemas/auth.py`
- [X] T033 [P] [US2] Test backend login endpoint with valid/invalid credentials in `backend/tests/unit/test_auth_api.py`
- [X] T034 [P] [US2] Implement JWT token validation logic in `backend/src/services/auth_service.py`
- [X] T035 [P] [US2] Add session management to login response in `backend/src/api/auth.py`
- [X] T040 [US2] Fix Jotai/Better-Auth integration in login form component in `frontend/src/app/(auth)/login/page.tsx`
- [X] T041 [P] [US2] Update login form to handle authentication responses properly in `frontend/src/app/(auth)/login/page.tsx`
- [X] T042 [P] [US2] Test login form submission with valid/invalid credentials in `frontend/tests/unit/test-login-form.tsx`
- [X] T043 [P] [US2] Update login page UI to show proper error messages in `frontend/src/app/(auth)/login/page.tsx`
- [X] T044 [P] [US2] Verify login form integration with better-auth in `frontend/src/hooks/use-auth.tsx`
- [X] T045 [P] [US2] Add login form validation for email/password format in `frontend/src/app/(auth)/login/page.tsx`

---

## Phase 5: User Story 3 - Authenticated User Can Access Protected Pages (Priority: P1)

**Goal**: Enable authenticated users to access protected content without runtime errors

**Independent Test**: Log in and then navigate to the homepage and tasks dashboard without encountering "atom.read is not a function" errors.

- [X] T050 [US3] Fix Jotai/Better-Auth integration in protected route component in `frontend/src/components/protected-route.tsx`
- [X] T051 [P] [US3] Replace incorrect useAtomValue usage with proper useBetterSession hook in `frontend/src/components/protected-route.tsx`
- [X] T052 [P] [US3] Update session state management in protected route to use correct hook in `frontend/src/components/protected-route.tsx`
- [X] T053 [P] [US3] Test protected route behavior with authenticated/unauthenticated users in `frontend/tests/unit/test-protected-route.tsx`
- [X] T054 [P] [US3] Add proper loading states for session checking in `frontend/src/components/protected-route.tsx`
- [X] T055 [P] [US3] Implement error handling for session validation failures in `frontend/src/components/protected-route.tsx`
- [X] T060 [US3] Fix Jotai/Better-Auth integration in homepage component in `frontend/src/app/page.tsx`
- [X] T061 [P] [US3] Replace incorrect useAtomValue usage with proper useBetterSession hook in `frontend/src/app/page.tsx`
- [X] T062 [P] [US3] Update homepage session state management to use correct hook in `frontend/src/app/page.tsx`
- [X] T063 [P] [US3] Fix Jotai/Better-Auth integration in tasks dashboard component in `frontend/src/app/dashboard/tasks/page.tsx`
- [X] T064 [P] [US3] Replace incorrect useAtomValue usage with proper useBetterSession hook in `frontend/src/app/dashboard/tasks/page.tsx`
- [X] T065 [P] [US3] Update tasks dashboard session state management to use correct hook in `frontend/src/app/dashboard/tasks/page.tsx`
- [X] T066 [P] [US3] Test homepage access with authenticated users in `frontend/tests/unit/test-homepage.tsx`
- [X] T067 [P] [US3] Test tasks dashboard access with authenticated users in `frontend/tests/unit/test-tasks-page.tsx`

---

## Phase 6: Polish & Cross-Cutting Concerns

**Goal**: Complete implementation with tests and verification

- [X] T080 [P] Create comprehensive integration tests for signup → login → protected access flow in `backend/tests/integration/test_auth_flow.py`
- [X] T081 [P] Create comprehensive frontend integration tests for auth flow in `frontend/tests/integration/test-auth-flow.tsx`
- [X] T082 [P] Update documentation for authentication API endpoints in `docs/auth-api.md`
- [X] T083 [P] Add error boundary components to handle auth-related JavaScript errors gracefully in `frontend/src/components/error-boundary.tsx`
- [X] T084 [P] Run full TypeScript compilation to verify all type errors are resolved
- [X] T085 [P] Run ESLint to verify all 'any' type errors are resolved
- [X] T086 [P] Execute end-to-end test of signup → login → protected page access
- [X] T087 [P] Verify all functional requirements (FR-001 through FR-009) are satisfied
- [X] T088 [P] Verify all success criteria (SC-001 through SC-007) are met
- [X] T089 [P] Update README with authentication troubleshooting guide in `README.md`
- [X] T090 [P] Clean up any temporary debugging code or comments added during fixes