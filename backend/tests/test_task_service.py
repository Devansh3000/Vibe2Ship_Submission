"""
Unit tests for Task Service
"""

import pytest
from datetime import datetime, timedelta
from services.task_service import TaskService
from models.task import TaskCreate


def test_create_task():
    """Test task creation"""
    service = TaskService()
    
    task_data = TaskCreate(
        title="Test Task",
        description="This is a test task",
        deadline=datetime.now() + timedelta(days=1)
    )
    
    result = service.create_task(task_data)
    
    assert result.id is not None
    assert result.title == "Test Task"
    assert result.status == "pending"
    assert result.created_at is not None


def test_get_task():
    """Test retrieving a task"""
    service = TaskService()
    
    task_data = TaskCreate(
        title="Test Task",
        description="Test description",
        deadline=datetime.now() + timedelta(days=1)
    )
    
    created = service.create_task(task_data)
    retrieved = service.get_task(created.id)
    
    assert retrieved is not None
    assert retrieved.id == created.id
    assert retrieved.title == created.title


def test_get_all_tasks():
    """Test listing all tasks"""
    service = TaskService()
    
    # Create multiple tasks
    for i in range(3):
        task_data = TaskCreate(
            title=f"Task {i}",
            description=f"Description {i}",
            deadline=datetime.now() + timedelta(days=i+1)
        )
        service.create_task(task_data)
    
    all_tasks = service.get_all_tasks()
    
    assert len(all_tasks) == 3


def test_update_task_status():
    """Test updating task status"""
    service = TaskService()
    
    task_data = TaskCreate(
        title="Test Task",
        description="Test description",
        deadline=datetime.now() + timedelta(days=1)
    )
    
    created = service.create_task(task_data)
    
    # Update to in_progress
    updated = service.update_task_status(created.id, "in_progress")
    assert updated.status == "in_progress"
    
    # Update to completed
    updated = service.update_task_status(created.id, "completed")
    assert updated.status == "completed"


def test_update_invalid_status():
    """Test updating with invalid status"""
    service = TaskService()
    
    task_data = TaskCreate(
        title="Test Task",
        description="Test description",
        deadline=datetime.now() + timedelta(days=1)
    )
    
    created = service.create_task(task_data)
    
    with pytest.raises(ValueError):
        service.update_task_status(created.id, "invalid_status")


def test_delete_task():
    """Test deleting a task"""
    service = TaskService()
    
    task_data = TaskCreate(
        title="Test Task",
        description="Test description",
        deadline=datetime.now() + timedelta(days=1)
    )
    
    created = service.create_task(task_data)
    
    # Delete task
    result = service.delete_task(created.id)
    assert result is True
    
    # Verify it's gone
    retrieved = service.get_task(created.id)
    assert retrieved is None


def test_unique_task_ids():
    """Test that each task gets a unique ID"""
    service = TaskService()
    
    task_ids = set()
    for i in range(10):
        task_data = TaskCreate(
            title=f"Task {i}",
            description="Test",
            deadline=datetime.now() + timedelta(days=1)
        )
        task = service.create_task(task_data)
        task_ids.add(task.id)
    
    assert len(task_ids) == 10  # All IDs should be unique
