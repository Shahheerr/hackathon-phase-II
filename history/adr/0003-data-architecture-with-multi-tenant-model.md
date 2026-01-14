# ADR-0003: Data Architecture with Multi-tenant Model

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-05
- **Feature:** 001-full-stack-web-app
- **Context:** Need to implement a secure, scalable data architecture for a multi-tenant SaaS application that ensures strict user data isolation while maintaining performance and supporting the evolution from in-memory storage to persistent database.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

- Database: Neon Serverless PostgreSQL for auto-scaling and PostgreSQL compatibility
- ORM: SQLModel for combining SQLAlchemy and Pydantic with type-safe queries
- Data Isolation: Multi-tenant model with user_id foreign key on all user data tables
- Security: All database queries must filter by user_id to ensure data isolation
- Schema Design: Task entity with user_id foreign key, UUID primary keys, automatic timestamps
- Indexing: Index on user_id field for efficient filtering and querying

## Consequences

### Positive

- Neon Serverless PostgreSQL provides auto-scaling with pay-per-use model and full PostgreSQL compatibility
- SQLModel offers type-safe queries and seamless integration with FastAPI and Pydantic
- Multi-tenant model with user_id foreign key ensures strict data isolation between users
- Indexing on user_id enables efficient filtering and querying of user-specific data
- UUID primary keys provide global uniqueness and better security (harder to guess IDs)
- Automatic timestamps simplify audit trails and data management
- PostgreSQL's robustness and ACID compliance ensure data integrity

### Negative

- Neon Serverless may have cold start issues affecting performance
- Additional complexity in every query to ensure user_id filtering
- Potential for data isolation bugs if queries are not properly implemented
- UUIDs are less human-readable than sequential IDs
- Need for careful implementation to ensure all queries include proper user_id filtering
- Possible performance impact from additional foreign key constraints

## Alternatives Considered

- Alternative A: Single-tenant model with separate databases per user
  - Rejected because: Would require significant infrastructure complexity and management overhead
- Alternative B: Document database (MongoDB) instead of relational database
  - Rejected because: Doesn't provide the same level of data integrity and relationship enforcement needed
- Alternative C: In-memory storage with eventual persistence
  - Rejected because: Doesn't meet the requirement for persistent, scalable storage
- Alternative D: Multi-tenant with separate schemas
  - Rejected because: More complex to implement than the user_id approach while providing similar isolation

## References

- Feature Spec: specs/001-full-stack-web-app/spec.md
- Implementation Plan: specs/001-full-stack-web-app/plan.md
- Related ADRs: ADR-0001, ADR-0002, ADR-0004
- Evaluator Evidence: specs/001-full-stack-web-app/data-model.md, specs/001-full-stack-web-app/research.md
