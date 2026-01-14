# Implementation Plan: Fix Authentication and State Management Errors

**Branch**: `004-fix-auth-errors` | **Date**: 2026-01-07 | **Spec**: [link to spec.md](./spec.md)
**Input**: Feature specification from `/specs/004-fix-auth-errors/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan addresses critical authentication and state management errors in the full-stack web application. The primary issues include incorrect integration of better-auth with Jotai state management causing "atom.read is not a function" errors, backend 500 errors during signup due to bcrypt password length issues, and TypeScript/ESLint compilation errors. The implementation will fix frontend authentication state management, resolve backend signup endpoint issues, and establish proper test coverage for authentication flows.

## Technical Context

**Language/Version**: Python 3.12+, TypeScript/JavaScript (Next.js 15+) + FastAPI, SQLModel, Next.js 15+, Better Auth, Neon PostgreSQL, Pydantic, React Query/SWR
**Primary Dependencies**: FastAPI, SQLModel, Next.js 15, Better Auth, Neon PostgreSQL, Jotai, bcrypt, PyJWT
**Storage**: Neon Serverless PostgreSQL via SQLModel ORM
**Testing**: pytest for backend, Jest/React Testing Library for frontend
**Target Platform**: Web application (Linux server + browser)
**Project Type**: Full-stack web application (frontend + backend)
**Performance Goals**: Sub-second authentication response times, support 1000+ concurrent users
**Constraints**: <200ms p95 auth response time, secure password hashing with bcrypt (max 72 bytes), proper JWT handling
**Scale/Scope**: Support 10k+ users, 50+ screens/pages, multi-service architecture

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-design Compliance Verification:
- ✅ I. Spec-Driven Development (SDD) - All work maps to validated spec in `/specs/004-fix-auth-errors/spec.md`
- ✅ II. Separation of Concerns - Maintaining service-oriented architecture with clear separation between frontend/backend
- ✅ III. Statelessness - Using Neon PostgreSQL for persistence as required
- ✅ IV. Clean Code & Type Safety - Following strict typing and PEP 8 standards
- ✅ V. Evolutionary Tech Stack - Aligning with Phase II requirements (FastAPI, SQLModel, Next.js, Neon DB, Better Auth)
- ✅ VI. Future-Proofing - Solutions designed to work with upcoming phases
- ✅ VII. Git Workflow Rule - Dedicated branch `004-fix-auth-errors` created for this specification

### Post-design Compliance Verification:
- ✅ I. Spec-Driven Development (SDD) - All design artifacts map to specific requirements in spec
- ✅ II. Separation of Concerns - API contracts clearly define frontend/backend boundaries
- ✅ IV. Clean Code & Type Safety - Data models include proper validation rules and types
- ✅ V. Evolutionary Tech Stack - Design compatible with Phase III+ requirements
- ✅ VI. Future-Proofing - Authentication system designed for scalability and future enhancements

## Project Structure

### Documentation (this feature)

```text
specs/004-fix-auth-errors/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   ├── services/
│   ├── api/
│   └── auth/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   ├── services/
│   ├── contexts/
│   └── hooks/
└── tests/

.history/
├── prompts/
└── adr/
```

**Structure Decision**: Selected Option 2 (Web application) as this is a full-stack application with distinct frontend (Next.js) and backend (FastAPI) components. The structure separates concerns between client-side authentication state management and server-side authentication endpoints.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
