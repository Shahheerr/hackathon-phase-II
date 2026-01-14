# ADR-0002: Authentication Architecture with JWT and Better Auth

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-05
- **Feature:** 001-full-stack-web-app
- **Context:** Need to implement secure authentication for a multi-tenant SaaS application with strict user data isolation, supporting both frontend and backend authentication with stateless, scalable design.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

- Authentication System: Better Auth for Next.js applications with JWT support
- Token Strategy: Stateless JWT tokens with shared BETTER_AUTH_SECRET between frontend and backend
- Backend Validation: JWT middleware in FastAPI to validate tokens and extract user_id
- Session Management: Token-based sessions with proper expiration and refresh mechanisms
- Security: HTTPS-only token transmission with strong secret signing

## Consequences

### Positive

- Better Auth is designed specifically for Next.js applications with seamless integration
- JWT tokens provide stateless authentication suitable for microservices architecture
- Shared secret approach simplifies token validation between frontend and backend
- Stateless design enables better scalability without server-side session storage
- Easy integration with social login capabilities for future expansion
- Strong security with proper token expiration and refresh mechanisms

### Negative

- Better Auth is relatively new in the ecosystem with potential stability concerns
- Additional dependency increases the application's complexity
- JWT tokens cannot be easily invalidated before expiration without additional infrastructure
- Requires careful management of the shared secret across services
- Potential security risks if the shared secret is compromised

## Alternatives Considered

- Alternative A: Auth.js (NextAuth.js) with session-based authentication
  - Rejected because: More complex setup for JWT-only scenarios, not as focused on JWT integration with FastAPI backend
- Alternative B: Session-based authentication with server-side storage
  - Rejected because: Doesn't provide the same level of scalability and statelessness required for the architecture
- Alternative C: Third-party authentication services (Auth0, Firebase Auth)
  - Rejected because: Creates vendor lock-in and may not provide the flexibility needed for the specific requirements

## References

- Feature Spec: specs/001-full-stack-web-app/spec.md
- Implementation Plan: specs/001-full-stack-web-app/plan.md
- Related ADRs: ADR-0001, ADR-0003, ADR-0004
- Evaluator Evidence: specs/001-full-stack-web-app/research.md
