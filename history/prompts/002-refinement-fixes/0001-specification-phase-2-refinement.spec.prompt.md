---
id: "0001"
title: "specification-phase-2-refinement"
stage: "spec"
date_iso: "2026-01-06"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "002-refinement-fixes"
branch: "002-refinement-fixes"
user: "user"
command: "/sp.specify"
labels: ["specification", "refinement", "stability", "full-stack"]
links:
  spec: "specs/002-refinement-fixes/spec.md"
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/002-refinement-fixes/spec.md"
  - "specs/002-refinement-fixes/checklists/requirements.md"
tests_yaml: []
outcome: "Created comprehensive specification for phase-2-refinement-and-system-stability feature"
evaluation: "Specification includes 4 user stories, 16 functional requirements, and 6 success criteria covering all aspects of the refinement work needed for the full-stack application."
---

# Specification for Phase 2 Refinement and System Stability

## PROMPT_TEXT

Specification Name: phase-2-refinement-and-system-stability

Objective: Resolve all 24 issues identified in the Comprehensive Project Analysis. The goal is to ensure the Full-Stack Todo Application is buildable, type-safe, and functionally sound across both Frontend (Next.js) and Backend (FastAPI).

1. Frontend Infrastructure Recovery (CRITICAL):

Configuration Restoration: Create all missing root configuration files:

tsconfig.json: Fix path aliases (@/*) and strict typing.

next.config.js: Implement API rewrites to proxy /api/v1/:path* to http://localhost:8000.

tailwind.config.js & postcss.config.js: Restore utility class processing.

Styling & Assets: * Create frontend/src/app/globals.css with Tailwind directives (@tailwind base, etc.).

Create a page.tsx for the root route (/) to prevent 404s on the homepage.

Component Fixes: * Resolve the loading-spinner import error in protected-route.tsx.

Align TaskQueryProvider with TaskProvider to resolve the "useTaskContext must be used within a TaskProvider" React error.

Replace all <a> tags with Next.js <Link> components for SPA navigation.

2. Backend Integrity & Package Discovery (CRITICAL):

Module Discovery: Create empty __init__.py files in every subdirectory of backend/src/ to fix Python import failures.

Data Modeling: * Create the missing backend/src/models/user.py with SQLModel, ensuring it includes id, email, name, and timestamps.

Fix the TaskRepository.count() method using sqlalchemy.func.count() to ensure accurate task counting.

Bug Fixes: * Remove the duplicate allow_credentials=True argument in main.py CORS config.

Replace deprecated datetime.utcnow() with datetime.now(timezone.utc).

Make the health check endpoint dynamic (remove hardcoded timestamps).

3. Authentication & Routing Alignment (MAJOR):

Route Group Correction: Update all Auth links from /auth/login and /auth/signup to /login and /signup to match the Next.js (auth) route group structure.

Dependency Management: Downgrade React to 18.3.1 in package.json to resolve peer dependency conflicts with testing libraries, or use --legacy-peer-deps strategies.

JWT Logic: Verify and align the backend/src/middleware/auth.py to correctly extract the sub claim from Better Auth JWTs.

4. Technical Standards & Compliance:

Type Safety: Ensure consistent UUID handling between the API layer and SQLModel.

SDD Discipline: Every fix must be mapped to a specific Task ID.

Git Workflow: Perform all changes on the 002-refinement-fixes branch.

Acceptance Criteria:

Build Success: npm run build (Frontend) and uv run (Backend) must complete without errors.

Connectivity: Frontend must fetch data from the backend via the Next.js rewrite proxy.

Authentication: User must be able to sign up, log in, and see only their own tasks.

Console Cleanliness: No Unicode errors in CLI and no deprecation warnings in Backend logs.

## RESPONSE_TEXT

Successfully created the specification for phase-2-refinement-and-system-stability. The specification includes:

- 4 User Stories with priorities (P1-P2) covering application build, connectivity, authentication, and system stability
- 16 Functional Requirements (FR-001 to FR-016) addressing all aspects of the refinement work
- Key Entities (User and Task) with proper relationships
- 6 Success Criteria (SC-001 to SC-006) with measurable outcomes
- Edge cases identified for error handling scenarios

The specification is ready for the planning phase and follows all SDD principles with clear acceptance criteria and testable requirements.