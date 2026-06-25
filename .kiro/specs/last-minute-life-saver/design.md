# Technical Design: Last-Minute Life Saver

## 1. High-Level Design

### 1.1 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                          │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │          Next.js Frontend (Port 3000)                     │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │ │
│  │  │  Dashboard   │  │ Task Input   │  │ Voice Input  │   │ │
│  │  │  Component   │  │  Component   │  │  Component   │   │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘   │ │
│  └───────────────────────────────────────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP/REST API
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Backend Services                             │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │        Python FastAPI Backend (Port 8000)                 │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │ │
│  │  │ Task Manager │  │ AI Service   │  │ Notification │   │ │
│  │  │   Service    │  │  Layer       │  │   Service    │   │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘   │ │
│  └───────────────────────────────────────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                           │ API Call
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    External Services                            │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │          Google AI Studio (Gemini API)                    │ │
│  └───────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘

Deployment Architecture:
┌─────────────────────────────────────────────────────────────────┐
│                      Google Cloud Platform                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Cloud Run Container                                     │  │
│  │  ┌───────────────┐      ┌──────────────────┐            │  │
│  │  │   Frontend    │◄────►│     Backend      │            │  │
│  │  │  (Next.js)    │      │    (FastAPI)     │            │  │
│  │  └───────────────┘      └──────────────────┘            │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            GitHub Actions CI/CD Pipeline                 │  │
│  │  (Build → Test → Containerize → Deploy)                 │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Component Interaction Sequence

#### Task Prioritization Flow
```
User → Dashboard → Task Input → Backend API → AI Service → Gemini API
                                                              │
                                                              ▼
User ◄─ Dashboard ◄─ JSON Response ◄─ Backend API ◄─ AI Service
```

#### Voice Input Flow
```
User Voice → Web Speech API → Text Transcription → Task Input Component
                                                            │
                                                            ▼
                                                    Backend API (same as above)
```

### 1.3 Core Components

#### Frontend Components (Next.js + Tailwind CSS)
- **Dashboard Component**: Displays prioritized task list with urgency indicators
- **Task Input Form**: Captures task details (title, description, deadline)
- **Voice Input Component**: Uses Web Speech API for voice-to-text
- **Action Suggestion Panel**: Shows AI-generated next steps
- **Notification Template Generator**: Displays draft emails/texts

#### Backend Services (FastAPI)
- **Task Manager Service**: CRUD operations for tasks
- **AI Integration Service**: Handles Gemini API communication
- **Prioritization Engine**: Processes AI responses and ranks tasks
- **Reminder Generation Service**: Creates contextual reminders
- **Template Service**: Generates email/text templates

### 1.4 Data Models

```python
# Task Model
class Task:
    id: str
    title: str
    description: str
    deadline: datetime
    priority: str  # "critical", "high", "medium", "low"
    urgency_score: float  # 0-100
    impact_score: float  # 0-100
    status: str  # "pending", "in_progress", "completed"
    created_at: datetime
    updated_at: datetime
    action_suggestions: List[str]

# Reminder Model
class Reminder:
    id: str
    task_id: str
    notification_text: str
    template_type: str  # "email", "sms"
    template_content: str
    scheduled_at: datetime
    sent: bool
```

### 1.5 Error Handling Strategy
- API rate limiting with exponential backoff for Gemini API
- Fallback task prioritization using rule-based system if AI fails
- Graceful degradation for voice input (fallback to text input)
- Comprehensive error logging and user-friendly error messages

### 1.6 Security Considerations
- Environment variables for API keys (never commit to git)
- HTTPS enforcement in production
- Input validation and sanitization
- CORS configuration for API endpoints
- Rate limiting on API endpoints

## 2. Low-Level Design

### 2.1 Frontend Implementation

#### TypeScript Interfaces
```typescript
// types/task.ts
export interface Task {
  id: string;
  title: string;
  description: string;
  deadline: string;
  priority: 'critical' | 'high' | 'medium' | 'low';
  urgencyScore: number;
  impactScore: number;
  status: 'pending' | 'in_progress' | 'completed';
  actionSuggestions: string[];
}

export interface PrioritizationRequest {
  tasks: Array<{
    title: string;
    description: string;
    deadline: string;
  }>;
}

export interface PrioritizationResponse {
  tasks: Task[];
}
```

