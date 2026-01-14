# Tasks: Agent Skills for Technical Stack Automation

**Feature**: Agent Skills for Technical Stack Automation
**Branch**: `001-agent-skills`
**Created**: 2026-01-05
**Spec**: [specs/001-agent-skills/spec.md](specs/001-agent-skills/spec.md)
**Plan**: [specs/001-agent-skills/plan.md](specs/001-agent-skills/plan.md)

## Implementation Strategy

MVP approach: Implement the generate_fastapi_route skill first as it's the highest priority (P1), then expand to other skills. Each skill should be independently testable and follow the Anthropic skills format.

## Dependencies

- User Story 4 (apply_better_auth_middleware) depends on User Story 1 (generate_fastapi_route) being partially complete since authentication applies to API routes
- User Story 3 (setup_neon_connection) should be available before User Story 1 (generate_fastapi_route) for database operations

## Parallel Execution Examples

- User Story 2 (generate_nextjs_page) can be developed in parallel with User Story 1 (generate_fastapi_route) since they target different technologies (frontend vs backend)
- Skills can be developed in parallel after the foundational setup is complete

## Phase 1: Setup (Project Structure)

- [x] T001 Create .claude directory structure
- [x] T002 Create .claude/skills subdirectory
- [x] T003 Create .claude/__init__.py file
- [x] T004 Set up testing infrastructure for skills validation
- [x] T005 Create validation script to verify generated skills work

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T006 Define base skill template structure for JSON format
- [ ] T007 Create JSON Schema validation utility
- [ ] T008 Implement skill loading mechanism
- [ ] T009 Create skill metadata documentation format

## Phase 3: User Story 1 - Generate FastAPI Routes (Priority: P1)

**Goal**: Implement generate_fastapi_route skill to automate CRUD endpoints using SQLModel

**Independent Test**: Provide a SQLModel schema and verify that the generated FastAPI route includes proper CRUD operations, validation, and database integration.

- [x] T010 [P] [US1] Create generate_fastapi_route.json skill file with proper structure
- [x] T011 [P] [US1] Implement input validation schema for generate_fastapi_route skill
- [ ] T012 [US1] Create FastAPI route template with CRUD operations
- [ ] T013 [US1] Implement SQLModel integration in route template
- [ ] T014 [US1] Add database session management to route template
- [ ] T015 [US1] Add proper error handling to route template
- [ ] T016 [US1] Generate Pydantic request/response models
- [ ] T017 [US1] Add OpenAPI documentation generation
- [ ] T018 [US1] Test skill with basic SQLModel schema
- [ ] T019 [US1] Test skill with SQLModel schema containing relationships
- [ ] T020 [US1] Validate generated code follows FastAPI and SQLModel best practices

## Phase 4: User Story 2 - Generate Next.js Pages (Priority: P1)

**Goal**: Implement generate_nextjs_page skill to create Next.js 16 App Router pages with Tailwind CSS

**Independent Test**: Provide component requirements and verify that the generated Next.js page includes proper server/client components and Tailwind styling.

- [x] T021 [P] [US2] Create generate_nextjs_page.json skill file with proper structure
- [x] T022 [P] [US2] Implement input validation schema for generate_nextjs_page skill
- [ ] T023 [US2] Create Next.js App Router page template
- [ ] T024 [US2] Implement Tailwind CSS integration in template
- [ ] T025 [US2] Add 'use client' and 'use server' component markers
- [ ] T026 [US2] Create component structure with proper file organization
- [ ] T027 [US2] Add default Tailwind styling patterns
- [ ] T028 [US2] Test skill with server component requirements
- [ ] T029 [US2] Test skill with client component requirements
- [ ] T030 [US2] Validate generated code follows Next.js 16 App Router patterns

## Phase 5: User Story 3 - Setup Database Connection (Priority: P2)

**Goal**: Implement setup_neon_connection skill to standardize database utilities and session management

**Independent Test**: Call the setup_neon_connection skill and verify that proper database utilities and session management are created.

- [x] T031 [P] [US3] Create setup_neon_connection.json skill file with proper structure
- [x] T032 [P] [US3] Implement input validation schema for setup_neon_connection skill
- [ ] T033 [US3] Create database utility functions template
- [ ] T034 [US3] Implement Neon PostgreSQL connection configuration
- [ ] T035 [US3] Add session management utilities
- [ ] T036 [US3] Create connection pooling configuration
- [ ] T037 [US3] Add database initialization scripts
- [ ] T038 [US3] Test skill with database configuration parameters
- [ ] T039 [US3] Validate database connection utilities work properly
- [ ] T040 [US3] Test skill in project without database setup

## Phase 6: User Story 4 - Apply Authentication Middleware (Priority: P2)

**Goal**: Implement apply_better_auth_middleware skill to add JWT verification to FastAPI

**Independent Test**: Apply the middleware to an existing FastAPI route and verify that JWT authentication is properly enforced.

- [x] T041 [P] [US4] Create apply_better_auth_middleware.json skill file with proper structure
- [x] T042 [P] [US4] Implement input validation schema for apply_better_auth_middleware skill
- [ ] T043 [US4] Create Better Auth JWT middleware template
- [ ] T044 [US4] Implement JWT token verification logic
- [ ] T045 [US4] Add authentication configuration options
- [ ] T046 [US4] Integrate with existing FastAPI routes
- [ ] T047 [US4] Add role-based access control patterns
- [ ] T048 [US4] Test skill with existing FastAPI route
- [ ] T049 [US4] Validate JWT authentication enforcement
- [ ] T050 [US4] Test with different authentication requirements

## Phase 7: Polish & Cross-Cutting Concerns

- [x] T051 Update CLAUDE.md with instructions for using the new skills
- [x] T052 Create comprehensive documentation for all skills
- [ ] T053 Add skill validation and testing to CI/CD pipeline
- [ ] T054 Implement skill versioning and update mechanism
- [ ] T055 Add error handling and logging for skill execution
- [x] T056 Perform end-to-end testing of all skills together
- [x] T057 Optimize skill performance to meet 30-second execution goal
- [x] T058 Create quickstart guide for developers using the skills
- [x] T059 Add examples and use cases for each skill
- [x] T060 Final validation that all acceptance criteria are met