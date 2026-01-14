# Research: Agent Skills for Technical Stack Automation

## Overview
Research into implementing reusable Agent Skills that automate development tasks across the technical stack (Next.js 16, FastAPI, SQLModel, Neon PostgreSQL, Better Auth).

## Decision: Skill Format and Structure
**Rationale**: Following Anthropic's official skills format ensures compatibility with Claude Code and standardizes the skill structure.
**Alternatives considered**:
- Custom skill format
- YAML-based skills
- Python-based skill modules

## Decision: Storage Location
**Rationale**: Using the `.claude/skills/` directory follows the specification requirement and integrates well with Claude Code's architecture.
**Alternatives considered**:
- `.spec-kit/skills/` (as mentioned in spec)
- `skills/` in root directory
- `lib/skills/`

## Decision: Input Validation Schema
**Rationale**: Using JSON Schema for input validation ensures robust input validation and prevents invalid inputs as required by the specification.
**Alternatives considered**:
- Custom validation functions
- Pydantic models
- No validation (rejected for security reasons)

## Decision: Template Structure
**Rationale**: Creating base templates for FastAPI routes and Next.js components ensures consistent generation and follows best practices.
**Alternatives considered**:
- No templates (generate from scratch each time)
- Multiple template variations
- External template files

## Decision: CLAUDE.md Integration
**Rationale**: Updating CLAUDE.md with instructions ensures Claude Code knows when and how to trigger these skills automatically.
**Alternatives considered**:
- No documentation update
- Separate documentation file
- Inline comments in skills

## Decision: Validation Approach
**Rationale**: Creating a small test script to verify generated skills works ensures quality and reliability.
**Alternatives considered**:
- Manual testing only
- No testing
- Integration testing only