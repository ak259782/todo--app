# Quickstart Guide: Authentication & API Security

## Overview
This guide provides instructions for setting up and running the Todo application with Better Auth authentication and JWT-based security.

## Prerequisites
- Node.js 18+ (for Next.js frontend)
- npm or yarn package manager
- Python 3.13+
- pip package manager
- Access to Neon PostgreSQL database instance
- Better Auth account and configuration

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Configure Environment Variables
Create a `.env.local` file in the frontend directory with the following variables:
```env
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret
DATABASE_URL=postgresql://username:password@ep-dry-snowflake.us-east-1.aws.neon.tech/dbname
```

Create a `.env` file in the backend directory with the following variables:
```env
SECRET_KEY=your-jwt-signing-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=postgresql://username:password@ep-dry-snowflake.us-east-1.aws.neon.tech/dbname
```

### 3. Install Frontend Dependencies
```bash
cd frontend
npm install
# or
yarn install
```

### 4. Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 5. Initialize the Database
Run the following command to create the necessary tables:
```bash
cd backend
python -c "
from backend.src.models.database import engine
from backend.src.models.task import Task
from sqlmodel import SQLModel

SQLModel.metadata.create_all(engine)
"
```

### 6. Run the Applications
Start the frontend:
```bash
cd frontend
npm run dev
# or
yarn dev
```

Start the backend:
```bash
cd backend
uvicorn backend.src.api.main:app --reload --port 8000
```

The frontend will be available at `http://localhost:3000` and the backend API at `http://localhost:8000`.

## Authentication Flow

### User Registration
1. Navigate to `/signup` on the frontend
2. Enter email, password, and name
3. Better Auth will create the account and issue a JWT token
4. Token is automatically attached to API requests

### User Login
1. Navigate to `/login` on the frontend
2. Enter email and password
3. Better Auth validates credentials and issues a JWT token
4. Token is automatically attached to API requests

### API Requests with Authentication
All API requests to endpoints like `/api/{user_id}/tasks` require a valid JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

The backend will:
1. Extract the token from the Authorization header
2. Verify the JWT signature using the shared secret
3. Decode the user identity from the token
4. Ensure the user_id in the token matches the user_id in the route
5. Execute the request if all validations pass

## Testing
Run the frontend tests using Jest:
```bash
cd frontend
npm test
# or
yarn test
```

Run the backend tests using pytest:
```bash
cd backend
pytest tests/
```

## Architecture Overview
- **Frontend**: Next.js with Better Auth for user authentication
- **Token Management**: JWT tokens issued upon login/signup
- **Backend Security**: FastAPI with JWT verification middleware
- **Authorization**: User-scoped access enforcement comparing token user_id with route user_id
- **Database**: Neon PostgreSQL with secure connection