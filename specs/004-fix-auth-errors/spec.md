# Feature Specification: Fix Authentication and State Management Errors

**Feature Branch**: `004-fix-auth-errors`
**Created**: 2026-01-07
**Status**: Draft
**Input**: User description: "fix the problems and errors which is occur while testing the project. cs    GET    ✅ PASS    Swagger UI loads
/api/v1/signup    POST    ❌ FAIL (500)    Internal server error
/api/v1/login    POST    ❌ FAIL    Failed due to no user signup
Frontend Page Tests
Page    Status    Notes
Homepage (/)    ❌ FAIL    Blank page - atom.read is not a function error
Login (/login)    ⚠ PARTIAL    Page renders but login fails with error
Signup (/signup)    ⚠ PARTIAL    Page renders but signup fails with 500
Tasks (/tasks)    ❌ FAIL    Runtime error - same Jotai issue
❌ Critical Problems Identified
Problem 1: Jotai/Auth State Management Error
Severity: 🔴 CRITICAL

Location: src/components/protected-route.tsx line 15, src/app/page.tsx
Error: TypeError: atom.read is not a function
Cause: useBetterSession is being passed to useAtomValue() from Jotai, but it's not a valid Jotai atom.
Impact: Homepage and tasks dashboard are completely broken
How to Fix: The useBetterSession hook from better-auth should be used directly, not passed to useAtomValue():

typescript
// Wrong:
const sessionData = useAtomValue(useBetterSession as any);
// Correct:
const { data: sessionData, isPending } = useBetterSession();
Problem 2: Auth API Signup Returns 500
Severity: 🔴 CRITICAL

Location: Frontend signup → Backend auth endpoint
Error: 500 Internal Server Error on signup attempt
Impact: Users cannot create accounts
How to Fix: Check backend logs for the specific error. Previous tests showed a bcrypt password length issue.

Problem 3: TypeScript Compilation Errors
Severity: 🟠 HIGH

Files affected: src/contexts/auth-context.tsx, src/app/page.tsx
Errors: Type mismatches with better-auth API
Problem 4: ESLint Error
Severity: 🟡 MEDIUM

File: src/app/page.tsx line 8
Error: Unexpected any. Specify a different type.
Problem 5: No Frontend Tests
Severity: 🟡 MEDIUM

The frontend/tests/ directory is empty
✅ What's Working
✅ Backend server starts and runs - Uvicorn launches correctly
✅ Health endpoint - Returns healthy status with timestamp
✅ Swagger documentation - Full API docs at /docs
✅ Frontend dev server - Next.js starts on port 3000
✅ Login page rendering - Form displays correctly
✅ Signup page rendering - Form displays correctly
✅ Backend skill tests - 2/2 passed
✅ Protected routes - Tasks API requires authentication
📸 Screenshots Captured
Screenshot    Description
swagger_ui_dashboard    Backend API documentation
api_health_success    Health check returning healthy
homepage_initial    Blank page (Jotai error)
login_page    Login form rendered
signup_page    Signup form rendered
login_failed_result    Login attempt failed
signup_failed_result    Signup attempt failed
tasks_page_runtime_error    Dashboard Jotai error
🛠 How to Fix the Problems
Priority 1: Fix Jotai/Auth Integration
The code incorrectly uses useBetterSession as a Jotai atom. Update:

In src/components/protected-route.tsx:

typescript
// Change from:
const sessionData = useAtomValue(useBetterSession as any);
// Change to:
const { data: session, isPending } = useBetterSession();
In src/app/page.tsx:

typescript
// Change from:
const sessionData = useAtomValue(useBetterSession as any);
// Change to:
const { data: session, status } = useBetterSession();
Priority 2: Fix Backend Auth Endpoint
Check why signup returns 500. Likely causes:

bcrypt password length issue (truncate to 72 bytes)
Database connection issues
Missing User model fields
Priority 3: Add Frontend Tests
Create actual test files in frontend/tests/unit/

Priority 4: Fix TypeScript Errors
Update type definitions to match better-auth API

📋 Summary
The Phase II project has:

