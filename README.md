# Last-Minute Life Saver 🚀

An AI-powered productivity companion built for the Vibe2Ship Hackathon (Track 1: The Last-Minute Life Saver). This application helps students, professionals, and business owners avoid missing critical deadlines through intelligent task prioritization and contextual reminders powered by Google's Gemini AI.

## Features

### 🎯 Core Features
1. **Smart Dashboard** - Clean, scannable UI displaying prioritized tasks with urgency indicators
2. **AI Task Prioritizer** - Intelligent ranking by urgency and impact using Gemini API
3. **Contextual Reminders** - Auto-generated notification text and email/SMS templates
4. **Voice Input** - Real-time voice-to-text task capture using Web Speech API

### 🤖 AI Integration
- Google AI Studio (Gemini API) for intelligent task analysis
- Automatic priority assignment (Critical/High/Medium/Low)
- Context-aware action suggestions
- Fallback rule-based prioritization when AI is unavailable

## Tech Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **Web Speech API** - Voice input capabilities

### Backend
- **Python FastAPI** - High-performance async API framework
- **Google Generative AI** - Gemini API integration
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Deployment
- **Docker** - Containerization
- **Google Cloud Run** - Serverless deployment
- **GitHub Actions** - CI/CD automation

## Project Structure

```
last-minute-life-saver/
├── frontend/                    # Next.js frontend application
│   ├── src/
│   │   ├── app/                # Next.js app directory
│   │   │   ├── page.tsx        # Main page component
│   │   │   ├── layout.tsx      # Root layout
│   │   │   └── globals.css     # Global styles
│   │   ├── components/         # React components
│   │   │   ├── Dashboard.tsx   # Task dashboard
│   │   │   ├── TaskInput.tsx   # Task creation form
│   │   │   ├── TaskCard.tsx    # Individual task display
│   │   │   ├── VoiceInput.tsx  # Voice input component
│   │   │   └── ActionSuggestions.tsx
│   │   ├── hooks/              # Custom React hooks
│   │   │   └── useVoiceInput.ts
│   │   ├── types/              # TypeScript type definitions
│   │   │   └── task.ts
│   │   └── lib/                # Utility functions
│   │       └── api.ts          # API client
│   ├── package.json
│   ├── tsconfig.json
│   └── tailwind.config.js
│
├── backend/                     # FastAPI backend application
│   ├── main.py                 # FastAPI app entry point
│   ├── services/               # Business logic services
│   │   ├── ai_service.py       # Gemini AI integration
│   │   ├── task_service.py     # Task management
│   │   └── reminder_service.py # Reminder generation
│   ├── models/                 # Pydantic models
│   │   └── task.py             # Task data models
│   └── requirements.txt        # Python dependencies
│
├── .github/
│   └── workflows/
│       └── deploy.yml          # CI/CD pipeline
│
├── Dockerfile                  # Multi-stage Docker build
├── .dockerignore              # Docker ignore patterns
├── .gitignore                 # Git ignore patterns
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## Getting Started

### Prerequisites

- **Node.js** 18+ and npm
- **Python** 3.11+
- **Google Gemini API Key** - Get yours at [Google AI Studio](https://makersuite.google.com/app/apikey)
- **Docker** (optional, for containerization)
- **GCP Account** (optional, for cloud deployment)

### Local Development Setup

#### 1. Clone the Repository
```bash
git clone <repository-url>
cd last-minute-life-saver
```

#### 2. Environment Configuration
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_api_key_here
```

#### 3. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start backend server
python main.py
# Backend will run on http://localhost:8000
```

#### 4. Frontend Setup
Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
# Frontend will run on http://localhost:3000
```

#### 5. Access the Application
Open your browser and navigate to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)

## Usage Guide

### Adding Tasks
1. Click on the task input form
2. Enter title, description, and deadline
3. Optionally use voice input by clicking the microphone button
4. Click "Add Task" to create

### Task Prioritization
- Tasks are automatically prioritized using Gemini AI
- Priority levels: Critical (red), High (orange), Medium (yellow), Low (green)
- Each task shows urgency and impact scores

### Managing Tasks
- Change status using the dropdown (Pending/In Progress/Completed)
- Filter tasks by status using the filter buttons
- Click "Show Action Suggestions" to see AI-generated next steps

### Generating Reminders
- Click the "📧 Reminder" button on any task
- View generated notification text, email template, and SMS template
- Copy templates for use in your communication tools

## Docker Deployment

### Build Docker Image
```bash
docker build -t last-minute-life-saver .
```

### Run Container Locally
```bash
docker run -p 8000:8000 -p 3000:3000 \
  -e GEMINI_API_KEY=your_api_key \
  last-minute-life-saver
```

## Google Cloud Run Deployment

### Prerequisites
1. Create a GCP project
2. Enable Cloud Run and Container Registry APIs
3. Create a service account with appropriate permissions
4. Download service account key JSON

### GitHub Secrets Configuration
Add these secrets to your GitHub repository:
- `GCP_PROJECT_ID` - Your GCP project ID
- `GCP_SA_KEY` - Service account key JSON (entire content)
- `GEMINI_API_KEY` - Your Gemini API key
- `FRONTEND_URL` - Your frontend URL (optional)

### Automatic Deployment
Push to the `main` branch to trigger automatic deployment:

```bash
git add .
git commit -m "Deploy to Cloud Run"
git push origin main
```

### Manual Deployment
```bash
# Build and tag
docker build -t gcr.io/YOUR_PROJECT_ID/last-minute-life-saver .

# Push to GCR
docker push gcr.io/YOUR_PROJECT_ID/last-minute-life-saver

# Deploy to Cloud Run
gcloud run deploy last-minute-life-saver \
  --image gcr.io/YOUR_PROJECT_ID/last-minute-life-saver \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=your_key
```

## API Endpoints

### Tasks
- `POST /api/tasks` - Create a new task
- `GET /api/tasks` - List all tasks
- `GET /api/tasks/{task_id}` - Get specific task
- `PATCH /api/tasks/{task_id}/status` - Update task status

### AI Features
- `POST /api/tasks/prioritize` - Prioritize tasks using AI
- `POST /api/reminders/generate/{task_id}` - Generate reminder

### Health Check
- `GET /` - API health check

Full API documentation available at `/docs` when running the backend.

## Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## Features Not Yet Implemented

Due to hackathon time constraints, the following are scaffolded but not fully implemented:
- Persistent database storage (currently uses in-memory storage)
- User authentication and multi-user support
- Scheduled reminder delivery
- Real-time notifications
- Task sharing and collaboration

## Troubleshooting

### Common Issues

**Voice input not working:**
- Ensure you're using HTTPS or localhost
- Grant microphone permissions in browser
- Check browser compatibility (Chrome/Edge recommended)

**AI features returning fallback results:**
- Verify GEMINI_API_KEY is set correctly
- Check API quota limits
- Review backend logs for errors

**CORS errors:**
- Ensure backend URL is correct in frontend config
- Check CORS middleware configuration in backend

**Docker build fails:**
- Ensure Docker has enough memory allocated
- Check internet connection for dependency downloads
- Verify all files are present and .dockerignore is correct

## Contributing

This is a hackathon prototype. Feel free to fork and extend!

## License

MIT License - See LICENSE file for details

## Acknowledgments

- Built for the **Vibe2Ship Hackathon**
- Powered by **Google Gemini AI**
- Designed for students, professionals, and business owners who need help managing deadlines

## Contact

For questions or feedback about this hackathon project, please open an issue on GitHub.

---

**Built with ❤️ for Vibe2Ship Hackathon 2024**
