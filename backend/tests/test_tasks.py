import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from backend.src.api.main import app
from backend.src.models.database import get_session
from backend.src.models.task import Task


# Create a test database engine with in-memory SQLite
@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(bind=engine)
    
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_create_task(client: TestClient, session: Session):
    """Test creating a new task"""
    user_id = "test_user_123"
    task_data = {
        "description": "Test task description",
        "user_id": user_id
    }
    
    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["description"] == task_data["description"]
    assert data["user_id"] == user_id
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_get_user_tasks(client: TestClient, session: Session):
    """Test retrieving all tasks for a user"""
    user_id = "test_user_123"
    
    # Create a few tasks for the user
    task_data_1 = {"description": "Task 1", "user_id": user_id}
    task_data_2 = {"description": "Task 2", "user_id": user_id}
    
    client.post(f"/api/{user_id}/tasks", json=task_data_1)
    client.post(f"/api/{user_id}/tasks", json=task_data_2)
    
    response = client.get(f"/api/{user_id}/tasks")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 2
    assert data[0]["description"] == "Task 1"
    assert data[1]["description"] == "Task 2"


def test_get_specific_task(client: TestClient, session: Session):
    """Test retrieving a specific task"""
    user_id = "test_user_123"
    task_data = {"description": "Specific task", "user_id": user_id}
    
    # Create a task first
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]
    
    # Retrieve the specific task
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == task_id
    assert data["description"] == "Specific task"
    assert data["user_id"] == user_id


def test_update_task(client: TestClient, session: Session):
    """Test updating a task"""
    user_id = "test_user_123"
    task_data = {"description": "Original task", "user_id": user_id}
    
    # Create a task first
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]
    
    # Update the task
    update_data = {"description": "Updated task", "completed": True}
    response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == task_id
    assert data["description"] == "Updated task"
    assert data["completed"] is True


def test_toggle_completion(client: TestClient, session: Session):
    """Test toggling task completion status"""
    user_id = "test_user_123"
    task_data = {"description": "Toggle task", "user_id": user_id}
    
    # Create a task first
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]
    
    # Initially the task should not be completed
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["completed"] is False
    
    # Toggle completion
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete")
    assert response.status_code == 200
    assert response.json()["completed"] is True
    
    # Toggle again to make sure it goes back to False
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete")
    assert response.status_code == 200
    assert response.json()["completed"] is False


def test_delete_task(client: TestClient, session: Session):
    """Test deleting a task"""
    user_id = "test_user_123"
    task_data = {"description": "Task to delete", "user_id": user_id}
    
    # Create a task first
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]
    
    # Verify the task exists
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200
    
    # Delete the task
    response = client.delete(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 204
    
    # Verify the task no longer exists
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 404


def test_health_check(client: TestClient):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}