#### Component Structure
```typescript
// components/Dashboard.tsx
interface DashboardProps {
  tasks: Task[];
  onRefresh: () => void;
}

// components/TaskInput.tsx
interface TaskInputProps {
  onSubmit: (task: Omit<Task, 'id' | 'priority' | 'urgencyScore'>) => void;
}

// components/VoiceInput.tsx
interface VoiceInputProps {
  onTranscribe: (text: string) => void;
  isListening: boolean;
}
```

### 2.2 Backend Implementation

#### FastAPI Endpoints
```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

app = FastAPI()

# Request/Response Models
class TaskCreate(BaseModel):
    title: str
    description: str
    deadline: datetime

class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    deadline: datetime
    priority: str
    urgency_score: float
    impact_score: float
    status: str
    action_suggestions: List[str]

class PrioritizationRequest(BaseModel):
    tasks: List[TaskCreate]

class PrioritizationResponse(BaseModel):
    tasks: List[TaskResponse]

# Endpoints
@app.post("/api/tasks/prioritize")
async def prioritize_tasks(request: PrioritizationRequest) -> PrioritizationResponse:
    """
    Prioritize tasks using Gemini AI.
    Returns ordered list by urgency and impact.
    """
    pass

@app.post("/api/tasks")
async def create_task(task: TaskCreate) -> TaskResponse:
    """Create a new task."""
    pass

@app.get("/api/tasks")
async def list_tasks() -> List[TaskResponse]:
    """List all tasks."""
    pass

@app.post("/api/reminders/generate/{task_id}")
async def generate_reminder(task_id: str):
    """Generate contextual reminder for a task."""
    pass
```

#### AI Integration Algorithm
```python
# services/ai_service.py
import google.generativeai as genai
from typing import List, Dict
import json

class GeminiAIService:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
        
    async def prioritize_tasks(self, tasks: List[Dict]) -> List[Dict]:
        """
        Algorithm:
        1. Format tasks into prompt
        2. Send to Gemini API with specific instructions
        3. Parse JSON response
        4. Calculate urgency/impact scores
        5. Sort by combined score
        6. Return ordered tasks with action suggestions
        """
        prompt = self._build_prioritization_prompt(tasks)
        
        try:
            response = await self._call_gemini_with_retry(prompt)
            prioritized = self._parse_prioritization_response(response)
            return prioritized
        except Exception as e:
            return self._fallback_prioritization(tasks)
    
    def _build_prioritization_prompt(self, tasks: List[Dict]) -> str:
        """
        Constructs prompt for Gemini:
        - Task list with titles, descriptions, deadlines
        - Instructions to analyze urgency and impact
        - Request for JSON response format
        - Ask for action suggestions
        """
        pass
    
    async def _call_gemini_with_retry(self, prompt: str, max_retries: int = 3):
        """
        Retry logic with exponential backoff:
        - Initial delay: 1 second
        - Max delay: 10 seconds
        - Exponential factor: 2
        """
        pass
    
    def _parse_prioritization_response(self, response) -> List[Dict]:
        """
        Parse Gemini response:
        1. Extract JSON from response text
        2. Validate schema
        3. Calculate composite scores
        4. Sort by priority
        """
        pass
    
    def _fallback_prioritization(self, tasks: List[Dict]) -> List[Dict]:
        """
        Rule-based fallback:
        - Sort by deadline (closer = higher priority)
        - Assign default action suggestions
        """
        pass
```

#### Reminder Generation Service
```python
# services/reminder_service.py
class ReminderService:
    def __init__(self, ai_service: GeminiAIService):
        self.ai_service = ai_service
    
    async def generate_reminder(self, task: Dict) -> Dict:
        """
        Algorithm:
        1. Build context from task details
        2. Call Gemini to generate notification text
        3. Call Gemini to generate email/text templates
        4. Return structured reminder data
        """
        prompt = f"""
        Generate a contextual reminder for this task:
        Title: {task['title']}
        Description: {task['description']}
        Deadline: {task['deadline']}
        
        Provide:
        1. Short notification text (under 50 chars)
        2. Email template
        3. Text message template
        """
        pass
```

