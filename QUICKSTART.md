# Quick Start Guide - Last-Minute Life Saver

Get up and running in 5 minutes! ⚡

## Prerequisites

- Node.js 18+ and npm
- Python 3.11+
- Google Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))

## 🚀 Fast Setup (3 Steps)

### Step 1: Clone and Setup Environment

```bash
# Clone the repository
git clone <your-repo-url>
cd last-minute-life-saver

# Copy environment template
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_key_here
```

### Step 2: Start Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
python main.py
```

Backend runs on **http://localhost:8000** ✅

### Step 3: Start Frontend (New Terminal)

```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs on **http://localhost:3000** ✅

## 🎉 You're Ready!

Open **http://localhost:3000** in your browser.

## Quick Usage

1. **Add a task**: Fill in title, description, and deadline
2. **Use voice**: Click the microphone icon to dictate tasks
3. **View priorities**: Tasks are automatically prioritized by AI
4. **Update status**: Change task status with the dropdown
5. **Get reminders**: Click "📧 Reminder" to generate templates

## 🐳 Docker Quick Start (Alternative)

If you prefer Docker:

```bash
# Build
docker build -t last-minute-life-saver .

# Run
docker run -p 8000:8000 -p 3000:3000 \
  -e GEMINI_API_KEY=your_key \
  last-minute-life-saver
```

Visit **http://localhost:3000**

## Troubleshooting

**Backend fails to start?**
- Check if port 8000 is available
- Verify GEMINI_API_KEY is set in .env

**Frontend fails to start?**
- Check if port 3000 is available
- Run `npm install` again
- Clear node_modules and reinstall

**Voice input not working?**
- Use Chrome or Edge browser
- Grant microphone permissions
- Must use HTTPS or localhost

**AI features not working?**
- Verify GEMINI_API_KEY is valid
- Check API quota limits
- Review backend console for errors

## Next Steps

- Read [README.md](README.md) for full documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for cloud deployment
- Explore API docs at http://localhost:8000/docs

## Need Help?

Open an issue on GitHub or check the troubleshooting section in README.md.

---

**Happy hacking!** 🎉
