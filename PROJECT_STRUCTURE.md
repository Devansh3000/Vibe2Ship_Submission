# Project Structure - Last-Minute Life Saver

Complete file and folder organization with annotations.

## 📁 Directory Tree

```
last-minute-life-saver/
│
├── 📁 frontend/                          # Next.js Frontend Application
│   ├── 📁 src/
│   │   ├── 📁 app/                       # Next.js 14 App Router
│   │   │   ├── 📄 page.tsx               # Main page - integrates all components
│   │   │   ├── 📄 layout.tsx             # Root layout with header/footer
│   │   │   └── 📄 globals.css            # Global Tailwind CSS styles
│   │   │
│   │   ├── 📁 components/                # React Components
│   │   │   ├── 📄 Dashboard.tsx          # Task list display with filtering
│   │   │   ├── 📄 TaskCard.tsx           # Individual task card with actions
│   │   │   ├── 📄 TaskInput.tsx          # Task creation form with validation
│   │   │   ├── 📄 VoiceInput.tsx         # Voice-to-text input component
│   │   │   └── 📄 ActionSuggestions.tsx  # AI-generated action display
│   │   │
│   │   ├── 📁 hooks/                     # Custom React Hooks
│   │   │   └── 📄 useVoiceInput.ts       # Web Speech API integration
│   │   │
│   │   ├── 📁 types/                     # TypeScript Type Definitions
│   │   │   └── 📄 task.ts                # Task interfaces and types
│   │   │
│   │   └── 📁 lib/                       # Utility Libraries
│   │       └── 📄 api.ts                 # API client with Axios
│   │
│   ├── 📄 package.json                   # Frontend dependencies
│   ├── 📄 tsconfig.json                  # TypeScript configuration
│   ├── 📄 tailwind.config.js             # Tailwind CSS configuration
│   ├── 📄 postcss.config.js              # PostCSS configuration
│   ├── 📄 next.config.js                 # Next.js configuration
│   └── 📄 .eslintrc.json                 # ESLint configuration
│
├── 📁 backend/                           # FastAPI Backend Application
│   ├── 📄 main.py                        # FastAPI app entry point with endpoints
│   │
│   ├── 📁 services/                      # Business Logic Services
│   │   ├── 📄 __init__.py
│   │   ├── 📄 ai_service.py              # Gemini API integration with retry logic
│   │   ├── 📄 task_service.py            # Task CRUD operations
│   │   └── 📄 reminder_service.py        # Reminder and template generation
│   │
│   ├── 📁 models/                        # Pydantic Data Models
│   │   ├── 📄 __init__.py
│   │   └── 📄 task.py                    # Task validation models
│   │
│   ├── 📁 tests/                         # Backend Unit Tests
│   │   ├── 📄 __init__.py
│   │   ├── 📄 test_ai_service.py         # AI service tests
│   │   └── 📄 test_task_service.py       # Task service tests
│   │
│   ├── 📄 requirements.txt               # Python dependencies
│   ├── 📄 .env.example                   # Backend environment template
│   └── 📄 __init__.py                    # Package marker
│
├── 📁 .github/                           # GitHub Configuration
│   └── 📁 workflows/
│       └── 📄 deploy.yml                 # CI/CD pipeline for GCP Cloud Run
│
├── 📁 .kiro/                             # Kiro Spec Files
│   └── 📁 specs/
│       └── 📁 last-minute-life-saver/
│           ├── 📄 .config.kiro           # Spec configuration
│           ├── 📄 design.md              # Technical design document
│           └── 📄 requirements.md        # Requirements document
│
├── 📄 Dockerfile                         # Multi-stage Docker build configuration
├── 📄 .dockerignore                      # Docker ignore patterns
├── 📄 .gitignore                         # Git ignore patterns
├── 📄 .env.example                       # Environment variables template
│
├── 📄 README.md                          # Main project documentation
├── 📄 QUICKSTART.md                      # Quick setup guide
├── 📄 DEPLOYMENT.md                      # GCP deployment guide
├── 📄 PROJECT_STRUCTURE.md               # This file
│
└── 📄 setup.sh                           # Automated setup script
```

## 📝 File Annotations

### Frontend Components

| File | Purpose | Key Features |
|------|---------|--------------|
| `Dashboard.tsx` | Main task display | Filtering, sorting, refresh functionality |
| `TaskCard.tsx` | Individual task | Status updates, reminder generation, action suggestions |
| `TaskInput.tsx` | Task creation | Form validation, voice integration |
| `VoiceInput.tsx` | Voice capture | Web Speech API, real-time transcription |
| `ActionSuggestions.tsx` | AI suggestions | Displays AI-generated next steps |

### Backend Services

