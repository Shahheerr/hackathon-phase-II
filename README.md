# TaskFlow - Full-Stack Todo Application

A modern, production-ready task management application built with Next.js 15, FastAPI, and Neon PostgreSQL. This is a Phase II implementation featuring user authentication, multi-tenancy, and premium UI design.

![Phase II Badge](https://img.shields.io/badge/Phase-II-indigo)
![Next.js](https://img.shields.io/badge/Next.js-15+-black)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Neon-blue)
![Better Auth](https://img.shields.io/badge/Auth-Better%20Auth-purple)

## 🌟 Features

### Authentication & Security
- ✅ Secure signup/login with Better Auth
- ✅ JWT-based session management (24-hour expiry)
- ✅ httpOnly cookies for XSS protection
- ✅ Shared secret (BETTER_AUTH_SECRET) for token verification

### Task Management (CRUD)
- ✅ Create tasks with title and optional description
- ✅ Read user-specific tasks with pagination
- ✅ Update task title, description, and completion status
- ✅ Delete tasks permanently
- ✅ Filter by All/Active/Completed

### Multi-Tenancy
- ✅ Complete user isolation - users only see their own tasks
- ✅ All queries filtered by user_id
- ✅ Unauthorized access returns 401/404

### Premium UI Design
- ✅ Glassmorphism effects
- ✅ Gradient backgrounds and text
- ✅ Smooth animations and transitions
- ✅ Responsive design
- ✅ Progress tracking with stats

## 🛠️ Tech Stack

### Frontend
- **Framework:** Next.js 15+ (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **State Management:** React Query, React Context
- **Authentication:** Better Auth Client

### Backend
- **Framework:** FastAPI (Python 3.12+)
- **ORM:** SQLModel
- **Validation:** Pydantic v2
- **Authentication:** PyJWT, Passlib (bcrypt)

### Database
- **Database:** Neon Serverless PostgreSQL
- **Migrations:** SQLModel auto-migration

## 📁 Project Structure

```
/
├── frontend/                 # Next.js application
│   ├── src/
│   │   ├── app/             # App Router pages
│   │   │   ├── (auth)/      # Login/Signup pages
│   │   │   ├── (dashboard)/ # Protected dashboard
│   │   │   └── api/         # API routes (proxy)
│   │   ├── components/      # React components
│   │   ├── contexts/        # React contexts
│   │   └── lib/             # Utilities and API client
│   └── package.json
│
├── backend/                  # FastAPI application
│   ├── src/
│   │   ├── api/             # API endpoints
│   │   ├── database/        # Database config
│   │   ├── middleware/      # Auth middleware
│   │   ├── models/          # SQLModel models
│   │   ├── repositories/    # Data access layer
│   │   ├── services/        # Business logic
│   │   └── main.py          # FastAPI app
│   └── pyproject.toml
│
└── specs/                    # SDD documentation
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.12+
- UV package manager (recommended) or pip
- Neon PostgreSQL database

### 1. Clone and Setup Environment

```bash
# Clone the repository
git clone <repository-url>
cd Hackathon-II

# Copy environment files
cp .env.example .env
```

### 2. Configure Environment Variables

Edit `.env` with your credentials:

```env
# Backend Environment Variables
DATABASE_URL="postgresql://username:password@host:5432/database?sslmode=require"
BETTER_AUTH_SECRET="your-super-secret-jwt-key-minimum-32-characters"

# Frontend Environment Variables
NEXT_PUBLIC_API_URL="http://localhost:8000"
NEXT_PUBLIC_BETTER_AUTH_URL="http://localhost:3000"
```

Also create `frontend/.env.local`:
```env
DATABASE_URL="postgresql://username:password@host:5432/database?sslmode=require"
BETTER_AUTH_SECRET="your-super-secret-jwt-key-minimum-32-characters"
BACKEND_URL="http://localhost:8000"
```

### 3. Setup Backend

```bash
cd backend

# Install dependencies with UV (recommended)
uv sync

# Or with pip
pip install -r requirements.txt

# Run the server
uvicorn src.main:app --reload --port 8000
```

### 4. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

### 5. Initialize Database

For Better Auth, run the SQL schema in your Neon database:
```sql
-- Located at frontend/schema.sql
```

## 📖 API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/signup` | Create new user |
| POST | `/api/v1/login` | Authenticate user |
| GET | `/api/v1/tasks` | Get user's tasks |
| POST | `/api/v1/tasks` | Create new task |
| PATCH | `/api/v1/tasks/{id}` | Update task |
| DELETE | `/api/v1/tasks/{id}` | Delete task |
| GET | `/api/health` | Health check |

## ✅ Success Criteria

- [x] **Successful Build:** Both frontend and backend pass linting and build
- [x] **End-to-End Flow:** User can register, login, create tasks, refresh and see tasks
- [x] **Security Validation:** API without token returns 401
- [x] **Database Integrity:** Tasks correctly mapped to user_id
- [x] **Swagger Documentation:** Available at /docs

## 🧪 Testing

### Frontend
```bash
cd frontend
npm test
```

### Backend
```bash
cd backend
pytest
```

## 📊 Non-Functional Requirements

- **Performance:** Auth/CRUD requests respond in <500ms (95th percentile)
- **Persistence:** Data survives server restarts (Neon PostgreSQL)
- **Type Safety:** 100% TypeScript coverage (frontend), strict Python type hints (backend)

## 🔒 Security Features

1. **JWT Tokens:** Signed with BETTER_AUTH_SECRET, 24-hour expiry
2. **Password Hashing:** bcrypt with salt
3. **CORS:** Restricted to authorized frontend origin
4. **XSS Protection:** httpOnly cookies for session
5. **User Isolation:** All queries filtered by user_id

## 📝 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- [Next.js](https://nextjs.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Better Auth](https://better-auth.com/)
- [Neon](https://neon.tech/)
- [Tailwind CSS](https://tailwindcss.com/)