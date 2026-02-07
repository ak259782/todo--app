# Todo Application API Documentation

## Overview
This document provides documentation for the Todo application API, including authentication requirements and usage guidelines.

## Authentication
All API endpoints require JWT authentication. You must include an Authorization header with the format: `Authorization: Bearer <your-jwt-token>`

To obtain a JWT token:
1. Register a new user at `/signup` or login at `/login`
2. The authentication system will return a JWT token
3. Include this token in the Authorization header for all subsequent requests

## API Endpoints

### Task Management

#### GET /api/{user_id}/tasks
Retrieve all tasks for a specific user.

**Parameters**:
- `user_id` (path): The ID of the user whose tasks to retrieve (must match the user ID in the JWT token)

**Headers**:
- `Authorization: Bearer <token>` (required)

**Response**:
- `200 OK`: Returns an array of task objects
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: User not found

#### POST /api/{user_id}/tasks
Create a new task for a user.

**Parameters**:
- `user_id` (path): The ID of the user creating the task (must match the user ID in the JWT token)

**Headers**:
- `Authorization: Bearer <token>` (required)

**Request Body**:
```json
{
  "description": "Task description (max 500 chars)",
  "completed": false
}
```

**Response**:
- `201 Created`: Returns the created task object
- `400 Bad Request`: Invalid input data
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: User not found

#### GET /api/{user_id}/tasks/{id}
Retrieve a specific task.

**Parameters**:
- `user_id` (path): The ID of the user (must match the user ID in the JWT token)
- `id` (path): The ID of the task to retrieve

**Headers**:
- `Authorization: Bearer <token>` (required)

**Response**:
- `200 OK`: Returns the requested task object
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: Task not found

#### PUT /api/{user_id}/tasks/{id}
Update a specific task.

**Parameters**:
- `user_id` (path): The ID of the user (must match the user ID in the JWT token)
- `id` (path): The ID of the task to update

**Headers**:
- `Authorization: Bearer <token>` (required)

**Request Body**:
```json
{
  "description": "Updated task description (max 500 chars)",
  "completed": true
}
```

**Response**:
- `200 OK`: Returns the updated task object
- `400 Bad Request`: Invalid input data
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: Task not found

#### DELETE /api/{user_id}/tasks/{id}
Delete a specific task.

**Parameters**:
- `user_id` (path): The ID of the user (must match the user ID in the JWT token)
- `id` (path): The ID of the task to delete

**Headers**:
- `Authorization: Bearer <token>` (required)

**Response**:
- `204 No Content`: Task deleted successfully
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: Task not found

#### PATCH /api/{user_id}/tasks/{id}/complete
Toggle the completion status of a task.

**Parameters**:
- `user_id` (path): The ID of the user (must match the user ID in the JWT token)
- `id` (path): The ID of the task to update

**Headers**:
- `Authorization: Bearer <token>` (required)

**Response**:
- `200 OK`: Returns the updated task object with toggled completion status
- `401 Unauthorized`: Invalid or missing token
- `403 Forbidden`: User ID in token doesn't match user ID in path
- `404 Not Found`: Task not found

## Error Handling
The API returns appropriate HTTP status codes for different scenarios:
- `400 Bad Request`: When the request contains invalid data
- `401 Unauthorized`: When authentication credentials are invalid or missing
- `403 Forbidden`: When a user attempts to access resources that don't belong to them
- `404 Not Found`: When the requested resource doesn't exist
- `500 Internal Server Error`: When an unexpected server error occurs

## Rate Limiting
The API implements rate limiting to prevent abuse. Exceeding the rate limit will result in a `429 Too Many Requests` response.

## CORS Policy
The API allows requests from the frontend origin only. Cross-origin requests from other domains will be rejected.