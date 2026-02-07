<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: Core Principles, Key Standards, Architecture Standards, Security Standards, API Contract, Todo Domain Standards, Constraints, Success Criteria
Removed sections: N/A
Templates requiring updates: N/A (new file)
Follow-up TODOs: None
-->
# Phase II – Todo Full-Stack Web Application Constitution

## Core Principles

### Spec-Driven Development First
No implementation without an approved spec. All features must begin with a comprehensive specification document that defines behavior, interfaces, and acceptance criteria before any code is written.

### Zero Manual Coding
All source code must be generated via Claude Code. No manual code implementations are allowed. All code artifacts must be reproducible through automated generation processes from specifications.

### Backward Compatibility
Maintain backward compatibility with Phase I domain behavior. All core functionality and data models must remain consistent with the previous phase to ensure seamless transition for existing users.

### Clear Separation of Concerns
Enforce clear separation of frontend, backend, and data layers. Each layer must have well-defined interfaces and minimal coupling to enable independent development and maintenance.

### Secure, Multi-User Design
Design with security and multi-user support as fundamental requirements, not afterthoughts. Authentication and authorization must be built into every component from the start.

## Key Standards

### Feature Development Requirements
Every feature must have: a Markdown Spec, a Plan, Task breakdown, and Claude-generated implementation. No exceptions are allowed to this process.

### API Determinism
REST API must be deterministic and versionable. All endpoints must behave predictably and maintain consistent contracts across releases.

### Layer Communication
Frontend and backend must communicate only via defined HTTP contracts. Direct database access from frontend is prohibited.

### Authentication Enforcement
Authentication and authorization must be enforced for all user data access. No data operations are allowed without proper authentication.

## Architecture Standards

### Frontend Framework
Use Next.js 16+ with App Router for all frontend development. This ensures modern React patterns and optimal performance.

### Backend Framework
Use Python FastAPI for all backend services. This provides automatic API documentation and async capabilities.

### ORM Standard
Use SQLModel as the object-relational mapping tool. This combines SQLAlchemy and Pydantic for type-safe database operations.

### Database Platform
Use Neon Serverless PostgreSQL for all data persistence. This provides scalable, cloud-native PostgreSQL with serverless capabilities.

### Authentication System
Use Better Auth (JWT-based) for all authentication needs. This provides secure, standardized JWT handling.

### User-Scope Operations
All Todo operations must be user-scoped. No global operations are allowed that could affect data belonging to other users.

## Security Standards

### JWT Authentication Requirement
All API requests must require JWT authentication. No anonymous access to protected resources is permitted.

### Token Verification Process
Backend must: Extract `Authorization: Bearer <token>`, Verify token signature using shared secret, Decode user identity from token, Enforce that `{user_id}` in route matches token user.

### Access Control Enforcement
No cross-user data access is allowed. Unauthorized or mismatched access must return proper HTTP errors (401/403).

## API Contract (Must Be Preserved)

- GET    /api/{user_id}/tasks
- POST   /api/{user_id}/tasks
- GET    /api/{user_id}/tasks/{id}
- PUT    /api/{user_id}/tasks/{id}
- DELETE /api/{user_id}/tasks/{id}
- PATCH  /api/{user_id}/tasks/{id}/complete

## Todo Domain Standards

### Task Properties
Each task includes: Unique ID, Description, Completion status, Owner (user_id). No additional properties may be assumed without explicit specification.

### Core Operations
Support the following operations: Add, update, delete, list, toggle completion. All operations must be atomic and consistent.

### Behavioral Consistency
Behavior must match Phase I semantics. Any deviation must be explicitly documented and approved.

## Constraints

### Prohibited Technologies
No console interface implementation. No in-memory storage solutions. No bypassing authentication mechanisms.

### Process Requirements
No manual code edits are allowed. All specifications must be explicit and unambiguous. All development must be in English only.

## Success Criteria

### Functional Requirements
Deliver a fully functional multi-user web application with responsive Next.js frontend and secure REST API with JWT verification.

### Technical Requirements
Ensure all Todo operations are properly scoped per user, data persists in Neon PostgreSQL, and all code is generated solely from specs via Claude Code.

### Quality Assurance
Phase II must pass all functional and security requirements without manual fixes. The application must be deployable and maintainable according to the defined architecture.

## Governance

This constitution governs all development activities for the Phase II Todo Full-Stack Web Application. All team members must comply with these principles and standards. Amendments to this constitution require formal approval and documentation of the changes and their impact on existing systems.

**Version**: 1.0.0 | **Ratified**: 2026-02-07 | **Last Amended**: 2026-02-07