# Quickstart Guide: Todo Backend API

## Overview
This guide provides instructions for setting up and running the Todo Backend API locally.

## Prerequisites
- Python 3.13+
- pip package manager
- Access to Neon PostgreSQL database instance

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install fastapi sqlmodel uvicorn psycopg2-binary python-dotenv
```

### 4. Configure Environment Variables
Create a `.env` file in the project root with the following variables:
```env
DATABASE_URL=postgresql://username:password@ep-dry-snowflake.us-east-1.aws.neon.tech/dbname
```

### 5. Initialize the Database
Run the following command to create the necessary tables:
```bash
python -c "
from backend.src.models.database import engine
from backend.src.models.task import Task
from sqlmodel import SQLModel

SQLModel.metadata.create_all(engine)
"
```

### 6. Run the Application
```bash
uvicorn backend.src.api.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

## API Usage Examples

### Create a Task
```bash
curl -X POST http://localhost:8000/api/user123/tasks \
  -H "Content-Type: application/json" \
  -d '{"description": "Learn FastAPI"}'
```

### Get All Tasks for a User
```bash
curl http://localhost:8000/api/user123/tasks
```

### Get a Specific Task
```bash
curl http://localhost:8000/api/user123/tasks/1
```

### Update a Task
```bash
curl -X PUT http://localhost:8000/api/user123/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"description": "Master FastAPI", "completed": true}'
```

### Toggle Task Completion
```bash
curl -X PATCH http://localhost:8000/api/user123/tasks/1/complete
```

### Delete a Task
```bash
curl -X DELETE http://localhost:8000/api/user123/tasks/1
```

## Testing
Run the tests using pytest:
```bash
pytest tests/
```

## Architecture Overview
- **Models**: Defined in `backend/src/models/` using SQLModel
- **Services**: Business logic in `backend/src/services/`
- **API**: FastAPI routes in `backend/src/api/`
- **Database**: Neon PostgreSQL with connection pooling