### 2.3 Voice Input Implementation
```typescript
// hooks/useVoiceInput.ts
export function useVoiceInput() {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  
  useEffect(() => {
    // Web Speech API setup
    if ('webkitSpeechRecognition' in window) {
      const recognition = new webkitSpeechRecognition();
      recognition.continuous = false;
      recognition.interimResults = true;
      
      recognition.onresult = (event) => {
        const current = event.resultIndex;
        const transcriptText = event.results[current][0].transcript;
        setTranscript(transcriptText);
      };
      
      recognition.onerror = (event) => {
        console.error('Speech recognition error', event.error);
        setIsListening(false);
      };
    }
  }, []);
  
  const startListening = () => setIsListening(true);
  const stopListening = () => setIsListening(false);
  
  return { isListening, transcript, startListening, stopListening };
}
```

### 2.4 Docker Configuration

```dockerfile
# Dockerfile (Multi-stage build)
# Stage 1: Build frontend
FROM node:18-alpine AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# Stage 2: Build backend
FROM python:3.11-slim AS backend-builder
WORKDIR /app/backend
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Stage 3: Production image
FROM python:3.11-slim
WORKDIR /app

# Copy backend
COPY --from=backend-builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY backend/ ./backend/

# Copy frontend build
COPY --from=frontend-builder /app/frontend/.next ./frontend/.next
COPY --from=frontend-builder /app/frontend/public ./frontend/public

# Install Node for Next.js
RUN apt-get update && apt-get install -y nodejs npm && rm -rf /var/lib/apt/lists/*

# Expose ports
EXPOSE 8000 3000

# Start script will run both services
CMD ["sh", "-c", "cd backend && uvicorn main:app --host 0.0.0.0 --port 8000 & cd frontend && npm start"]
```

### 2.5 GitHub Actions CI/CD

```yaml
# .github/workflows/deploy.yml
name: Deploy to GCP Cloud Run

on:
  push:
    branches: [main]

env:
  PROJECT_ID: ${{ secrets.GCP_PROJECT_ID }}
  SERVICE_NAME: last-minute-life-saver
  REGION: us-central1

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Cloud SDK
        uses: google-github-actions/setup-gcloud@v1
        with:
          service_account_key: ${{ secrets.GCP_SA_KEY }}
          project_id: ${{ secrets.GCP_PROJECT_ID }}
      
      - name: Configure Docker
        run: gcloud auth configure-docker
      
      - name: Build Docker image
        run: docker build -t gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA .
      
      - name: Push to Container Registry
        run: docker push gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA
      
      - name: Deploy to Cloud Run
        run: |
          gcloud run deploy $SERVICE_NAME \
            --image gcr.io/$PROJECT_ID/$SERVICE_NAME:$GITHUB_SHA \
            --platform managed \
            --region $REGION \
            --allow-unauthenticated \
            --set-env-vars GEMINI_API_KEY=${{ secrets.GEMINI_API_KEY }}
```

### 2.6 Testing Strategy

#### Unit Tests
```python
# tests/test_ai_service.py
import pytest
from services.ai_service import GeminiAIService

@pytest.mark.asyncio
async def test_prioritize_tasks():
    service = GeminiAIService(api_key="test_key")
    tasks = [
        {"title": "Test", "description": "Test task", "deadline": "2024-12-31"}
    ]
    result = await service.prioritize_tasks(tasks)
    assert len(result) == 1
    assert "urgency_score" in result[0]
```

#### Integration Tests
```typescript
// __tests__/integration/task-flow.test.ts
describe('Task Prioritization Flow', () => {
  it('should create and prioritize tasks', async () => {
    // Test end-to-end flow
  });
});
```

### 2.7 Project Structure

```
last-minute-life-saver/
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx
│   │   │   └── layout.tsx
│   │   ├── components/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── TaskInput.tsx
│   │   │   ├── VoiceInput.tsx
│   │   │   └── ActionSuggestions.tsx
│   │   ├── hooks/
│   │   │   └── useVoiceInput.ts
│   │   ├── types/
│   │   │   └── task.ts
│   │   └── lib/
│   │       └── api.ts
│   ├── public/
│   ├── package.json
│   └── tailwind.config.js
├── backend/
│   ├── main.py
│   ├── services/
│   │   ├── ai_service.py
│   │   ├── task_service.py
│   │   └── reminder_service.py
│   ├── models/
│   │   └── task.py
│   ├── tests/
│   │   └── test_ai_service.py
│   └── requirements.txt
├── .github/
│   └── workflows/
│       └── deploy.yml
├── Dockerfile
├── .gitignore
├── .env.example
└── README.md
```

## 3. Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Task Creation with Unique Identifiers

*For any* valid task with title, description, and deadline, creating the task SHALL result in a task record with a unique identifier that is different from all other task identifiers in the system.

