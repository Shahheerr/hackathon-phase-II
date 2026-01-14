# ADR-0004: System Architecture with Monorepo Structure

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-05
- **Feature:** 001-full-stack-web-app
- **Context:** Need to structure the system to support both frontend and backend development for a full-stack web application while maintaining coordination between components and simplifying dependency management.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

- Monorepo Structure: Single repository containing both frontend and backend code
- Directory Layout: Separate /frontend and /backend directories with clear separation of concerns
- Shared Configuration: Root-level configuration files for common settings and environment management
- API Versioning: Use /api/v1/ prefix for all backend API routes
- CORS Configuration: Explicitly allow requests only from the frontend origin
- UV Workspace: Configure root as UV workspace for efficient Python dependency management
- Repository Pattern: Abstract database operations into repositories to keep services clean

## Consequences

### Positive

- Easier coordination between frontend and backend changes in a single repository
- Shared configuration and environment management simplifies setup
- Simplified dependency management with UV workspace at root level
- Clear separation of concerns with dedicated frontend and backend directories
- API versioning provides clear version identification and allows for evolution without breaking clients
- Repository pattern ensures clean separation of database operations from business logic
- Single build and deployment pipeline can coordinate both frontend and backend changes

### Negative

- Slightly more complex initial setup compared to separate repositories
- Larger repository size as both frontend and backend code coexist
- Potential for developers to feel overwhelmed by the full stack
- Need for careful coordination to avoid conflicts between frontend and backend changes
- More complex CI/CD pipeline needed to handle both frontend and backend builds
- Risk of tight coupling between frontend and backend components

## Alternatives Considered

- Alternative A: Multi-repo approach with separate frontend and backend repositories
  - Rejected because: Would complicate coordination between frontend and backend changes, require more complex dependency management
- Alternative B: Full-stack framework approach (e.g., Blitz.js, RedwoodJS)
  - Rejected because: Would create tight coupling and limit flexibility in technology choices
- Alternative C: Micro-frontend architecture with multiple frontend repos
  - Rejected because: Unnecessary complexity for a single application with two main components
- Alternative D: API-first approach with completely decoupled repositories
  - Rejected because: Would make coordination more difficult and increase deployment complexity

## References

- Feature Spec: specs/001-full-stack-web-app/spec.md
- Implementation Plan: specs/001-full-stack-web-app/plan.md
- Related ADRs: ADR-0001, ADR-0002, ADR-0003
- Evaluator Evidence: specs/001-full-stack-web-app/research.md
