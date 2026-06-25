"""
AI Service for Gemini API integration
Handles task prioritization and AI-powered features
"""

import google.generativeai as genai
from typing import List, Dict, Optional
import json
import asyncio
from datetime import datetime


class GeminiAIService:
    def __init__(self, api_key: Optional[str] = None):
        """Initialize Gemini AI service with API key"""
        self.api_key = api_key
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-pro')
        else:
            self.model = None
    
    async def prioritize_tasks(self, tasks: List[Dict]) -> List[Dict]:
        """
        Prioritize tasks using Gemini AI.
        
        Algorithm:
        1. Format tasks into prompt
        2. Send to Gemini API with specific instructions
        3. Parse JSON response
        4. Calculate urgency/impact scores
        5. Sort by combined score
        6. Return ordered tasks with action suggestions
        
        Falls back to rule-based prioritization if AI is unavailable.
        """
        if not self.model or not self.api_key:
            return self._fallback_prioritization(tasks)
        
        prompt = self._build_prioritization_prompt(tasks)
        
        try:
            response = await self._call_gemini_with_retry(prompt)
            prioritized = self._parse_prioritization_response(response, tasks)
            return prioritized
        except Exception as e:
            print(f"Gemini API error: {e}. Using fallback prioritization.")
            return self._fallback_prioritization(tasks)
    
    def _build_prioritization_prompt(self, tasks: List[Dict]) -> str:
        """
        Construct prompt for Gemini API with task details.
        """
        task_list = "\n".join([
            f"{i+1}. Title: {task['title']}\n"
            f"   Description: {task['description']}\n"
            f"   Deadline: {task['deadline']}\n"
            for i, task in enumerate(tasks)
        ])
        
        prompt = f"""Analyze these tasks and prioritize them based on urgency and impact.
For each task, provide:
1. Priority level (critical/high/medium/low)
2. Urgency score (0-100) based on deadline proximity and time sensitivity
3. Impact score (0-100) based on importance and consequences
4. 2-3 specific action suggestions for completing the task

Tasks:
{task_list}

Return your response as a JSON array with this exact structure:
[
  {{
    "index": 0,
    "priority": "high",
    "urgency_score": 85,
    "impact_score": 90,
    "action_suggestions": ["Action 1", "Action 2", "Action 3"]
  }},
  ...
]

Ensure the JSON is valid and complete."""
        
        return prompt
    
    async def _call_gemini_with_retry(self, prompt: str, max_retries: int = 3):
        """
        Call Gemini API with exponential backoff retry logic.
        
        Retry strategy:
        - Initial delay: 1 second
        - Max delay: 10 seconds
        - Exponential factor: 2
        """
        delay = 1
        last_error = None
        
        for attempt in range(max_retries):
            try:
                response = self.model.generate_content(prompt)
                return response
            except Exception as e:
                last_error = e
                if attempt < max_retries - 1:
                    wait_time = min(delay * (2 ** attempt), 10)
                    print(f"Gemini API call failed (attempt {attempt + 1}/{max_retries}). "
                          f"Retrying in {wait_time}s...")
                    await asyncio.sleep(wait_time)
                else:
                    print(f"Gemini API call failed after {max_retries} attempts.")
        
        raise last_error
    
    def _parse_prioritization_response(self, response, original_tasks: List[Dict]) -> List[Dict]:
        """
        Parse Gemini response and construct prioritized task list.
        
        Steps:
        1. Extract JSON from response text
        2. Validate schema
        3. Merge with original task data
        4. Sort by priority
        """
        try:
            # Extract JSON from response
            response_text = response.text
            
            # Try to find JSON in the response
            start_idx = response_text.find('[')
            end_idx = response_text.rfind(']') + 1
            
            if start_idx == -1 or end_idx == 0:
                raise ValueError("No JSON array found in response")
            
            json_str = response_text[start_idx:end_idx]
            ai_results = json.loads(json_str)
            
            # Merge AI results with original tasks
            prioritized_tasks = []
            for result in ai_results:
                idx = result.get('index', 0)
                if idx < len(original_tasks):
                    task = original_tasks[idx].copy()
                    task['id'] = f"task_{datetime.now().timestamp()}_{idx}"
                    task['priority'] = result.get('priority', 'medium')
                    task['urgency_score'] = float(result.get('urgency_score', 50))
                    task['impact_score'] = float(result.get('impact_score', 50))
                    task['status'] = 'pending'
                    task['action_suggestions'] = result.get('action_suggestions', [])
                    task['created_at'] = datetime.now().isoformat()
                    task['updated_at'] = datetime.now().isoformat()
                    prioritized_tasks.append(task)
            
            # Sort by priority
            priority_order = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3}
            prioritized_tasks.sort(key=lambda x: priority_order.get(x['priority'], 2))
            
            return prioritized_tasks
            
        except Exception as e:
            print(f"Error parsing Gemini response: {e}")
            raise
    
    def _fallback_prioritization(self, tasks: List[Dict]) -> List[Dict]:
        """
        Rule-based fallback prioritization when AI is unavailable.
        
        Strategy:
        - Sort by deadline (closer = higher priority)
        - Assign default urgency scores based on deadline proximity
        - Assign default action suggestions
        """
        prioritized = []
        now = datetime.now()
        
        for i, task in enumerate(tasks):
            task_copy = task.copy()
            task_copy['id'] = f"task_{datetime.now().timestamp()}_{i}"
            
            # Calculate urgency based on deadline
            deadline = datetime.fromisoformat(task['deadline'].replace('Z', '+00:00'))
            time_until = (deadline - now).total_seconds()
            hours_until = time_until / 3600
            
            if hours_until < 24:
                task_copy['priority'] = 'critical'
                task_copy['urgency_score'] = 95.0
            elif hours_until < 72:
                task_copy['priority'] = 'high'
                task_copy['urgency_score'] = 80.0
            elif hours_until < 168:
                task_copy['priority'] = 'medium'
                task_copy['urgency_score'] = 60.0
            else:
                task_copy['priority'] = 'low'
                task_copy['urgency_score'] = 40.0
            
            task_copy['impact_score'] = 70.0  # Default impact
            task_copy['status'] = 'pending'
            task_copy['action_suggestions'] = [
                "Break down the task into smaller steps",
                "Set aside dedicated time to work on this",
                "Gather all necessary resources before starting"
            ]
            task_copy['created_at'] = datetime.now().isoformat()
            task_copy['updated_at'] = datetime.now().isoformat()
            
            prioritized.append(task_copy)
        
        # Sort by urgency score
        prioritized.sort(key=lambda x: x['urgency_score'], reverse=True)
        
        return prioritized
    
    async def generate_suggestion_text(self, task: Dict, suggestion_type: str) -> str:
        """
        Generate contextual text using Gemini AI.
        Used for reminders, notifications, and templates.
        """
        if not self.model or not self.api_key:
            return self._fallback_suggestion(task, suggestion_type)
        
        prompt = f"""Generate a {suggestion_type} for this task:
Task: {task['title']}
Description: {task['description']}
Deadline: {task['deadline']}

Requirements:
- Be specific and actionable
- Keep it concise and clear
- Include the task title and deadline
- Make it professional and helpful

Return only the {suggestion_type} text, no additional formatting."""
        
        try:
            response = await self._call_gemini_with_retry(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error generating {suggestion_type}: {e}")
            return self._fallback_suggestion(task, suggestion_type)
    
    def _fallback_suggestion(self, task: Dict, suggestion_type: str) -> str:
        """Fallback text generation when AI is unavailable"""
        if suggestion_type == "notification":
            return f"{task['title']} - Due soon!"
        elif suggestion_type == "email":
            return f"""Subject: Reminder - {task['title']}

Dear User,

This is a reminder about your upcoming task:

Task: {task['title']}
Description: {task['description']}
Deadline: {task['deadline']}

Please make sure to complete this on time.

Best regards,
Last-Minute Life Saver"""
        elif suggestion_type == "sms":
            return f"Reminder: {task['title']} due by {task['deadline']}. Don't forget!"
        else:
            return "Task reminder"
