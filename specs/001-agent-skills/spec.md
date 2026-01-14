# Feature Specification: Agent Skills for Technical Stack Automation

**Feature Branch**: `001-agent-skills`
**Created**: 2026-01-05
**Status**: Draft
**Input**: User description: "Objective: Define a set of reusable Agent Skills and Subagents based on the https://github.com/anthropics/skills format to automate development across our specific technical stack.

Requirements:

Skill Format: Every skill must follow the standard structure: name, description, input_schema, and implementation_logic.

Technical Stack Integration: Create specialized skills for:

Frontend: Next.js 16 (App Router) component generation and Tailwind CSS styling.

Backend: FastAPI endpoint creation using SQLModel and Pydantic schemas.

Database: Neon Serverless PostgreSQL migrations and query optimization.

Auth: Better Auth integration with JWT handling for FastAPI.

Core Skills to Develop:

generate_fastapi_route: Automates CRUD boilerplate using SQLModel.

generate_nextjs_page: Creates server/client components following App Router patterns.

setup_neon_connection: Standardizes the database utility and session management.

apply_better_auth_middleware: Implements JWT verification in FastAPI.

Acceptance Criteria:

Skills must be stored in a reusable format (e.g., .spec-kit/skills/ or .claude/skills/).

No "vibe coding": Every skill must have clear constraints and type definitions.

Documentation must explain how Claude Code can invoke these skills in future phases. note: also update the claude.md file that use the skills whenever needed and skills should be made inside the .claude folder"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Generate FastAPI Routes (Priority: P1)

As a developer, I want to generate FastAPI CRUD endpoints automatically using SQLModel so that I can quickly create API endpoints without writing boilerplate code.

**Why this priority**: This is the most critical skill as it automates the most time-consuming part of backend development - creating CRUD operations.

**Independent Test**: Can be fully tested by providing a SQLModel schema and verifying that the generated FastAPI route includes proper CRUD operations, validation, and database integration.

**Acceptance Scenarios**:

1. **Given** a SQLModel schema, **When** I call the generate_fastapi_route skill, **Then** it generates a complete FastAPI route with GET, POST, PUT, DELETE operations
2. **Given** a SQLModel schema with relationships, **When** I call the generate_fastapi_route skill, **Then** it generates proper relationship handling in the API endpoints

---

### User Story 2 - Generate Next.js Pages (Priority: P1)

As a developer, I want to generate Next.js 16 App Router pages and components with Tailwind CSS styling so that I can quickly create UI without manual setup.

**Why this priority**: Essential for frontend development automation, following modern Next.js patterns.

**Independent Test**: Can be fully tested by providing component requirements and verifying that the generated Next.js page includes proper server/client components and Tailwind styling.

**Acceptance Scenarios**:

1. **Given** component requirements, **When** I call the generate_nextjs_page skill, **Then** it generates a Next.js page with proper App Router structure and Tailwind CSS
2. **Given** server vs client component requirements, **When** I call the generate_nextjs_page skill, **Then** it correctly marks components as 'use client' or 'use server'

---

### User Story 3 - Setup Database Connection (Priority: P2)

As a developer, I want to standardize database connection setup for Neon Serverless PostgreSQL so that I can quickly establish consistent database connections across projects.

**Why this priority**: Important for database-driven applications but builds on the core CRUD functionality.

**Independent Test**: Can be fully tested by calling the setup_neon_connection skill and verifying that proper database utilities and session management are created.

**Acceptance Scenarios**:

1. **Given** database configuration parameters, **When** I call the setup_neon_connection skill, **Then** it creates proper database utility functions and session management
2. **Given** a project without database setup, **When** I call the setup_neon_connection skill, **Then** it adds all necessary database configuration files

---

### User Story 4 - Apply Authentication Middleware (Priority: P2)

As a developer, I want to implement Better Auth JWT middleware for FastAPI so that I can secure API endpoints with standardized authentication.

**Why this priority**: Critical for security but depends on having API routes to secure first.

**Independent Test**: Can be fully tested by applying the middleware to an existing FastAPI route and verifying that JWT authentication is properly enforced.

**Acceptance Scenarios**:

1. **Given** a FastAPI route, **When** I call the apply_better_auth_middleware skill, **Then** it adds proper JWT verification middleware
2. **Given** authentication requirements, **When** I call the apply_better_auth_middleware skill, **Then** it configures Better Auth integration with the API

---

### Edge Cases

- What happens when a SQLModel schema has complex relationships or circular dependencies?
- How does the system handle authentication for different user roles or permissions?
- What if the database connection parameters are invalid or missing?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST generate FastAPI routes with proper CRUD operations using SQLModel
- **FR-002**: System MUST generate Next.js 16 App Router components with Tailwind CSS styling
- **FR-003**: System MUST create standardized Neon PostgreSQL connection utilities and session management
- **FR-004**: System MUST implement Better Auth JWT middleware for FastAPI endpoints
- **FR-005**: System MUST store all skills in reusable format following anthropic skills format
- **FR-006**: System MUST include proper input validation schemas for each skill
- **FR-007**: System MUST generate skills with clear implementation logic and documentation
- **FR-008**: System MUST store skills in .claude folder structure
- **FR-009**: System MUST update CLAUDE.md documentation to reference the new skills
- **FR-010**: System MUST follow standard skill structure with name, description, input_schema, and implementation_logic

### Key Entities *(include if feature involves data)*

- **Agent Skill**: A reusable automation unit that follows the anthropic skills format, containing name, description, input schema, and implementation logic
- **Technical Stack Integration**: Specialized skills targeting specific technologies: Next.js 16, FastAPI, SQLModel, Neon PostgreSQL, Better Auth
- **Skill Repository**: The .claude folder structure containing all reusable agent skills

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Developers can generate complete FastAPI CRUD endpoints in under 1 minute using the generate_fastapi_route skill
- **SC-002**: Developers can generate Next.js App Router pages with Tailwind CSS in under 1 minute using the generate_nextjs_page skill
- **SC-003**: 100% of generated code follows the standard anthropic skills format with proper input schemas and implementation logic
- **SC-004**: All skills are properly documented and stored in the .claude folder structure
- **SC-005**: The CLAUDE.md file is updated to reference and explain how to use the new agent skills
