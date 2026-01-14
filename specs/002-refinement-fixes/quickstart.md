# Quickstart Guide: phase-2-refinement-and-system-stability

## Overview
This guide provides the essential steps to set up and run the full-stack Todo application after the refinement and system stability fixes.

## Prerequisites
- Python 3.12+
- Node.js 18+ (with npm)
- UV package manager
- PostgreSQL (or Neon Serverless PostgreSQL)

## Setup Instructions

### 1. Clone and Navigate to Repository
```bash
git clone <repository-url>
cd <repository-name>
git checkout 002-refinement-fixes  # Use the feature branch
```

### 2. Backend Setup
```bash
cd backend
uv venv  # Create virtual environment
source .venv/bin/activate  # Activate virtual environment (Linux/Mac)
# OR
.venv\Scripts\activate  # Activate virtual environment (Windows)

uv pip install -r requirements.txt  # Install dependencies
```

### 3. Frontend Setup
```bash
cd frontend
npm install  # Install dependencies
```

### 4. Environment Configuration
Create `.env` file in both backend and frontend directories with appropriate configuration:

Backend `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/todo_db
SECRET_KEY=your-secret-key
NEON_DATABASE_URL=your-neon-database-url
```

Frontend `.env`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 5. Run the Applications

Backend:
```bash
cd backend
uv run main.py  # or uvicorn src.main:app --reload
```

Frontend:
```bash
cd frontend
npm run dev
```

## Key Changes in This Release

### Frontend Infrastructure
- Added missing configuration files (tsconfig.json, next.config.js, tailwind.config.js, postcss.config.js)
- Fixed path aliases and strict typing
- Implemented API rewrites to proxy /api/v1/:path* to http://localhost:8000
- Added proper Tailwind CSS directives in globals.css

### Backend Integrity
- Added missing __init__.py files across all backend directories
- Created missing user model with id, email, name, and timestamps
- Fixed TaskRepository count method using sqlalchemy.func.count()
- Removed duplicate CORS configuration
- Replaced deprecated datetime.utcnow() with datetime.now(timezone.utc)

### Authentication & Routing
- Updated auth links from /auth/login and /auth/signup to /login and /signup
- Fixed JWT middleware to correctly extract sub claim from Better Auth tokens
- Resolved TaskProvider vs TaskQueryProvider context error
- Replaced all <a> tags with Next.js <Link> components

## Testing the Application
1. Visit `http://localhost:3000` (or your configured frontend port)
2. Sign up for a new account
3. Log in with your credentials
4. Create a task and verify it appears in your task list
5. Verify that you can only see your own tasks (not other users' tasks)
6. Test the build process with `npm run build` (frontend) and `uv run` (backend)

## Troubleshooting
- If you encounter import errors in Python, ensure all __init__.py files are present
- If the frontend build fails, check that all configuration files exist and are properly configured
- If authentication doesn't work, verify that the JWT middleware is correctly extracting user information
- If API calls fail, confirm that the proxy configuration in next.config.js is correct