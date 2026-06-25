"""
Task Service for managing task CRUD operations
In-memory storage for hackathon prototype
"""

from typing import List, Dict, Optional
from datetime import datetime
import uuid
from models.task import TaskCreate, TaskResponse


class TaskService:
    def __init__(self):
        """Initialize task service with in-memory storage"""
        self.tasks: Dict[str, TaskResponse] = {}
    
    def create_task(self, task: TaskCreate) -> TaskResponse:
        """
        Create a new task with unique identifier.
        
        Steps:
        1. Generate unique ID
        2. Initialize status to 'pending'
        3. Set timestamps
        4. Store in memory
        5. Return task response
        """
        task_id = f"task_{uuid.uuid4().hex[:12]}"
        now = datetime.now()
        
        new_task = TaskResponse(
            id=task_id,
            title=task.title,
            description=task.description,
            deadline=task.deadline,
            priority="medium",
            urgency_score=50.0,
            impact_score=50.0,
            status="pending",
            action_suggestions=[],
            created_at=now,
            updated_at=now
        )
        
        self.tasks[task_id] = new_task
        return new_task
    
    def get_task(self, task_id: str) -> Optional[TaskResponse]:
        """
        Retrieve a task by ID.
        """
        return self.tasks.get(task_id)
    
    def get_all_tasks(self) -> List[TaskResponse]:
        """
        Retrieve all tasks sorted by created_at descending.
        """
        return sorted(
            self.tasks.values(),
            key=lambda x: x.created_at if x.created_at else datetime.min,
            reverse=True
        )
    
    def update_task_status(self, task_id: str, status: str) -> Optional[TaskResponse]:
        """
        Update task status.
        
        Valid status transitions:
        - pending → in_progress → completed
        - Also allows reverting: completed → in_progress → pending
        """
        valid_statuses = ["pending", "in_progress", "completed"]
        
        if status not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of: {valid_statuses}")
        
        task = self.tasks.get(task_id)
        if not task:
            return None
        
        # Update status and timestamp
        task.status = status
        task.updated_at = datetime.now()
        
        self.tasks[task_id] = task
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID.
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
    
    def update_task(self, task_id: str, updates: dict) -> Optional[TaskResponse]:
        """
        Update task fields.
        """
        task = self.tasks.get(task_id)
        if not task:
            return None
        
        # Update allowed fields
        for field, value in updates.items():
            if hasattr(task, field):
                setattr(task, field, value)
        
        task.updated_at = datetime.now()
        self.tasks[task_id] = task
        return task
