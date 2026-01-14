# ADR-0001: Technology Stack Selection for Full-Stack Web Application

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-05
- **Feature:** 001-full-stack-web-app
- **Context:** Need to select technology stack for evolving the Todo CLI application into a distributed Full-Stack Web Application with Next.js frontend and FastAPI backend, ensuring scalability, security, and maintainability for a multi-tenant SaaS application.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

- Backend Framework: FastAPI with Pydantic for request/response validation
- Backend ORM: SQLModel for combining SQLAlchemy and Pydantic in one library
- Frontend Framework: Next.js 15+ with App Router for server-side rendering
- Authentication: Better Auth with JWT for stateless authentication
- Database: Neon Serverless PostgreSQL for auto-scaling and PostgreSQL compatibility
- State Management: React Query/SWR for frontend data fetching and caching
- Testing: pytest for backend, Jest/React Testing Library for frontend

## Consequences

### Positive

- FastAPI provides automatic API documentation (Swagger/OpenAPI) and excellent performance with Starlette ASGI foundation
- SQLModel offers type-safe queries and seamless integration with FastAPI and Pydantic
- Next.js App Router provides built-in routing and server-side rendering capabilities with strong TypeScript support
- Better Auth simplifies JWT-based authentication with easy integration between frontend and backend
- Neon Serverless PostgreSQL provides serverless scaling with pay-per-use model and full PostgreSQL compatibility
- Modern tech stack ensures good developer experience and access to active communities

### Negative

- FastAPI has a smaller ecosystem compared to more mature frameworks like Django
- SQLModel is a newer library with smaller community and less documentation than pure SQLAlchemy
- Next.js has a learning curve for developers new to the framework
- Better Auth is relatively new in the ecosystem with potential stability concerns
- Neon Serverless may have cold start issues affecting performance
- More complex initial setup compared to simpler alternatives

## Alternatives Considered

- Alternative Stack A: Django REST Framework + React + Vite + PostgreSQL + Django Auth
  - Rejected because: Heavier framework with less async support, more overhead, and less modern approach
- Alternative Stack B: SQLAlchemy + Pydantic + React + Supabase
  - Rejected because: Requires manual integration between SQLAlchemy and Pydantic models, more vendor lock-in with Supabase
- Alternative Stack C: Remix + Auth.js + PostgreSQL
  - Rejected because: More complex setup, less focused on the specific requirements of the project

## References

- Feature Spec: specs/001-full-stack-web-app/spec.md
- Implementation Plan: specs/001-full-stack-web-app/plan.md
- Related ADRs: ADR-0002, ADR-0003, ADR-0004
- Evaluator Evidence: specs/001-full-stack-web-app/research.md
