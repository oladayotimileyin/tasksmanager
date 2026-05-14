# Deployment Guide

## Overview

AI Life OS can be deployed using:
- **Frontend**: Vercel (recommended) or any static hosting
- **Backend**: Railway, Render, or any Docker-compatible platform
- **Database**: Managed PostgreSQL (Supabase, Neon, Railway)
- **Redis**: Upstash, Railway, or managed Redis

## Frontend Deployment (Vercel)

### 1. Connect Repository

1. Go to [vercel.com](https://vercel.com)
2. Import your Git repository
3. Select the `frontend` directory as the root directory

### 2. Configure Environment Variables

Add these in Vercel project settings:

```
NEXT_PUBLIC_API_URL=https://your-backend-url.com
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=your-key
CLERK_SECRET_KEY=your-secret
```

### 3. Build Settings

- Framework Preset: Next.js
- Root Directory: `frontend`
- Build Command: `pnpm build`
- Output Directory: `.next`

### 4. Deploy

Vercel will automatically deploy on push to main branch.

## Backend Deployment (Railway)

### 1. Create Project

1. Go to [railway.app](https://railway.app)
2. Create a new project
3. Add a PostgreSQL service
4. Add a Redis service
5. Deploy from GitHub (select `backend` directory)

### 2. Configure Environment Variables

```
DATABASE_URL=postgresql+asyncpg://...  (auto-set by Railway PostgreSQL)
REDIS_URL=redis://...  (auto-set by Railway Redis)
SECRET_KEY=generate-a-secure-random-string
GEMINI_API_KEY=your-gemini-key
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-secret
GOOGLE_REDIRECT_URI=https://your-backend.railway.app/api/v1/calendar/callback
CORS_ORIGINS=["https://your-frontend.vercel.app"]
```

### 3. Deploy Settings

- Dockerfile Path: `Dockerfile`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### 4. Run Migrations

After first deployment:

```bash
railway run alembic upgrade head
```

## Database Setup

### Option 1: Railway PostgreSQL
- Automatically provisioned when adding PostgreSQL service
- Connection URL provided as environment variable

### Option 2: Supabase
1. Create a project at [supabase.com](https://supabase.com)
2. Copy the connection string from Settings > Database
3. Update `DATABASE_URL` with the async connection string

### Option 3: Neon
1. Create a project at [neon.tech](https://neon.tech)
2. Copy the connection string
3. Append `?sslmode=require` to the URL

## Post-Deployment Checklist

- [ ] All environment variables configured
- [ ] Database migrations applied
- [ ] CORS origins updated for production URLs
- [ ] Google OAuth redirect URIs updated
- [ ] Health check endpoint responding (`/health`)
- [ ] Frontend can communicate with backend
- [ ] SSL/HTTPS configured
- [ ] Error monitoring set up (optional)

## Monitoring

- Use Railway/Vercel built-in logs for basic monitoring
- Consider adding Sentry for error tracking
- Set up uptime monitoring for the health endpoint

## Scaling Considerations

- Frontend: Vercel handles scaling automatically
- Backend: Scale Railway instances as needed
- Database: Monitor connection count and query performance
- Redis: Monitor memory usage for caching
