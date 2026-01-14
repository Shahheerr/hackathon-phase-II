---
id: 1
title: "system-auth-alignment-spec"
stage: "spec"
date_iso: "2026-01-06"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "003-system-auth-alignment"
branch: "003-system-auth-alignment"
user: "user"
command: "/sp.specify"
labels:
  - "specification"
  - "authentication"
  - "alignment"
  - "fixes"
links:
  SPEC: "/mnt/d/web development/Hackathon-II/specs/003-system-auth-alignment/spec.md"
  TICKET: null
  ADR: null
  PR: null
files_yaml: |
  - specs/003-system-auth-alignment/spec.md
  - specs/003-system-auth-alignment/checklists/requirements.md
tests_yaml: |
  - "Specification completeness validation"
  - "User scenario validation"
  - "Requirements testability validation"
prompt_text: |
  Specification Name: final-system-alignment-and-auth-fix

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

  Git Workflow: Perform all fixes on a new branch: fix/critical-library-alignment.
response_text: |
  Created comprehensive specification for final system alignment and auth fix. The specification includes:
  - User Scenarios & Testing with 3 prioritized user stories
  - 10 functional requirements covering authentication, security, build process, and system stability
  - 5 measurable success criteria
  - Key entities identification
  - Quality validation checklist
outcome: |
  SUCCESS: Specification created and validated for system auth alignment feature.
  Branch: 003-system-auth-alignment
  Spec file: specs/003-system-auth-alignment/spec.md
  Checklist: specs/003-system-auth-alignment/checklists/requirements.md
---