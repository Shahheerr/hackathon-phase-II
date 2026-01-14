# Data Model: Authentication System

## User Session Entity
**Description**: Represents the authenticated state of a user in the application
- **Fields**:
  - id: string (unique identifier)
  - userId: string (reference to user)
  - email: string (user email)
  - name: string (user name)
  - role: string (user role/permissions)
  - createdAt: Date (session creation time)
  - expiresAt: Date (session expiration time)
  - isActive: boolean (session validity)

## User Entity
**Description**: Represents a registered user in the system
- **Fields**:
  - id: string (unique identifier)
  - email: string (unique, indexed)
  - name: string (user display name)
  - passwordHash: string (bcrypt hash)
  - createdAt: Date (account creation time)
  - updatedAt: Date (last update time)
  - isActive: boolean (account status)
  - emailVerified: boolean (verification status)

## Authentication Token Entity
**Description**: Secure credential that validates user identity and permits access to protected resources
- **Fields**:
  - token: string (JWT token string)
  - userId: string (reference to user)
  - type: string (bearer, refresh, etc.)
  - expiresAt: Date (token expiration time)
  - createdAt: Date (token creation time)
  - isValid: boolean (token validity)

## Validation Rules
- Email must be valid format and unique
- Password must be properly hashed with bcrypt (max 72 bytes)
- Session and token expiration times must be in the future
- User roles must be from predefined set of valid roles

## State Transitions
- User Registration: Unregistered → Pending Verification → Active
- Session: Created → Active → Expired/Inactive
- Token: Issued → Active → Expired/Revoked