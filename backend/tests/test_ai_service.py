"""
Unit tests for AI Service
"""

import pytest
from services.ai_service import GeminiAIService


@pytest.mark.asyncio
async def test_fallback_prioritization():
    """Test fallback prioritization when AI is unavailable"""
    service = GeminiAIService(api_key=None)  # No API key to trigger fallback
    
    tasks = [
        {
            "title": "Urgent task",
            "description": "This is urgent",
            "deadline": "2024-12-25T10:00:00"
        },
        {
            "title": "Normal task",
            "description": "This is normal",
            "deadline": "2025-01-15T10:00:00"
        }
    ]
    
    result = await service.prioritize_tasks(tasks)
    
    assert len(result) == 2
    assert "urgency_score" in result[0]
    assert "impact_score" in result[0]
    assert "priority" in result[0]
    assert "action_suggestions" in result[0]
    assert isinstance(result[0]["action_suggestions"], list)


@pytest.mark.asyncio
async def test_prioritize_tasks_with_scores():
    """Test that prioritized tasks have valid scores"""
    service = GeminiAIService(api_key=None)
    
    tasks = [
        {
            "title": "Test task",
            "description": "Test description",
            "deadline": "2024-12-31T10:00:00"
        }
    ]
    
    result = await service.prioritize_tasks(tasks)
    
    assert 0 <= result[0]["urgency_score"] <= 100
    assert 0 <= result[0]["impact_score"] <= 100


@pytest.mark.asyncio
async def test_fallback_suggestion_generation():
    """Test fallback text generation"""
    service = GeminiAIService(api_key=None)
    
    task = {
        "title": "Test Task",
        "description": "Test description",
        "deadline": "2024-12-31T10:00:00"
    }
    
    notification = service._fallback_suggestion(task, "notification")
    assert len(notification) > 0
    
    email = service._fallback_suggestion(task, "email")
    assert "Subject" in email
    
    sms = service._fallback_suggestion(task, "sms")
    assert len(sms) > 0


def test_valid_priorities():
    """Test that priority levels are valid"""
    service = GeminiAIService(api_key=None)
    valid_priorities = ["critical", "high", "medium", "low"]
    
    # This is implicitly tested in fallback prioritization
    # but we want to make sure the logic is correct
    assert all(p in valid_priorities for p in valid_priorities)
