---
id: 1
title: Update Project Constitution
stage: constitution
date_iso: 2026-02-07
surface: agent
model: Qwen
feature: none
branch: main
user: Computer Corner
command: /sp.constitution
labels: ["constitution", "governance", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
---

# Update Project Constitution

## User Input

```
Project: Phase II – Todo Full-Stack Web Application

Core principles:
- Spec-Driven Development first (no implementation without an approved spec)
- Zero manual coding; all source code generated via Claude Code
- Backward compatibility with Phase I domain behavior
- Clear separation of frontend, backend, and data layers
- Secure, multi-user design by default

Key standards:
- Every feature must have:
  - A Markdown Spec
  - A Plan
  - Task breakdown
  - Claude-generated implementation
- REST API must be deterministic and versionable
- Frontend and backend must communicate only via defined HTTP contracts
- Authentication and authorization must be enforced for all user data access

Architecture standards:
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- All Todo operations must be user-scoped

Security standards:
- All API requests must require JWT authentication
- Backend must:
  - Extract `Authorization: Bearer <token>`
  - Verify token signature using shared secret
  - Decode user identity from token
  - Enforce that `{user_id}` in route matches token user
- No cross-user data access is allowed
- Unauthorized or mismatched access must return proper HTTP errors

API contract (must be preserved):
- GET    /api/{user_id}/tasks
- POST   /api/{user_id}/tasks
- GET    /api/{user_id}/tasks/{id}
- PUT    /api/{user_id}/tasks/{id}
- DELETE /api/{user_id}/tasks/{id}
- PATCH  /api/{user_id}/tasks/{id}/complete

Todo domain standards:
- Each task includes:
  - Unique ID
  - Description
  - Completion status
  - Owner (user_id)
- Core operations:
  - Add, update, delete, list, toggle completion
- Behavior must match Phase I semantics

Constraints:
- No console interface
- No in-memory storage
- No bypassing authentication
- No manual code edits
- Specs must be explicit and unambiguous
- English-only specifications

Success criteria:
- Fully functional multi-user web app
- Responsive Next.js frontend
- Secure REST API with JWT verification
- All Todo operations scoped per user
- Data persists in Neon PostgreSQL
- All code generated solely from specs via Claude Code
- Phase II passes all functional and security requirements without manual fixes
```

## Response Summary

Updated the project constitution at `.specify/memory/constitution.md` to reflect the principles and standards for the Phase II Todo Full-Stack Web Application project. The new constitution includes sections for Core Principles, Key Standards, Architecture Standards, Security Standards, API Contract, Todo Domain Standards, Constraints, and Success Criteria. The constitution enforces Spec-Driven Development, zero manual coding, backward compatibility, clear separation of concerns, and secure multi-user design.

## Outcome

The constitution has been successfully updated with version 1.0.0, ratified on 2026-02-07. All principles from the user input have been incorporated into the appropriate sections of the constitution document. The document now serves as the governing framework for all development activities for the Phase II Todo Full-Stack Web Application project.