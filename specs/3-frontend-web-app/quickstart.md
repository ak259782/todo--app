# Quickstart Guide: Next.js Frontend Web Application

## Overview
This guide provides instructions for setting up and running the Todo frontend application with Better Auth integration and secured API communication.

## Prerequisites
- Node.js 18+ (for Next.js frontend)
- npm or yarn package manager
- Access to the backend API (FastAPI server running)
- Better Auth account and configuration

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Install Dependencies
```bash
cd frontend
npm install
# or
yarn install
```

### 3. Configure Environment Variables
Create a `.env.local` file in the frontend directory with the following variables:
```env
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret
BACKEND_API_URL=http://localhost:8000
```

### 4. Run the Application
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`.

## Authentication Flow

### User Registration
1. Navigate to `/signup` on the frontend
2. Enter email, password, and name
3. Better Auth will create the account and establish a session
4. JWT token is automatically managed by Better Auth

### User Login
1. Navigate to `/login` on the frontend
2. Enter email and password
3. Better Auth validates credentials and establishes a session
4. JWT token is automatically managed by Better Auth

### API Requests with Authentication
All API requests to backend endpoints require a valid JWT token. The frontend automatically:
1. Retrieves the JWT token from the auth session
2. Attaches it to the Authorization header (`Authorization: Bearer <token>`)
3. Makes the API request with proper authentication

## API Integration

### Making Authenticated Requests
The frontend provides a utility function for making authenticated API requests:

```javascript
import { makeAuthenticatedRequest } from '../utils/auth';

// Example: Get user's tasks
const response = await makeAuthenticatedRequest(`/api/${userId}/tasks`);
const tasks = await response.json();

// Example: Create a new task
const response = await makeAuthenticatedRequest(`/api/${userId}/tasks`, {
  method: 'POST',
  body: JSON.stringify({ description: 'New task' })
});
const newTask = await response.json();
```

### Error Handling
The application handles authentication errors by:
- Automatically redirecting unauthenticated users to the login page
- Removing invalid/expired tokens from storage
- Providing user-friendly error messages

## Architecture Overview
- **Frontend**: Next.js 16+ with App Router for page routing
- **Authentication**: Better Auth for user management and session handling
- **Styling**: Tailwind CSS for utility-first styling approach
- **API Communication**: Axios for HTTP requests with automatic JWT attachment
- **State Management**: Built-in React state with potential for Redux/Zustand if needed

## Development
To run in development mode:
```bash
npm run dev
# or
yarn dev
```

To build for production:
```bash
npm run build
# or
yarn build
```

To run tests:
```bash
npm run test
# or
yarn test
```

## Troubleshooting
- If authentication isn't working, ensure NEXTAUTH_URL matches your frontend URL
- If API requests fail, verify BACKEND_API_URL points to your running backend server
- For styling issues, check that Tailwind CSS is properly configured in your build process