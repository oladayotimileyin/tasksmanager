# System Architecture

## Overview

AI Life OS is a full-stack productivity platform built with a modern microservices-inspired architecture. The system consists of a Next.js frontend, FastAPI backend, PostgreSQL database, and Redis for caching and task queues.

## Architecture Diagram

```
+------------------+         +------------------+
|                  |         |                  |
|   Next.js 14     |  HTTP   |   FastAPI        |
|   Frontend       +-------->+   Backend        |
|                  |         |                  |
|   - App Router   |         |   - REST API     |
|   - ShadCN UI    |         |   - WebSocket    |
|   - TailwindCSS  |         |   - Background   |
|                  |         |     Tasks        |
+------------------+         +--------+---------+
                                      |
                             +--------+---------+
                             |                  |
                    +--------+--------+ +-------+--------+
                    |                 | |                |
                    |  PostgreSQL 15  | |  Redis 7       |
                    |                 | |                |
                    |  - User data    | |  - Cache       |
                    |  - Tasks        | |  - Sessions    |
                    |  - Analytics    | |  - Task Queue  |
                    |                 | |                |
                    +-----------------+ +----------------+

                    +------------------+
                    |  External APIs   |
                    |                  |
                    |  - Gemini AI     |
                    |  - Google Cal    |
                    |  - Web Speech    |
                    +------------------+
```

## Frontend Architecture

The frontend uses Next.js 14 with the App Router pattern:

```
frontend/src/
├── app/              # Route handlers and pages
│   ├── (auth)/       # Authentication pages (login, signup)
│   ├── (dashboard)/  # Main app pages (protected)
│   └── layout.tsx    # Root layout with providers
├── components/
│   ├── ui/           # ShadCN UI components
│   └── layout/       # Layout components (Sidebar, Header)
├── lib/              # Utility functions and API client
├── hooks/            # Custom React hooks
├── types/            # TypeScript type definitions
└── services/         # API service layer
```

### Key Patterns
- Server Components by default, Client Components when needed
- Route groups for layout organization
- Centralized API client for backend communication
- Dark mode support via next-themes

## Backend Architecture

The backend follows a layered architecture:

```
backend/app/
├── api/v1/           # Route handlers (controllers)
├── models/           # SQLAlchemy ORM models
├── schemas/          # Pydantic request/response schemas
├── services/         # Business logic layer
├── core/             # Configuration and security
└── db/               # Database connection and session management
```

### Key Patterns
- Async-first with SQLAlchemy 2.0 and asyncpg
- Pydantic v2 for request validation and serialization
- JWT-based authentication
- Modular router structure under /api/v1/
- Alembic for database migrations

## Data Models

### Core Entities
- **User** - Authentication and profile data
- **Task** - Individual tasks with priority, status, and recurrence
- **Project** - Task grouping and organization
- **Goal** - Long-term objectives with progress tracking
- **Habit** - Recurring behaviors with streak tracking
- **CalendarEvent** - Schedule items with Google Calendar sync
- **Notification** - Multi-channel notification system
- **AIConversation** - AI chat history and context
- **ProductivityAnalytics** - Daily productivity metrics

## API Design

All API endpoints follow RESTful conventions:

- `GET /api/v1/{resource}` - List resources
- `POST /api/v1/{resource}` - Create resource
- `GET /api/v1/{resource}/{id}` - Get single resource
- `PUT /api/v1/{resource}/{id}` - Update resource
- `DELETE /api/v1/{resource}/{id}` - Delete resource

## Security

- JWT tokens for API authentication
- CORS configured for frontend origin
- Input validation via Pydantic schemas
- SQL injection prevention via SQLAlchemy ORM
- Environment-based configuration (no secrets in code)
