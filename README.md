# AI Life OS

An intelligent personal productivity platform that combines task management, habit tracking, calendar integration, and AI-powered insights to help you organize and optimize your daily life.

## Features

- **Smart Task Management** - AI-prioritized tasks with natural language input
- **Habit Tracking** - Build and maintain habits with streak tracking and analytics
- **Calendar Integration** - Google Calendar sync with intelligent scheduling
- **Project Management** - Organize tasks into projects with progress tracking
- **Goal Setting** - Set and track long-term goals with milestone support
- **AI Assistant** - Gemini-powered conversational assistant for productivity
- **Voice Input** - Voice-to-task conversion using speech recognition
- **Analytics Dashboard** - Productivity insights and trends
- **Smart Notifications** - Context-aware reminders across multiple channels

## Tech Stack

### Frontend
- Next.js 14 (App Router)
- TypeScript
- TailwindCSS
- ShadCN UI
- next-themes (dark mode)

### Backend
- FastAPI (Python 3.9)
- SQLAlchemy 2.0 (async)
- PostgreSQL 15
- Redis (caching/queues)
- Alembic (migrations)

### AI & Integrations
- Google Gemini API
- Google Calendar API
- Web Speech API

## Quick Start

### Prerequisites
- Node.js 20+
- Python 3.9+
- pnpm 11+
- Docker & Docker Compose

### Development Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd tasksmanager
```

2. Copy environment files:
```bash
cp .env.example .env
cp frontend/.env.example frontend/.env.local
cp backend/.env.example backend/.env
```

3. Start with Docker:
```bash
make docker-up
```

Or run services individually:

```bash
# Frontend
cd frontend && pnpm install && pnpm dev

# Backend
cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload
```

4. Open http://localhost:3000 in your browser.

## Project Structure

```
tasksmanager/
├── frontend/          # Next.js 14 application
│   ├── src/
│   │   ├── app/       # App Router pages
│   │   ├── components/# UI components
│   │   ├── lib/       # Utilities
│   │   ├── hooks/     # Custom hooks
│   │   ├── types/     # TypeScript types
│   │   └── services/  # API services
│   └── ...
├── backend/           # FastAPI application
│   ├── app/
│   │   ├── api/       # Route handlers
│   │   ├── models/    # SQLAlchemy models
│   │   ├── schemas/   # Pydantic schemas
│   │   ├── services/  # Business logic
│   │   ├── core/      # Config & security
│   │   └── db/        # Database setup
│   └── ...
├── docs/              # Documentation
├── docker-compose.yml # Docker services
└── Makefile           # Common commands
```

## Documentation

- [Local Setup](docs/setup.md)
- [Architecture](docs/architecture.md)
- [Gemini API Setup](docs/gemini-setup.md)
- [Google Calendar Setup](docs/google-calendar-setup.md)
- [Deployment](docs/deployment.md)
- [Voice Setup](docs/voice-setup.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Security](docs/security.md)

## License

MIT
