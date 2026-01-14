---
id: 3
title: "system-auth-alignment-plan"
stage: "plan"
date_iso: "2026-01-06"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "003-system-auth-alignment"
branch: "003-system-auth-alignment"
user: "user"
command: "/sp.plan"
labels:
  - "planning"
  - "authentication"
  - "security"
  - "api-contracts"
links:
  SPEC: "/mnt/d/web development/Hackathon-II/specs/003-system-auth-alignment/spec.md"
  TICKET: null
  ADR: null
  PR: null
files_yaml: |
  - specs/003-system-auth-alignment/plan.md
  - specs/003-system-auth-alignment/research.md
  - specs/003-system-auth-alignment/data-model.md
  - specs/003-system-auth-alignment/quickstart.md
  - specs/003-system-auth-alignment/contracts/auth-api.md
tests_yaml: |
  - "Implementation plan validation"
  - "Data model validation"
  - "API contract validation"
  - "Quickstart guide validation"
prompt_text: |
  Technical Strategy: "Create a high-precision execution plan to align the project with the latest library versions and fix all application-breaking bugs. You must adopt a Research-First approach, specifically for the Better Auth integration."

  Phase 0: Deep Research & Environment Audit

  Auth Library Audit: Use your tools to fetch the latest documentation from https://github.com/better-auth/better-auth. Identify the correct exports for createAuthClient and the jwt plugin for version 1.4.10+.

  Dependency Conflict Resolution: Analyze frontend/package.json and backend/requirements.txt. Plan the downgrade of React to 18.3.1 to fix peer dependency issues and add PyJWT to the backend.

  Phase 1: Backend Security & Core Fixes

  Bcrypt Fix: Locate the signup logic in backend/src/api/auth.py and plan the password truncation ([:72]) to prevent the 72-byte limit error.

  Dependency Clean-up: Plan the replacement of python-jose with PyJWT across the middleware and utility files.

  Datetime Migration: Identify all instances of datetime.utcnow() and plan their replacement with datetime.now(timezone.utc) for Python 3.12 compatibility.

  Phase 2: Frontend Auth & Context Alignment

  Better Auth Integration: Rewrite frontend/src/lib/auth.ts based on Phase 0 research. Ensure the client initialization follows the newest patterns.

  Provider Reconciliation: Plan a unified state management strategy. Wrap the application in a way that both TaskQueryProvider (React Query) and TaskProvider (Context) coexist correctly without throwing "Provider not found" errors.

  URL/Route Correction: Map all (auth) group links (currently /auth/login) to the correct browser URLs (/login and /signup).

  Phase 3: Build System & Config Refinement

  Jest & ESLint: Correct the typo moduleNameMapping -> moduleNameMapper in jest.config.js. Fix the apostrophe escape in the login UI.

  Package Integrity: Plan the creation of any missing __init__.py files discovered during the audit.

  CORS Cleanup: Remove the redundant allow_credentials parameter in the FastAPI CORSMiddleware setup.

  Phase 4: Validation & Smoke Testing

  Outline a testing sequence:

  uv run pytest for backend logic.

  npm run build to verify TypeScript and library exports.

  Manual flow test: Signup -> Login -> Create Task -> Verify in Database.

  Constraints:

  No hardcoded strings for URLs or secrets.

  All code must pass npx tsc --noEmit.

  Strictly follow the fix/critical-library-alignment branch naming.
response_text: |
  Created comprehensive implementation plan for system auth alignment including:
  - Technical context with Python 3.12+, TypeScript/Next.js 15+, FastAPI, SQLModel, Better Auth, PyJWT
  - Research findings on Better Auth integration patterns, JWT implementation, password truncation
  - Data model for User Account, Authentication Session, API Configuration entities
  - API contracts for authentication endpoints
  - Quickstart guide with setup instructions
  - Agent context updated with new technology stack
  - Constitution compliance verified
outcome: |
  SUCCESS: Implementation plan completed with all Phase 0 and Phase 1 deliverables created.
  Branch: 003-system-auth-alignment
  Plan: specs/003-system-auth-alignment/plan.md
  Research: specs/003-system-auth-alignment/research.md
  Data Model: specs/003-system-auth-alignment/data-model.md
  Quickstart: specs/003-system-auth-alignment/quickstart.md
  Contracts: specs/003-system-auth-alignment/contracts/auth-api.md
---