# Research Summary: System Auth Alignment

## Decision: Better Auth Integration Pattern
**Rationale**: Based on Better Auth documentation, the correct pattern for frontend authentication is to use `createAuthClient` from `better-auth/client` with the jwtClient plugin for Next.js applications.
**Alternatives considered**: Direct use of `betterAuth` (server-side only), custom auth client implementations
**Chosen approach**: Use `createAuthClient` with `jwtClient` plugin for frontend authentication

## Decision: JWT Implementation Strategy
**Rationale**: PyJWT is the standard library for JWT handling in Python, replacing python-jose with better maintenance and documentation. FastAPI integration follows standard OAuth2PasswordBearer pattern with JWT decoding.
**Alternatives considered**: python-jose, Authlib, python-cryptography
**Chosen approach**: PyJWT with FastAPI OAuth2PasswordBearer security scheme

## Decision: Frontend Authentication Client Setup
**Rationale**: For Next.js 15+ with Better Auth, the pattern is to use `createAuthClient` from `better-auth/client` with the jwtClient plugin for token retrieval and management.
**Implementation**:
```typescript
import { createAuthClient } from "better-auth/client"
import { jwtClient } from "better-auth/client/plugins"

export const authClient = createAuthClient({
  plugins: [
    jwtClient()
  ]
})
```

## Decision: Backend JWT Middleware Pattern
**Rationale**: FastAPI JWT authentication follows the OAuth2PasswordBearer pattern with PyJWT for token verification, including proper error handling and token validation.
**Implementation**:
- Use OAuth2PasswordBearer for token extraction
- Use PyJWT for token decoding with proper algorithm specification
- Implement proper exception handling for expired/invalid tokens

## Decision: Password Truncation for bcrypt
**Rationale**: bcrypt has a 72-byte password limit. Truncating passwords to 72 bytes before hashing prevents ValueError while maintaining security for most use cases.
**Implementation**: Slice password strings to [:72] before passing to pwd_context.hash()

## Decision: DateTime Handling Update
**Rationale**: datetime.utcnow() is deprecated in Python 3.12+. Using datetime.now(timezone.utc) provides the same functionality with proper timezone awareness.
**Implementation**: Replace all datetime.utcnow() calls with datetime.now(timezone.utc)

## Decision: CORS Configuration
**Rationale**: Duplicate allow_credentials parameters in CORSMiddleware cause configuration conflicts. Only one parameter should be specified.
**Implementation**: Remove duplicate allow_credentials parameter to prevent conflicts