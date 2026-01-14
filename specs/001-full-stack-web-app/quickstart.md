# Quickstart Guide: Full-Stack Web Application

**Feature**: 001-full-stack-web-app
**Date**: 2026-01-05
**Author**: Claude Code

## Overview

This guide provides step-by-step instructions for setting up and running the Full-Stack Web Application locally. The application consists of a Next.js frontend and a FastAPI backend, both connected to Neon Serverless PostgreSQL.

## Prerequisites

- Python 3.12+
- Node.js 18+ (or 20+)
- UV package manager (`pip install uv`)
- Docker (for local development services)
- Git

## Initial Setup

### 1. Clone and Navigate to Repository

```bash
git clone <repository-url>
cd <repository-name>
git checkout 001-full-stack-web-app  # Feature branch
```

### 2. Install Root-Level Dependencies

```bash
# Install UV if not already installed
pip install uv

# Set up the root workspace
uv sync
```

### 3. Set Up Environment Variables

Create a `.env` file in the root directory with the following:

```env
# Backend Environment Variables
DATABASE_URL="postgresql://username:password@localhost:5432/todo_app"
BETTER_AUTH_SECRET="your-super-secret-jwt-key-here-replace-with-secure-value"

# Frontend Environment Variables
NEXT_PUBLIC_API_URL="http://localhost:8000"
BETTER_AUTH_URL="http://localhost:3000"
```

For development, you can copy the example:
```bash
cp .env.example .env
```

## Backend Setup (FastAPI)

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Install Backend Dependencies

```bash
uv sync
```

### 3. Set Up Database

First, ensure you have PostgreSQL running (or use Docker):

```bash
# Using Docker Compose (if available)
docker-compose up -d postgres

# Or using local PostgreSQL
# Make sure PostgreSQL service is running
```

### 4. Run Database Migrations

```bash
# Activate the virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run the initial migration (you'll need to implement this)
uv run python -m src.database.migrate
```

### 5. Start the Backend Server

```bash
# From the backend directory
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`.

## Frontend Setup (Next.js)

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Frontend Dependencies

```bash
npm install
# or
yarn install
```

### 3. Start the Development Server

```bash
npm run dev
# or
yarn dev
```

The frontend will be available at `http://localhost:3000`.

## Docker Compose Setup (Alternative)

For an easier local setup, you can use Docker Compose:

```bash
# From the root directory
docker-compose up --build
```

This will start:
- PostgreSQL database
- Backend API server
- Frontend development server

## Running Tests

### Backend Tests

```bash
# From the backend directory
cd backend
uv run pytest
```

### Frontend Tests

```bash
# From the frontend directory
cd frontend
npm run test
```

## API Endpoints

Once the backend is running, the following endpoints will be available:

- `POST /api/v1/tasks` - Create a new task
- `GET /api/v1/tasks` - Get all tasks for authenticated user
- `GET /api/v1/tasks/{id}` - Get a specific task
- `PATCH /api/v1/tasks/{id}` - Update a task
- `DELETE /api/v1/tasks/{id}` - Delete a task

## Authentication

The application uses Better Auth for user authentication:

1. Users can register/login via the frontend
2. JWT tokens are automatically included in API requests
3. All backend endpoints require valid authentication

## Development Workflow

### Adding New Features

1. Create a new branch from `001-full-stack-web-app`
2. Update the specification if needed: `specs/001-full-stack-web-app/spec.md`
3. Update the plan if needed: `specs/001-full-stack-web-app/plan.md`
4. Add tasks to: `specs/001-full-stack-web-app/tasks.md`
5. Implement the feature following the task breakdown
6. Write tests for new functionality
7. Submit a pull request

### Using Agent Skills

This project includes agent skills for common tasks:

```bash
# Generate a new FastAPI route
# (Use the generate_fastapi_route skill)

# Generate a new Next.js page
# (Use the generate_nextjs_page skill)

# Setup database connection
# (Use the setup_neon_connection skill)

# Apply authentication middleware
# (Use the apply_better_auth_middleware skill)
```

## Troubleshooting

### Common Issues

1. **Port already in use**: Change ports in the commands above
2. **Database connection errors**: Verify PostgreSQL is running and credentials are correct
3. **Authentication not working**: Ensure BETTER_AUTH_SECRET matches between frontend and backend
4. **Frontend can't connect to backend**: Check that NEXT_PUBLIC_API_URL points to the correct backend URL

### Resetting Development Environment

```bash
# Backend
cd backend
rm -rf .venv
uv sync
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Frontend
cd frontend
rm -rf node_modules
npm install
npm run dev
```

## Next Steps

1. Implement the API endpoints according to the specification
2. Set up the database models and relationships
3. Integrate Better Auth for user authentication
4. Build the frontend components for task management
5. Connect frontend to backend API
6. Add comprehensive tests
7. Set up CI/CD pipeline