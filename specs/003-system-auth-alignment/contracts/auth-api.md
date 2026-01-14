# API Contracts: System Auth Alignment

## Authentication Endpoints

### POST /api/auth/register

**Description**: Register a new user account

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "username": "johndoe"
}
```

**Response (201 Created)**:
```json
{
  "id": "user-uuid",
  "email": "user@example.com",
  "username": "johndoe",
  "created_at": "2026-01-06T10:00:00Z"
}
```

**Validation**:
- Email must be properly formatted
- Password must be ≤ 72 bytes before hashing
- Username must be unique

**Error Responses**:
- 400: Invalid input format
- 409: Email already exists

### POST /api/auth/login

**Description**: Authenticate user and return JWT token

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (200 OK)**:
```json
{
  "access_token": "jwt-token-string",
  "token_type": "bearer",
  "expires_in": 86400
}
```

**Error Responses**:
- 401: Invalid credentials
- 422: Validation error

### POST /api/auth/logout

**Description**: Invalidate user session

**Headers**:
```
Authorization: Bearer {token}
```

**Response (200 OK)**:
```json
{
  "message": "Successfully logged out"
}
```

## User Management Endpoints

### GET /api/users/me

**Description**: Get current user information

**Headers**:
```
Authorization: Bearer {token}
```

**Response (200 OK)**:
```json
{
  "id": "user-uuid",
  "email": "user@example.com",
  "username": "johndoe",
  "created_at": "2026-01-06T10:00:00Z"
}
```

**Error Responses**:
- 401: Unauthorized (invalid/expired token)

### PUT /api/users/me

**Description**: Update current user information

**Headers**:
```
Authorization: Bearer {token}
```

**Request**:
```json
{
  "username": "newusername",
  "email": "newemail@example.com"
}
```

**Response (200 OK)**:
```json
{
  "id": "user-uuid",
  "email": "newemail@example.com",
  "username": "newusername",
  "updated_at": "2026-01-06T11:00:00Z"
}
```

## Health Check Endpoints

### GET /health

**Description**: Check backend health status

**Response (200 OK)**:
```json
{
  "status": "healthy",
  "timestamp": "2026-01-06T10:00:00Z"
}
```

### GET /docs

**Description**: OpenAPI documentation endpoint

**Response (200 OK)**: Swagger UI interface