**Validates: Requirements 1.1, 13.4**

### Property 2: Input Validation Error Messages

*For any* task submission missing one or more required fields (title, description, or deadline), the system SHALL return an error response that specifically identifies which field(s) are missing.

**Validates: Requirement 1.2**

### Property 3: Future Deadline Validation

*For any* deadline value that represents a past or current date/time, the Task_Input_Component SHALL reject the input before submission.

**Validates: Requirement 1.3**

### Property 4: Initial Task Status

*For any* newly created task, the initial status SHALL be set to "pending" regardless of the input values provided.

**Validates: Requirement 1.4**

### Property 5: Input Sanitization

*For any* text input containing potential injection patterns (SQL, XSS, or other malicious code), the Backend_API SHALL sanitize the input before processing or storage.

**Validates: Requirements 1.5, 9.2**

### Property 6: Voice Transcription Population

*For any* text transcription produced by the Web Speech API, the Voice_Input_Component SHALL populate the task input field with that exact transcribed text.

**Validates: Requirement 2.3**

### Property 7: Speech Recognition Error Handling

*For any* speech recognition error from the Web Speech API, the Voice_Input_Component SHALL log the error and maintain system functionality by reverting to text input mode.

**Validates: Requirement 2.5**

### Property 8: AI Prompt Construction

*For any* task prioritization request, the AI_Service SHALL construct a structured prompt containing all task details (title, description, deadline) and send it to the Gemini API.

**Validates: Requirement 3.1**

### Property 9: Score Range Constraints

*For any* task processed by the Prioritization_Engine, both the Urgency_Score and Impact_Score SHALL be numeric values within the range [0, 100] inclusive.

**Validates: Requirements 3.2, 3.3**

### Property 10: Valid Priority Assignment

*For any* task with calculated urgency and impact scores, the Prioritization_Engine SHALL assign a priority level that is exactly one of: "critical", "high", "medium", or "low".

**Validates: Requirement 3.4**

### Property 11: Priority-Based Task Ordering

*For any* set of prioritized tasks returned by the Backend_API, the tasks SHALL be ordered in descending priority (critical > high > medium > low), with ties broken consistently.

**Validates: Requirement 3.5**

### Property 12: AI Fallback Prioritization

*For any* task prioritization request where the Gemini API is unavailable or fails after retry attempts, the Prioritization_Engine SHALL sort tasks by deadline (earliest first) as a fallback mechanism.

**Validates: Requirements 3.6, 14.1**

### Property 13: Exponential Backoff Retry

*For any* Gemini API call that fails, the AI_Service SHALL retry up to a maximum of 3 attempts with exponentially increasing delays between attempts.

**Validates: Requirement 3.7**

### Property 14: Action Suggestion Presence

*For any* task in a prioritization response, the Backend_API SHALL include at least one action suggestion in the response data.

**Validates: Requirements 4.1, 4.2**

### Property 15: Action Suggestion Display

*For any* task displayed on the Dashboard, the action suggestions associated with that task SHALL be visible alongside the task information.

**Validates: Requirement 4.3**

### Property 16: Reminder Notification Length

*For any* reminder generated for a task, the notification text SHALL contain 50 or fewer characters.

**Validates: Requirement 5.1**

### Property 17: Email Template Completeness

*For any* email template generated by the Reminder_Service, the template SHALL contain the task title, description, deadline, and action suggestions.

**Validates: Requirement 5.2**

### Property 18: Reminder Response Structure

*For any* reminder generation request, the Backend_API SHALL return a structured response containing notification text, email template, and SMS template.

**Validates: Requirement 5.4**

### Property 19: Reminder Context Inclusion

*For any* reminder generation request, the AI_Service SHALL include the task's title, description, and deadline in the prompt sent to the Gemini API.

**Validates: Requirement 5.5**

### Property 20: Dashboard Task Ordering

*For any* set of tasks displayed on the Dashboard, the tasks SHALL appear in descending order by priority level.

**Validates: Requirement 6.1**

### Property 21: Priority Visual Indicators

*For any* task displayed on the Dashboard with a specific priority level, a corresponding visual indicator (color or icon) SHALL be displayed to distinguish that priority level.

**Validates: Requirement 6.2**

### Property 22: Task Display Completeness

*For any* task displayed on the Dashboard, the following fields SHALL be visible: title, description, deadline, and action suggestions.

**Validates: Requirement 6.3**

### Property 23: Score Display

