# Tasks: System Auth Alignment

**Feature**: final-system-alignment-and-auth-fix
**Branch**: 003-system-auth-alignment
**Created**: 2026-01-06
**Status**: Draft
**Input**: Feature specification from `/specs/003-system-auth-alignment/spec.md`

## Phase 1: Setup

### Goal
Initialize project with required dependencies and configuration for Better Auth integration and security fixes.

### Tasks
- [ ] T001 Update backend/requirements.txt to include PyJWT>=2.8.0
- [ ] T002 Update frontend/package.json to ensure proper Better Auth client dependencies
- [ ] T003 [P] Create missing __init__.py files in backend/src/ directory structure

## Phase 2: Foundational

### Goal
Implement core security and library alignment changes that are prerequisites for user stories.

### Tasks
- [ ] T004 Implement password truncation to 72 bytes in backend/src/api/auth.py
- [ ] T005 Update all datetime.utcnow() calls to datetime.now(timezone.utc) in backend
- [ ] T006 Remove duplicate allow_credentials parameter in backend/src/main.py
- [ ] T007 [P] Update JWT implementation in backend to use PyJWT instead of python-jose
- [ ] T008 [P] Fix Jest config typo: moduleNameMapping to moduleNameMapper in frontend/jest.config.js
- [ ] T009 [P] Fix unescaped apostrophe in frontend/src/app/login/page.tsx (Don't to Don&apos;t)
- [ ] T010 [P] Resolve TypeScript implicit any types in frontend source files
- [ ] T011 [P] Fix ESLint violations throughout frontend codebase

## Phase 3: User Story 1 - System Access and Authentication (P1)

### Goal
Enable users to access the application and authenticate successfully without encountering errors related to authentication library mismatches.

### Independent Test Criteria
- User can register a new account without bcrypt errors
- User can log in and access authentication functionality without JWTPlugin errors
- Frontend application loads successfully with authentication available

### Tasks
- [ ] T012 [US1] Update frontend/src/lib/auth.ts to use createAuthClient instead of betterAuth
- [ ] T013 [US1] Implement jwtClient plugin in Better Auth client configuration
- [ ] T014 [US1] Create User model in backend/src/models/user.py with proper validation
- [ ] T015 [US1] Implement user registration endpoint POST /api/auth/register
- [ ] T016 [US1] Implement user login endpoint POST /api/auth/login with JWT token generation
- [ ] T017 [US1] Implement proper password hashing with bcrypt (after 72-byte truncation)
- [ ] T018 [US1] Create authentication service in backend/src/services/auth_service.py
- [ ] T019 [US1] Implement JWT token validation and verification middleware
- [ ] T020 [US1] Create frontend authentication context/provider for session management
- [ ] T021 [US1] Update frontend login page to use new auth client implementation
- [ ] T022 [US1] Update frontend signup page to use new auth client implementation
- [ ] T023 [US1] Test user registration flow with various password lengths (≤72 bytes)

## Phase 4: User Story 2 - System Stability and Reliability (P1)

### Goal
Ensure the application builds and runs without errors, providing reliable system functionality.

### Independent Test Criteria
- npm run build completes successfully with zero errors
- npx tsc --noEmit completes successfully with zero errors
- Backend /health and /docs endpoints return successful responses
- All authentication endpoints are functional

### Tasks
- [ ] T024 [US2] Implement health check endpoint GET /health with proper response format
- [ ] T025 [US2] Verify OpenAPI documentation endpoint /docs remains functional
- [ ] T026 [US2] Run full TypeScript compilation check: npx tsc --noEmit
- [ ] T027 [US2] Run frontend build process: npm run build
- [ ] T028 [US2] Implement authentication logout endpoint POST /api/auth/logout
- [ ] T029 [US2] Create system status service to track health metrics
- [ ] T030 [US2] Add error handling middleware for consistent error responses
- [ ] T031 [US2] Verify all API endpoints return proper status codes and messages
- [ ] T032 [US2] Test complete authentication flow: register → login → access protected → logout

## Phase 5: User Story 3 - Development Workflow Continuity (P2)

### Goal
Ensure frontend and backend systems work seamlessly together without library version conflicts.

### Independent Test Criteria
- Frontend components properly interact with backend APIs without library mismatch errors
- No authentication or CORS-related errors during API communication
- All endpoints function correctly with aligned libraries

### Tasks
- [ ] T033 [US3] Reconcile TaskQueryProvider and TaskProvider in frontend application
- [ ] T034 [US3] Update frontend to use consistent React Query hooks for task management
- [ ] T035 [US3] Implement GET /api/users/me endpoint for current user information
- [ ] T036 [US3] Implement PUT /api/users/me endpoint for user profile updates
- [ ] T037 [US3] Create user service in backend/src/services/user_service.py
- [ ] T038 [US3] Update frontend components to use correct auth hooks and providers
- [ ] T039 [US3] Implement proper CORS configuration for cross-origin requests
- [ ] T040 [US3] Test API communication between frontend and backend without errors
- [ ] T041 [US3] Verify session management works correctly with httpOnly cookies
- [ ] T042 [US3] Implement proper error handling for API communication failures

## Phase 6: Polish & Cross-Cutting Concerns

### Goal
Finalize implementation with security, performance, and quality improvements.

### Tasks
- [ ] T043 Implement JWT token refresh capability with 24-hour expiration
- [ ] T044 Add proper logging for authentication events and security monitoring
- [ ] T045 Implement rate limiting for authentication endpoints to prevent abuse
- [ ] T046 Add comprehensive validation for all API request parameters
- [ ] T047 Update documentation with new authentication flow and API endpoints
- [ ] T048 Perform security audit of authentication implementation
- [ ] T049 Test performance: ensure authentication requests complete under 500ms
- [ ] T050 Run complete end-to-end test: signup → login → create task → verify → logout

## Dependencies

### User Story Completion Order
1. **User Story 1** (P1) - System Access and Authentication: Foundation for all other functionality
2. **User Story 2** (P1) - System Stability and Reliability: Verification of stable operation
3. **User Story 3** (P2) - Development Workflow Continuity: Enhanced functionality and integration

### Critical Path Dependencies
- T004 (password truncation) must complete before T015 (registration endpoint)
- T007 (JWT implementation) must complete before T016 (login endpoint)
- T012 (auth client update) must complete before frontend login/signup pages (T020, T021)
- T033 (provider reconciliation) must complete before other frontend components

## Parallel Execution Examples

### User Story 1 Parallel Tasks
- T014 (User model) and T018 (Auth service) can run in parallel
- T020 (Auth context) and T021/T022 (Frontend pages) can run in parallel
- T015 (Registration) and T016 (Login) endpoints can be developed in parallel

### User Story 2 Parallel Tasks
- T024 (Health endpoint) and T025 (Docs verification) can run in parallel
- T026 (TypeScript check) and T027 (Build process) can run in parallel

### User Story 3 Parallel Tasks
- T035 (GET /users/me) and T036 (PUT /users/me) can run in parallel
- T038 (Frontend updates) and T040 (API communication test) can run in parallel

## Implementation Strategy

### MVP Scope (User Story 1 Only)
- Implement basic user registration with 72-byte password truncation
- Implement basic user login with JWT token generation
- Update frontend auth client to use createAuthClient pattern
- Verify frontend loads without JWTPlugin errors
- Complete authentication flow: register → login → basic access

### Incremental Delivery
1. **MVP**: User Story 1 - Basic authentication functionality
2. **Phase 2**: User Story 2 - System stability and build verification
3. **Phase 3**: User Story 3 - Enhanced integration and workflow
4. **Polish**: Security, performance, and quality improvements