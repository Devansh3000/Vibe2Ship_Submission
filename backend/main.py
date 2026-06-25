"""
Main FastAPI application entry point
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from datetime import datetime
import os
from dotenv import load_dotenv

from services.ai_service import GeminiAIService
from services.task_service import TaskService
from services.reminder_service import ReminderService
from models.task import TaskCreate, TaskResponse, PrioritizationRequest, PrioritizationResponse

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Last-Minute Life Saver API",
    description="AI-powered productivity companion backend",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        os.getenv("FRONTEND_URL", "http://localhost:3000")
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    print("WARNING: GEMINI_API_KEY not set. AI features will use fallback mode.")

ai_service = GeminiAIService(api_key=gemini_api_key)
task_service = TaskService()
reminder_service = ReminderService(ai_service)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Last-Minute Life Saver API",
        "status": "running",
        "version": "1.0.0"
    }


@app.post("/api/tasks", response_model=TaskResponse)
async def create_task(task: TaskCreate):
    """
    Create a new task.
    
    Validates that the deadline is in the future and sanitizes inputs.
    """
    try:
        # Validate deadline is in the future
        if task.deadline <= datetime.now():
            raise HTTPException(
                status_code=400,
                detail="Deadline must be in the future"
            )
        
        new_task = task_service.create_task(task)
        return new_task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create task: {str(e)}")


@app.get("/api/tasks", response_model=List[TaskResponse])
async def list_tasks():
    """
    List all tasks.
    """
    try:
        tasks = task_service.get_all_tasks()
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch tasks: {str(e)}")


@app.get("/api/tasks/{task_id}", response_model=TaskResponse)
async def get_task(task_id: str):
    """
    Get a specific task by ID.
    """
    task = task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/api/tasks/prioritize", response_model=PrioritizationResponse)
async def prioritize_tasks(request: PrioritizationRequest):
    """
    Prioritize tasks using Gemini AI.
    
    Returns ordered list by urgency and impact with action suggestions.
    """
    try:
        tasks_dict = [
            {
                "title": task.title,
                "description": task.description,
                "deadline": task.deadline.isoformat()
            }
            for task in request.tasks
        ]
        
        prioritized_tasks = await ai_service.prioritize_tasks(tasks_dict)
        
        # Convert to response model
        response_tasks = [TaskResponse(**task) for task in prioritized_tasks]
        
        return PrioritizationResponse(tasks=response_tasks)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to prioritize tasks: {str(e)}"
        )


class StatusUpdate(BaseModel):
    status: str


@app.patch("/api/tasks/{task_id}/status", response_model=TaskResponse)
async def update_task_status(task_id: str, update: StatusUpdate):
    """
    Update the status of a task.
    """
    try:
        updated_task = task_service.update_task_status(task_id, update.status)
        if not updated_task:
            raise HTTPException(status_code=404, detail="Task not found")
        return updated_task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update task: {str(e)}")


@app.post("/api/reminders/generate/{task_id}")
async def generate_reminder(task_id: str):
    """
    Generate contextual reminder for a task.
    
    Returns notification text and email/SMS templates.
    """
    try:
        task = task_service.get_task(task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        
        task_dict = {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "deadline": task.deadline.isoformat() if isinstance(task.deadline, datetime) else task.deadline,
        }
        
        reminder = await reminder_service.generate_reminder(task_dict)
        return reminder
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate reminder: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
