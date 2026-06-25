"""
Pydantic models for task data validation
"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime
import re


class TaskCreate(BaseModel):
    """Request model for creating a task"""
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1, max_length=2000)
    deadline: datetime

    @validator('title', 'description')
    def sanitize_text(cls, v):
        """Sanitize inputs to prevent injection attacks"""
        if not v:
            raise ValueError("Field cannot be empty")
        # Remove potentially dangerous characters
        dangerous_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
        ]
        cleaned = v
        for pattern in dangerous_patterns:
            cleaned = re.sub(pattern, '', cleaned, flags=re.IGNORECASE)
        return cleaned.strip()


class TaskResponse(BaseModel):
    """Response model for task data"""
    id: str
    title: str
    description: str
    deadline: datetime
    priority: str = "medium"
    urgency_score: float = Field(default=50.0, ge=0, le=100)
    impact_score: float = Field(default=50.0, ge=0, le=100)
    status: str = "pending"
    action_suggestions: List[str] = Field(default_factory=list)
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        json_schema_extra = {
            "example": {
                "id": "task_12345",
                "title": "Complete project proposal",
                "description": "Finalize and submit the Q4 project proposal",
                "deadline": "2024-12-31T17:00:00",
                "priority": "high",
                "urgency_score": 85.0,
                "impact_score": 90.0,
                "status": "pending",
                "action_suggestions": [
                    "Review previous proposals for reference",
                    "Schedule meeting with stakeholders",
                    "Create outline and timeline"
                ],
            }
        }


class PrioritizationRequest(BaseModel):
    """Request model for task prioritization"""
    tasks: List[TaskCreate]


class PrioritizationResponse(BaseModel):
    """Response model for task prioritization"""
    tasks: List[TaskResponse]


class ReminderResponse(BaseModel):
    """Response model for reminder generation"""
    notification_text: str = Field(..., max_length=50)
    email_template: str
    sms_template: str

    class Config:
        json_schema_extra = {
            "example": {
                "notification_text": "Project proposal due in 2 days!",
                "email_template": "Subject: Reminder - Complete project proposal\n\nDear User,\n\nThis is a reminder...",
                "sms_template": "Reminder: Complete project proposal by Dec 31. Don't miss the deadline!",
            }
        }
