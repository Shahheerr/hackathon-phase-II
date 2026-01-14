# Data Model: System Auth Alignment

## Entity: User Account

### Fields
- `id`: string/UUID - Unique identifier for the user
- `email`: string - User's email address (unique, validated)
- `password`: string - Hashed password (max 72 bytes before hashing)
- `username`: string - User's display name
- `created_at`: datetime - Account creation timestamp (timezone-aware)
- `updated_at`: datetime - Last update timestamp (timezone-aware)
- `is_active`: boolean - Account status flag

### Validation Rules
- Email must be properly formatted
- Password must be ≤ 72 bytes before bcrypt hashing
- Email must be unique across all users

### Relationships
- Has many: Authentication Sessions
- Has many: User Tasks (via foreign key)

## Entity: Authentication Session

### Fields
- `id`: string/UUID - Unique session identifier
- `user_id`: string/UUID - Foreign key to User Account
- `session_token`: string - JWT token identifier
- `expires_at`: datetime - Session expiration (timezone-aware)
- `created_at`: datetime - Session creation timestamp (timezone-aware)
- `last_accessed`: datetime - Last usage timestamp (timezone-aware)

### Validation Rules
- Session must be associated with a valid user
- Session must not be expired when accessed
- Session token must be valid JWT format

### Relationships
- Belongs to: User Account
- Is unique: per user session

## Entity: API Configuration

### Fields
- `base_url`: string - Backend API base URL
- `auth_strategy`: string - Authentication method (e.g., "jwt", "session")
- `cors_origin`: string - Allowed origin for cross-origin requests
- `jwt_secret`: string - Secret key for JWT signing (stored securely)

### Validation Rules
- Base URL must be a valid URL format
- Auth strategy must be one of allowed values
- JWT secret must meet security requirements

## Entity: Frontend Build Process

### Fields
- `build_config`: object - Configuration settings for build process
- `typescript_enabled`: boolean - Whether TypeScript compilation is active
- `lint_enabled`: boolean - Whether linting is enabled
- `test_enabled`: boolean - Whether testing is included in build

### Validation Rules
- Build configuration must be valid for the build system
- All enabled features must have proper configurations