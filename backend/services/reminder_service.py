"""
Reminder Service for generating contextual reminders and templates
"""

from typing import Dict
from services.ai_service import GeminiAIService


class ReminderService:
    def __init__(self, ai_service: GeminiAIService):
        """Initialize reminder service with AI service dependency"""
        self.ai_service = ai_service
    
    async def generate_reminder(self, task: Dict) -> Dict[str, str]:
        """
        Generate contextual reminder for a task.
        
        Algorithm:
        1. Build context from task details
        2. Call Gemini to generate notification text (< 50 chars)
        3. Call Gemini to generate email template
        4. Call Gemini to generate SMS template
        5. Return structured reminder data
        """
        # Generate notification text (short, under 50 chars)
        notification = await self.ai_service.generate_suggestion_text(
            task,
            "short notification text (maximum 50 characters)"
        )
        
        # Ensure notification is under 50 chars
        if len(notification) > 50:
            notification = notification[:47] + "..."
        
        # Generate email template
        email = await self.ai_service.generate_suggestion_text(
            task,
            "professional email reminder"
        )
        
        # Generate SMS template
        sms = await self.ai_service.generate_suggestion_text(
            task,
            "concise SMS reminder (maximum 160 characters)"
        )
        
        # Ensure SMS is under 160 chars
        if len(sms) > 160:
            sms = sms[:157] + "..."
        
        return {
            "notificationText": notification,
            "emailTemplate": email,
            "smsTemplate": sms
        }