✅ Working: Backend server, API docs, health check, page rendering
❌ Broken: Homepage, dashboard, auth flows (signup/login)
⚠ Partial: Auth pages render but don't function
Root Cause: Incorrect integration of better-auth library with Jotai state management. The code assumes useBetterSession returns a Jotai atom, but it's actually a React hook.

Estimated Fix Time: 1-2 hours focusing on:

Fixing the Jotai/auth integration in protected-route.tsx and page.tsx
Fixing the backend auth signup endpoint
Running TypeScript to ensure type safety"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Anonymous User Can Successfully Sign Up (Priority: P1)

An anonymous user should be able to navigate to the signup page, fill in their credentials, and create an account without encountering any errors. The signup process should complete successfully and allow the user to be authenticated.

**Why this priority**: Without the ability to create accounts, the entire application is unusable. This is a foundational requirement for any authenticated application.

**Independent Test**: Can be fully tested by navigating to the signup page, filling in valid credentials, and successfully creating an account without receiving a 500 server error.

**Acceptance Scenarios**:

1. **Given** user is on the signup page, **When** user enters valid credentials and submits the form, **Then** the account is created successfully and the user is authenticated
2. **Given** user has submitted invalid credentials, **When** the form is processed, **Then** appropriate validation errors are displayed without server errors

---

### User Story 2 - Anonymous User Can Successfully Log In (Priority: P1)

An existing user should be able to navigate to the login page, enter their credentials, and authenticate successfully without encountering errors.

**Why this priority**: Login is the primary authentication mechanism for returning users. This is a foundational requirement for any authenticated application.

**Independent Test**: Can be fully tested by navigating to the login page after account creation, entering valid credentials, and successfully authenticating.

**Acceptance Scenarios**:

1. **Given** user has a valid account and is on the login page, **When** user enters valid credentials and submits the form, **Then** the user is successfully authenticated and redirected appropriately

---

### User Story 3 - Authenticated User Can Access Protected Pages (Priority: P1)

An authenticated user should be able to access protected pages like the homepage and tasks dashboard without encountering runtime errors related to authentication state management.

**Why this priority**: The core user experience is broken when users can't access protected content after authentication. This prevents users from using the application's main features.

**Independent Test**: Can be fully tested by logging in and then navigating to the homepage and tasks dashboard without encountering "atom.read is not a function" errors.

**Acceptance Scenarios**:

1. **Given** user is authenticated, **When** user navigates to the homepage, **Then** the page loads without JavaScript errors and displays appropriate content
2. **Given** user is authenticated, **When** user navigates to the tasks dashboard, **Then** the page loads without JavaScript errors and displays appropriate content

---

### Edge Cases

- What happens when the authentication token expires during a session?
- How does the system handle malformed authentication data?
- What occurs when there are network connectivity issues during authentication?


## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to sign up without returning 500 internal server errors
- **FR-002**: System MUST allow users to log in without encountering authentication errors
- **FR-003**: System MUST properly handle authentication state using the correct better-auth hooks
- **FR-004**: System MUST render protected pages without JavaScript runtime errors
- **FR-005**: System MUST correctly integrate better-auth session management with Next.js application
- **FR-006**: System MUST fix TypeScript compilation errors related to better-auth API type mismatches
- **FR-007**: System MUST resolve ESLint errors where 'any' types are used inappropriately
- **FR-008**: System MUST properly handle bcrypt password length issues to prevent signup failures
- **FR-009**: System MUST implement proper Jotai state management for authentication without misusing React hooks

### Key Entities *(include if feature involves data)*

- **User Session**: Represents the authenticated state of a user in the application, containing user identity and authentication status
- **Authentication Token**: Secure credential that validates user identity and permits access to protected resources

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of signup attempts succeed without 500 internal server errors
- **SC-002**: 100% of login attempts succeed for valid credentials without authentication errors
- **SC-003**: Protected pages (homepage, tasks dashboard) load without JavaScript runtime errors for authenticated users
- **SC-004**: TypeScript compilation completes successfully without type mismatch errors
- **SC-005**: ESLint validation passes without 'any' type errors in authentication-related files
- **SC-006**: User session state is correctly managed without Jotai integration errors
- **SC-007**: Frontend tests are implemented and pass for authentication functionality
