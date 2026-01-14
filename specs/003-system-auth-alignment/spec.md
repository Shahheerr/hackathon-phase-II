# Feature Specification: final-system-alignment-and-auth-fix

**Feature Branch**: `003-system-auth-alignment`
**Created**: 2026-01-06
**Status**: Draft
**Input**: User description: "Specification Name: final-system-alignment-and-auth-fix

Objective: Fix the critical library mismatches and runtime errors identified in the test report. The primary focus is aligning the code with the latest Better Auth (v1.4.10+) API and ensuring the full-stack bridge is functional.

1. Critical Library Alignment (Better Auth & Next.js):

Action: Use your MCP server to read and analyze the official documentation and source patterns from the following links to fix the JWTPlugin and betterAuth export errors:

Better Auth: https://github.com/better-auth/better-auth

Next.js: https://github.com/vercel/next.js

Tailwind CSS: https://tailwindcss.com/docs

Task: Update frontend/src/lib/auth.ts to use the correct API (likely createAuthClient instead of betterAuth). Fix the JWTPlugin import path and usage according to the latest version.

2. Backend Security & Dependency Fixes:

Password Hashing: In backend/src/api/auth.py, implement password truncation to 72 bytes before passing it to pwd_context.hash() to resolve the bcrypt ValueError.

Missing Dependencies: Add PyJWT>=2.8.0 to backend/requirements.txt and ensure jwt is used consistently instead of python-jose if required by the code.

Pydantic Alignment: Resolve the version conflict between 2.10.3 and 2.11.0 to ensure MCP and FastAPI compatibility.

3. Frontend Runtime & Build Fixes:

Jest Config: Fix the typo in frontend/jest.config.js by changing moduleNameMapping to moduleNameMapper.

ESLint: Fix the unescaped apostrophe in login/page.tsx (replace Don't with Don&apos;t).

Context Mismatch: Reconcile TaskQueryProvider and TaskProvider. Ensure all dashboard components use the correct hooks (e.g., useTasks from the React Query context).

TypeScript: Resolve all implicit any types and incorrect exports in the frontend source.

4. Deployment & Health:

CORS: Remove the duplicate allow_credentials parameter in backend/src/main.py.

Timestamps: Update all deprecated datetime.utcnow() calls to datetime.now(timezone.utc).

Acceptance Criteria:

The frontend must load without the JWTPlugin is not a function error.

User signup must work without the 72-byte bcrypt error.

npm run build and npx tsc --noEmit must pass with zero errors.

Backend /health and /docs must remain 100% functional.

Git Workflow: Perform all fixes on a new branch: fix/critical-library-alignment."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - System Access and Authentication (Priority: P1)

As a user, I need to access the application and authenticate successfully without encountering errors related to authentication library mismatches, so that I can use the system as intended.

**Why this priority**: This is the foundational functionality that enables all other system interactions. Without proper authentication, users cannot access the system at all.

**Independent Test**: Can be fully tested by attempting to register a new account and logging in, which delivers the core value of system access and user identity management.

**Acceptance Scenarios**:

1. **Given** a user wants to create an account, **When** they provide valid credentials and submit the registration form, **Then** the account is created successfully without bcrypt errors and the user can log in.

2. **Given** a user has an account, **When** they access the frontend application, **Then** the application loads without JWTPlugin errors and authentication functionality is available.

---

### User Story 2 - System Stability and Reliability (Priority: P1)

As a system user, I need the application to build and run without errors, so that I can rely on consistent system functionality.

**Why this priority**: System stability is critical for user trust and ongoing system usage. Build failures and runtime errors prevent deployment and usage.

**Independent Test**: Can be fully tested by running build commands and verifying system health endpoints, which delivers the value of a deployable and stable system.

**Acceptance Scenarios**:

1. **Given** the development environment is set up, **When** the build process is executed with npm run build and npx tsc --noEmit, **Then** the build completes successfully with zero errors.

2. **Given** the backend server is running, **When** health check endpoints are accessed, **Then** the /health and /docs endpoints return successful responses.

---

### User Story 3 - Development Workflow Continuity (Priority: P2)

As a developer, I need the frontend and backend systems to work seamlessly together without library version conflicts, so that I can continue development without encountering runtime errors.

**Why this priority**: This ensures development productivity and prevents issues that could block future feature development.

**Independent Test**: Can be tested by verifying that frontend components properly interact with backend APIs without library mismatch errors.

**Acceptance Scenarios**:

1. **Given** the aligned libraries are in place, **When** frontend components make API calls to backend services, **Then** the communication works without authentication or CORS-related errors.

---

### Edge Cases

- What happens when a user tries to register with a password longer than 72 characters?
- How does the system handle datetime operations during timezone transitions?
- What occurs when both old and new authentication library patterns exist in the codebase?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST use the correct Better Auth API (createAuthClient instead of betterAuth) to prevent JWTPlugin errors
- **FR-002**: System MUST truncate passwords to 72 bytes before hashing to prevent bcrypt ValueError
- **FR-003**: System MUST use consistent JWT implementation to ensure proper token handling
- **FR-004**: System MUST resolve Pydantic version conflicts between 2.10.3 and 2.11.0 to ensure FastAPI compatibility
- **FR-005**: System MUST fix frontend build configuration to enable successful compilation
- **FR-006**: System MUST remove duplicate CORS parameters to prevent configuration conflicts
- **FR-007**: System MUST update deprecated datetime functions to use timezone-aware operations
- **FR-008**: System MUST reconcile TaskQueryProvider and TaskProvider to ensure consistent React Query usage
- **FR-009**: System MUST resolve all TypeScript implicit any types to ensure type safety
- **FR-010**: System MUST fix all ESLint violations to maintain code quality standards

### Key Entities

- **Authentication Session**: Represents a user's authenticated state, including JWT tokens and user permissions
- **User Account**: Represents registered user data, including credentials and profile information
- **API Configuration**: Represents the backend API endpoints and their security settings
- **Frontend Build Process**: Represents the compilation and bundling of frontend assets

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully register accounts and log in without encountering bcrypt ValueError for passwords up to 72 characters
- **SC-002**: The frontend application loads without JWTPlugin is not a function errors, achieving 100% successful page loads
- **SC-003**: Build process completes successfully with npm run build and npx tsc --noEmit returning zero errors
- **SC-004**: Backend health check endpoints (/health and /docs) remain 100% functional and accessible
- **SC-005**: Development workflow is improved by eliminating library version conflicts and type errors

## Clarifications

### Session 2026-01-06

- Q: What are the specific security requirements for JWT token handling and password policies? → A: Store JWT in httpOnly cookies for XSS protection, with secure/HTTPS only transmission
- Q: What are the performance requirements for authentication and system operations? → A: Authentication requests should complete in under 500ms for 95% of requests
- Q: What is the expected behavior when authentication or system errors occur? → A: Display user-friendly error messages with clear guidance, log technical details for debugging
- Q: How should user sessions be managed in terms of duration and expiration? → A: Sessions expire after 24 hours of inactivity with refresh capability
- Q: What is the data retention policy for user accounts and session data? → A: User accounts are retained indefinitely until user deletion request, session data for 30 days