*For any* task displayed on the Dashboard, both the urgency score and impact score SHALL be displayed.

**Validates: Requirement 6.4**

### Property 24: Status Visual Indication

*For any* task displayed on the Dashboard with a specific status ("pending", "in_progress", or "completed"), a visual indicator SHALL be displayed to show that status.

**Validates: Requirement 6.6**

### Property 25: Task Status Update Persistence

*For any* task status change request, the Task_Manager SHALL immediately persist the new status to the data store.

**Validates: Requirement 7.1**

### Property 26: Timestamp Update on Status Change

*For any* task status update, the Task_Manager SHALL update the task's updated_at timestamp to reflect the time of the change.

**Validates: Requirement 7.4**

### Property 27: HTTP Status Code Appropriateness

*For any* error encountered by a Backend_API endpoint, the response SHALL include an HTTP status code that correctly represents the error type (4xx for client errors, 5xx for server errors).

**Validates: Requirement 8.1**

### Property 28: Error Response Format Consistency

*For any* error response from the Backend_API, the response SHALL be in JSON format and SHALL include both an error message field and an error code field.

**Validates: Requirement 8.2**

### Property 29: Error Message Display

*For any* API error response received by the Frontend, a user-visible error message SHALL be displayed.

**Validates: Requirement 8.4**

### Property 30: Error Logging

*For any* error encountered by the Backend_API, an error log entry SHALL be created with details about the error.

**Validates: Requirement 8.5**

### Property 31: Input Schema Validation

*For any* request to the Backend_API, the input data SHALL be validated against the expected schema before processing begins.

**Validates: Requirement 9.1**

### Property 32: Rate Limiting Enforcement

*For any* Backend_API endpoint receiving requests exceeding the configured rate limit, the system SHALL enforce rate limiting by throttling or rejecting excess requests.

**Validates: Requirement 9.4**

### Property 33: Task Creation Performance

*For any* non-AI task creation request to the Backend_API, the response SHALL be returned within 500 milliseconds.

**Validates: Requirement 10.1**

### Property 34: Prioritization Performance

*For any* task prioritization request including AI processing, the system SHALL return results within 5 seconds.

**Validates: Requirement 10.2**

### Property 35: Request Queueing on Rate Limit

*For any* request that exceeds rate limits where queueing is possible, the system SHALL queue the request rather than immediately rejecting it.

**Validates: Requirement 10.4**

### Property 36: Responsive Layout Adaptation

*For any* viewport size (desktop, tablet, or mobile dimensions), the Frontend SHALL adapt the layout to be functional and appropriately formatted for that screen size.

**Validates: Requirement 12.1**

### Property 37: Loading Indicator Display

*For any* data loading operation in the Frontend, a loading indicator SHALL be displayed while the operation is in progress.

**Validates: Requirement 12.3**

### Property 38: Interaction Feedback

*For any* user interaction with Frontend elements (button clicks, form submissions, etc.), immediate visual feedback SHALL be provided to acknowledge the interaction.

**Validates: Requirement 12.4**

### Property 39: Task Creation Persistence

*For any* task successfully created through the Backend_API, the task data SHALL be immediately persisted to the data store and retrievable in subsequent queries.

**Validates: Requirement 13.1**

### Property 40: Task Update Persistence

*For any* task update operation, the changes SHALL be immediately persisted to the data store and reflected in subsequent retrievals.

**Validates: Requirements 13.2, 13.3**

### Property 41: Timestamp Recording

*For any* task operation (create or update), the Task_Manager SHALL record created_at and updated_at timestamps in the task record.

**Validates: Requirement 13.5**

### Property 42: Feature Degradation Messaging

*For any* system feature that becomes unavailable or degraded, the Frontend SHALL display an informative message explaining the degradation to the user.

**Validates: Requirement 14.4**

## 4. Implementation Phases

### Phase 1: Project Setup
- Initialize Next.js and FastAPI projects
- Configure development environment
- Set up Docker and GCP credentials

### Phase 2: Core Backend
- Implement FastAPI endpoints
- Integrate Gemini API
- Build prioritization algorithm

### Phase 3: Frontend Dashboard
- Build task display components
- Implement task input forms
- Add voice input feature

### Phase 4: AI Features
- Task prioritization with AI
- Reminder generation
- Action suggestions

### Phase 5: Deployment
- Containerize application
- Set up CI/CD pipeline
- Deploy to GCP Cloud Run
