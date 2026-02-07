# Data Model: Authentication & API Security

## Overview
This document defines the data model for the Authentication & API Security feature, specifying the entities, their attributes, relationships, and validation rules related to authentication and authorization.

## Entities

### User (Extended)
Represents a registered user with credentials managed by Better Auth, extending the existing User entity from the Todo domain.

**Fields**:
- `id`: String (Primary Key, Max length: 100 characters)
  - Unique identifier for the user
  - Provided by Better Auth
- `email`: String (Email, Max length: 255 characters)
  - User's email address
  - Required for authentication
- `name`: String (Text, Max length: 255 characters)
  - User's display name
  - Optional field
- `created_at`: DateTime (Timestamp)
  - When the user account was created
  - Auto-populated by Better Auth
- `updated_at`: DateTime (Timestamp)
  - When the user account was last updated
  - Auto-updated by Better Auth

**Validation Rules**:
- `email` must be a valid email format
- `email` must be unique across all users
- `id` must be present and not empty

### JWT Token
Represents a JSON Web Token containing user identity and authentication claims.

**Fields**:
- `token`: String (JWT format)
  - The encoded JWT token string
  - Contains user identity and expiration claims
- `user_id`: String (Foreign Key, Max length: 100 characters)
  - Links to the user who owns this token
  - Extracted from the token payload
- `expires_at`: DateTime (Timestamp)
  - When the token expires
  - Extracted from the token payload
- `issued_at`: DateTime (Timestamp)
  - When the token was issued
  - Extracted from the token payload

**Validation Rules**:
- `token` must be a valid JWT format (header.payload.signature)
- `user_id` must correspond to an existing user
- `expires_at` must be in the future
- `issued_at` must be before `expires_at`

### Authenticated Session
Represents an active authentication session on the frontend.

**Fields**:
- `user`: User object
  - The user associated with this session
  - Contains user identity information
- `accessToken`: String (JWT)
  - The current access token for this session
  - Used for API authentication
- `expiresAt`: DateTime (Timestamp)
  - When the session expires
  - Based on token expiration
- `status`: String (Enum: 'active', 'expired', 'invalid')
  - Current status of the session
  - Determines if requests can be made

**Validation Rules**:
- `accessToken` must be a valid JWT token
- `expiresAt` must be consistent with the token's expiration
- `status` must be one of the allowed values

## Relationships
- One User to Many JWT Tokens (historical tokens)
- One User to One Active Authenticated Session

## Constraints
- All JWT tokens must be signed with the shared secret
- Token expiration times must be validated on each request
- User identity from token must match the user_id in the API route
- No cross-user data access is allowed based on token validation

## Security Considerations
- JWT tokens should be stored securely on the frontend
- Tokens must be transmitted over HTTPS only
- Token refresh mechanisms should be considered for long-lived sessions
- Revocation mechanisms should be implemented for logout functionality