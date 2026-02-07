from sqlmodel import Session, select
from typing import List, Optional
from backend.src.models.task import Task, TaskUpdate, TaskRead


def create_task(session: Session, task: Task) -> TaskRead:
    """
    Create a new task in the database

    Args:
        session: Database session
        task: Task object to create

    Returns:
        TaskRead: The created task
    """
    # Ensure the task is not completed by default if not specified
    if task.completed is None:
        task.completed = False
    
    # Create the task in the database
    db_task = task  # Use the task directly since it's already a Task instance
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    # Convert to TaskRead format for response
    return TaskRead(
        id=db_task.id,
        description=db_task.description,
        completed=db_task.completed,
        user_id=db_task.user_id,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )


def get_user_tasks(session: Session, user_id: str) -> List[TaskRead]:
    """
    Get all tasks for a specific user

    Args:
        session: Database session
        user_id: ID of the user whose tasks to retrieve

    Returns:
        List[TaskRead]: List of tasks for the user
    """
    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return [
        TaskRead(
            id=task.id,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        ) for task in tasks
    ]


def get_task_by_id(session: Session, task_id: int, user_id: str) -> Optional[TaskRead]:
    """
    Get a specific task by ID for a user

    Args:
        session: Database session
        task_id: ID of the task to retrieve
        user_id: ID of the user who owns the task

    Returns:
        TaskRead: The requested task or None if not found
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    if task:
        return TaskRead(
            id=task.id,
            description=task.description,
            completed=task.completed,
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
    return None


def update_task(session: Session, task_id: int, user_id: str, task_update: TaskUpdate) -> Optional[TaskRead]:
    """
    Update a specific task

    Args:
        session: Database session
        task_id: ID of the task to update
        user_id: ID of the user who owns the task
        task_update: Updated task data

    Returns:
        TaskRead: The updated task or None if not found
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = session.exec(statement)
    task = result.first()

    if not task:
        return None

    # Update the task with new values
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    # Update the timestamp
    from datetime import datetime
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return TaskRead(
        id=task.id,
        description=task.description,
        completed=task.completed,
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


def toggle_completion(session: Session, task_id: int, user_id: str) -> Optional[TaskRead]:
    """
    Toggle the completion status of a task

    Args:
        session: Database session
        task_id: ID of the task to update
        user_id: ID of the user who owns the task

    Returns:
        TaskRead: The updated task or None if not found
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = session.exec(statement)
    task = result.first()

    if not task:
        return None

    # Toggle the completion status
    task.completed = not task.completed

    # Update the timestamp
    from datetime import datetime
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return TaskRead(
        id=task.id,
        description=task.description,
        completed=task.completed,
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )


def delete_task(session: Session, task_id: int, user_id: str) -> bool:
    """
    Delete a specific task

    Args:
        session: Database session
        task_id: ID of the task to delete
        user_id: ID of the user who owns the task

    Returns:
        bool: True if task was deleted, False if not found
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = session.exec(statement)
    task = result.first()

    if not task:
        return False

    session.delete(task)
    session.commit()
    return True