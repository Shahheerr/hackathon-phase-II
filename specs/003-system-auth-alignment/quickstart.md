# Quickstart Guide: System Auth Alignment

## Prerequisites

- Python 3.12+
- Node.js 18+ / npm
- UV package manager
- PostgreSQL (or Neon Serverless DB)

## Setup Instructions

### 1. Clone and Initialize Repository

```bash
git clone <repository-url>
cd <repository-name>
git checkout 003-system-auth-alignment
```

### 2. Backend Setup

```bash
cd backend
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
cd frontend
npm install
```

### 4. Environment Configuration

Create `.env` files for both backend and frontend:

**Backend (.env):**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
JWT_SECRET=your-super-secret-jwt-key-here-make-it-long-and-random
BCRYPT_ROUNDS=12
```

**Frontend (.env):**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_BASE_URL=http://localhost:3000
```

### 5. Database Setup

```bash
cd backend
# Activate your virtual environment first
alembic upgrade head
```

### 6. Run the Applications

**Backend:**
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

## Key Changes in This Feature

### Backend Changes
- Password truncation to 72 bytes before bcrypt hashing
- JWT implementation using PyJWT instead of python-jose
- DateTime handling updated from utcnow() to now(timezone.utc)
- CORS middleware duplicate parameter removed

### Frontend Changes
- Better Auth client updated to use createAuthClient instead of betterAuth
- JWT plugin properly configured with jwtClient()
- TaskQueryProvider and TaskProvider reconciled
- Jest config typo fixed (moduleNameMapping → moduleNameMapper)

## Testing the Implementation

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm run build
npm run test
```

### Manual Testing Flow
1. Visit http://localhost:3000
2. Register a new account (password ≤ 72 characters)
3. Verify login works without JWTPlugin errors
4. Create a task to verify full functionality
5. Check that all endpoints return 200 status codes