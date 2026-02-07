# Data Model: Frontend State Management

## Overview
This document defines the frontend data model for the Todo application, focusing on client-side state management, data structures, and how they relate to the backend API entities.

## Frontend-Specific Entities

### TaskClient
Represents a todo item in the frontend state, mirroring the backend Task entity with additional UI-specific properties.

**Fields**:
- `id`: number (Primary Key)
  - Unique identifier for the task
  - Matches the backend task ID
- `description`: string (Max length: 500 characters)
  - The content/description of the task
  - Required field
- `completed`: boolean
  - Indicates whether the task is completed
  - Default value: false
- `user_id`: string (Max length: 100 characters)
  - Links the task to a specific user
  - Comes from the authenticated user context
- `created_at`: Date (ISO string)
  - When the task was created
  - Comes from backend response
- `updated_at`: Date (ISO string)
  - When the task was last updated
  - Comes from backend response
- `isSaving`: boolean (UI State)
  - Tracks if the task is currently being saved to the backend
  - Used for loading indicators
- `hasError`: boolean (UI State)
  - Indicates if there was an error saving this task
  - Used for error feedback

**Validation Rules**:
- `description` must be between 1 and 500 characters
- `user_id` must match the authenticated user
- `id` must be unique within the user's task list

### AuthSession
Represents the current authentication state on the frontend.

**Fields**:
- `user`: User object (optional)
  - The currently authenticated user
  - Null if not authenticated
- `accessToken`: string (optional)
  - The JWT token for API authentication
  - Empty if not authenticated
- `isLoading`: boolean
  - Whether authentication state is being determined
  - Used for loading states during auth checks
- `error`: string (optional)
  - Any error message from authentication operations
  - Empty if no error

**Validation Rules**:
- If `accessToken` exists, `user` must also exist
- If `user` exists, `accessToken` must also exist

### User (Frontend Representation)
Represents user information available on the frontend.

**Fields**:
- `id`: string (Primary Key)
  - Unique identifier for the user
  - Comes from Better Auth
- `email`: string (Email format)
  - User's email address
  - Required for identification
- `name`: string (optional)
  - User's display name
  - May be null if not provided

**Validation Rules**:
- `email` must be a valid email format
- `id` must be present and not empty

## State Management Structure

### Global State Shape
```javascript
{
  auth: {
    user: User | null,
    accessToken: string | null,
    isLoading: boolean,
    error: string | null
  },
  tasks: {
    items: { [id: number]: TaskClient },  // Normalized task data
    ids: number[],                        // Ordered list of task IDs
    isLoading: boolean,                   // Whether tasks are being fetched
    isCreating: boolean,                  // Whether a task is being created
    error: string | null                  // Any error from task operations
  }
}
```

## API Data Transformation

### From API Response to Frontend State
- Backend `Task` objects are transformed to `TaskClient` objects
- Dates are converted from ISO strings to Date objects or kept as ISO strings
- Additional UI state properties (`isSaving`, `hasError`) are initialized to default values

### From Frontend State to API Request
- `TaskClient` objects are stripped of UI-specific properties before sending to API
- Only core properties (`description`, `completed`, etc.) are sent to backend
- User context is provided via JWT token in Authorization header, not in request body

## Relationships
- One AuthSession to Many Tasks (for the authenticated user)
- Tasks are filtered by the user_id in the AuthSession

## Constraints
- All API requests must include the JWT token from AuthSession
- Task operations are only allowed for the authenticated user
- No direct manipulation of task.user_id property after creation
- Frontend state should reflect backend state but may temporarily diverge during optimistic updates

## Caching Strategy
- Tasks are cached per user session
- Cache invalidated on user logout
- Short TTL (30 seconds) for task lists to ensure freshness
- Optimistic updates for better UX with error recovery