from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
import os
from dotenv import load_dotenv

from backend.src.models.database import get_session
from backend.src.services.task_service import (
    create_task,
    get_user_tasks,
    get_task_by_id,
    update_task,
    delete_task,
    toggle_completion
)
from backend.src.models.task import Task, TaskUpdate, TaskRead
from backend.src.api.deps import get_current_user_id, verify_user_id_match

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="Todo Backend API",
    description="REST API for managing todo tasks with user scoping",
    version="1.0.0"
)


@app.on_event("startup")
def on_startup():
    """Initialize database tables on startup"""
    from backend.src.models.database import create_db_and_tables
    create_db_and_tables()


@app.post("/api/{user_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task_endpoint(
    user_id: str, 
    task: Task, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Create a new task for a user"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        # Set the user_id from the path parameter to ensure consistency
        task.user_id = user_id
        return create_task(session, task)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/api/{user_id}/tasks", response_model=List[TaskRead])
def get_user_tasks_endpoint(
    user_id: str, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Retrieve all tasks for a user"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        return get_user_tasks(session, user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/api/{user_id}/tasks/{task_id}", response_model=TaskRead)
def get_task_by_id_endpoint(
    user_id: str, 
    task_id: int, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Retrieve a specific task"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        task = get_task_by_id(session, task_id, user_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.put("/api/{user_id}/tasks/{task_id}", response_model=TaskRead)
def update_task_endpoint(
    user_id: str, 
    task_id: int, 
    task_update: TaskUpdate, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Update a specific task"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        task = update_task(session, task_id, user_id, task_update)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.patch("/api/{user_id}/tasks/{task_id}/complete", response_model=TaskRead)
def toggle_task_completion_endpoint(
    user_id: str, 
    task_id: int, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Toggle the completion status of a task"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        task = toggle_completion(session, task_id, user_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.delete("/api/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_endpoint(
    user_id: str, 
    task_id: int, 
    session: Session = Depends(get_session),
    token_user_id: str = Depends(get_current_user_id)
):
    """Delete a specific task"""
    # Verify that the user_id in the route matches the user_id in the token
    verify_user_id_match(user_id, token_user_id)
    
    try:
        success = delete_task(session, task_id, user_id)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        return
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


# Health check endpoint
@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}