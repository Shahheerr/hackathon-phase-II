# Quickstart: Agent Skills for Technical Stack Automation

## Overview
This guide shows how to use the agent skills for automating development tasks across your technical stack.

## Prerequisites
- Claude Code installed and configured
- Python 3.12+ environment
- Access to the `.claude/skills/` directory

## Available Skills

### 1. generate_fastapi_route
Automates CRUD boilerplate using SQLModel.

**Usage**:
```
generate_fastapi_route --model MyModel --operations create,read,update,delete
```

**Parameters**:
- `--model`: Name of the SQLModel class
- `--operations`: Comma-separated list of CRUD operations to generate

### 2. generate_nextjs_page
Creates server/client components following App Router patterns.

**Usage**:
```
generate_nextjs_page --name MyPage --type server --styling tailwind
```

**Parameters**:
- `--name`: Name of the page/component
- `--type`: Either "server" or "client"
- `--styling`: Styling framework to use (e.g., "tailwind", "css-modules")

### 3. setup_neon_connection
Standardizes the database utility and session management.

**Usage**:
```
setup_neon_connection --database-url postgresql://user:pass@host:port/db
```

**Parameters**:
- `--database-url`: Connection string for Neon PostgreSQL
- `--pool-size`: Connection pool size (default: 10)

### 4. apply_better_auth_middleware
Implements JWT verification in FastAPI.

**Usage**:
```
apply_better_auth_middleware --api-path /api/v1 --jwt-secret mysecret
```

**Parameters**:
- `--api-path`: Base path for protected API routes
- `--jwt-secret`: JWT secret key for token verification

## Integration with CLAUDE.md
The skills are automatically available when Claude Code processes your project. The CLAUDE.md file has been updated to include instructions for triggering these skills during development tasks.

## Validation
Each skill includes built-in validation to ensure proper inputs and expected outputs. Use the validation script to test skills:

```
python scripts/validate_skills.py
```