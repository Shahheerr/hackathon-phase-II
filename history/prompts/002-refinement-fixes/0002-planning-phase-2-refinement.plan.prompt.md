---
id: "0002"
title: "planning-phase-2-refinement"
stage: "plan"
date_iso: "2026-01-06"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "002-refinement-fixes"
branch: "002-refinement-fixes"
user: "user"
command: "/sp.plan"
labels: ["planning", "refinement", "stability", "full-stack"]
links:
  spec: "specs/002-refinement-fixes/spec.md"
  plan: "specs/002-refinement-fixes/plan.md"
  adr: null
  pr: null
files_yaml:
  - "specs/002-refinement-fixes/plan.md"
  - "specs/002-refinement-fixes/research.md"
  - "specs/002-refinement-fixes/data-model.md"
  - "specs/002-refinement-fixes/quickstart.md"
  - "specs/002-refinement-fixes/contracts/api-contract.md"
tests_yaml: []
outcome: "Created comprehensive implementation plan for phase-2-refinement-and-system-stability feature"
evaluation: "Plan includes technical context, constitution compliance, project structure, research findings, data model, quickstart guide, and API contracts for the refinement work."
---

# Planning for Phase 2 Refinement and System Stability

## PROMPT_TEXT

Technical Strategy: "Create a granular, step-by-step execution plan to resolve all 24 issues identified in the audit. The plan must prioritize 'Application Breaking' critical errors to achieve a stable build environment before moving to functional fixes."

1. Critical Infrastructure Setup (Priority 1):

Frontend Config: Outline the creation of tsconfig.json, next.config.js (with proxy rewrites), and Tailwind/PostCSS configs.

Backend Discovery: Plan the creation of __init__.py files across all backend directories to enable Python module discovery.

Global Styles: Create the globals.css file and link it properly in the root layout.

2. Data Model & Repository Integrity (Priority 2):

User Entity: Define the schema for models/user.py and ensure it's imported correctly in the auth service.

Query Fixes: Refactor TaskRepository to use sqlalchemy.func.count() for accurate and performant counting.

Type Safety: Plan the conversion of task_id between String and UUID types across the API and Service layers.

3. Routing & Authentication Bridge (Priority 3):

Route Mapping: Update the navigation logic to point to /login and /signup (removing the (auth) group prefix from URLs).

JWT Middleware: Plan the logic to verify the Better Auth JWT sub claim and attach it to the backend request state.

Context Fix: Resolve the TaskProvider vs TaskQueryProvider mismatch to fix the React context error.

4. Quality & Compliance (Priority 4):

Deprecation Fixes: Replace all instances of datetime.utcnow() with datetime.now(timezone.utc).

Frontend Cleanup: Replace all <a> tags with Next.js <Link> components for client-side routing.

Health Check: Implement dynamic timestamps in the API health check.

5. Verification & Testing:

Define a manual smoke test for:

Successful npm install and npm run build.

User Signup/Login flow.

CRUD operations persistence in Neon DB.

Ownership check (User A cannot see User B's data).

Constraints:

Do not refactor working logic unless necessary for the fix.

All code must include strict type hints as per the Constitution.

Use the 002-refinement-fixes branch for all changes.

## RESPONSE_TEXT

Successfully created the implementation plan for phase-2-refinement-and-system-stability. The plan includes:

- Technical context with language versions, dependencies, and constraints
- Constitution compliance check with SDD, service architecture, and type safety requirements
- Detailed project structure for both backend and frontend
- Research findings on key decisions (frontend config, backend modules, user model, etc.)
- Data model documentation for User and Task entities
- Quickstart guide with setup instructions
- API contracts for authentication and task management endpoints
- Agent context updated with new technologies

The plan is ready for the tasks generation phase and follows all SDD principles with clear architectural decisions and implementation guidelines.