| File | Purpose | Key Features |
|------|---------|--------------|
| `ai_service.py` | Gemini AI integration | Prioritization, retry logic, fallback mode |
| `task_service.py` | Task management | CRUD operations, in-memory storage |
| `reminder_service.py` | Reminder generation | Email/SMS templates, notification text |

### Configuration Files

| File | Purpose |
|------|---------|
| `tsconfig.json` | TypeScript compiler settings |
| `tailwind.config.js` | Tailwind CSS custom theme |
| `next.config.js` | Next.js build configuration |
| `requirements.txt` | Python package dependencies |
| `Dockerfile` | Container build instructions |
| `deploy.yml` | GitHub Actions CI/CD pipeline |

## 🔑 Key Integration Points

### Frontend → Backend Communication
```
src/lib/api.ts → HTTP requests → backend/main.py endpoints
```

### Backend → Gemini AI
```
services/ai_service.py → Google Generative AI SDK → Gemini API
```

### Voice Input Flow
```
VoiceInput.tsx → Web Speech API → useVoiceInput.ts → TaskInput.tsx
```

### Task Prioritization Flow
```
Dashboard → api.prioritizeTasks() → /api/tasks/prioritize → ai_service.prioritize_tasks() → Gemini API
```

## 📦 Key Dependencies

### Frontend
- **next**: ^14.0.0 - React framework
- **react**: ^18.2.0 - UI library
- **tailwindcss**: ^3.3.0 - CSS framework
- **axios**: ^1.6.0 - HTTP client
- **typescript**: ^5.3.0 - Type safety

### Backend
- **fastapi**: 0.109.0 - Web framework
- **uvicorn**: 0.27.0 - ASGI server
- **google-generativeai**: 0.3.2 - Gemini AI SDK
- **pydantic**: 2.5.3 - Data validation
- **python-dotenv**: 1.0.0 - Environment management

## 🎯 File Size Reference

**Approximate line counts:**
- Frontend components: ~100-200 lines each
- Backend services: ~150-300 lines each
- API client: ~80 lines
- Main FastAPI app: ~180 lines
- Test files: ~50-100 lines each

## 🚀 Build Outputs

**Frontend Build:**
```
frontend/.next/          # Next.js build output
frontend/out/            # Static export (if used)
```

**Docker Build:**
```
Image size: ~800MB-1.2GB (optimized multi-stage build)
```

## 📊 Code Statistics

**Total Files:** ~35+ source files
**Total Lines:** ~3,500+ lines of code
**Languages:**
- TypeScript/JavaScript: ~60%
- Python: ~35%
- Config/Markdown: ~5%

## 🔐 Security Files

| File | Security Purpose |
|------|-----------------|
| `.gitignore` | Prevents committing secrets |
| `.env.example` | Template for environment variables |
| `backend/.env.example` | Backend-specific env template |

**Never commit:**
- `.env` files
- `key.json` (GCP service account)
- `node_modules/`
- `__pycache__/`
- Virtual environment directories

## 🧪 Test Coverage

**Backend Tests:**
- `test_ai_service.py` - AI service unit tests
- `test_task_service.py` - Task service unit tests

**Frontend Tests:**
- Not yet implemented (can add Jest/React Testing Library)

## 📱 Responsive Design

**Tailwind breakpoints used:**
- Mobile: < 640px
- Tablet: 640px - 1024px
- Desktop: > 1024px

All components are mobile-responsive using Tailwind's responsive utilities.

## 🌐 API Endpoints

**RESTful API structure:**
```
GET    /                           - Health check
POST   /api/tasks                  - Create task
GET    /api/tasks                  - List tasks
GET    /api/tasks/{id}             - Get task
PATCH  /api/tasks/{id}/status      - Update status
POST   /api/tasks/prioritize       - Prioritize tasks
POST   /api/reminders/generate/{id} - Generate reminder
```

## 🎨 UI Component Hierarchy

```
App (layout.tsx)
└── Main Page (page.tsx)
    ├── TaskInput
    │   └── VoiceInput
    ├── Dashboard
    │   └── TaskCard[]
    │       └── ActionSuggestions
    └── Error/Success Messages
```

## 📚 Documentation Files

| File | Content |
|------|---------|
| `README.md` | Complete project documentation |
| `QUICKSTART.md` | 5-minute setup guide |
| `DEPLOYMENT.md` | GCP deployment instructions |
| `PROJECT_STRUCTURE.md` | This file - architecture overview |

---

**This structure supports:**
- ✅ Local development
- ✅ Docker containerization
- ✅ GCP Cloud Run deployment
- ✅ CI/CD automation
- ✅ Horizontal scaling
- ✅ Easy maintenance

**Last Updated:** 2024
