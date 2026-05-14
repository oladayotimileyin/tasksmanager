# Troubleshooting

## Common Issues

### Frontend Issues

#### "Module not found" errors after cloning

```bash
cd frontend
rm -rf node_modules
pnpm install
```

#### Build fails with TypeScript errors

```bash
cd frontend
pnpm tsc --noEmit
```

Fix any reported type errors, then retry the build.

#### Styles not loading

1. Ensure `globals.css` is imported in the root layout
2. Check that Tailwind config includes all content paths
3. Clear the `.next` cache: `rm -rf .next && pnpm dev`

#### Dark mode not working

1. Verify `ThemeProvider` is in the root layout
2. Check that `darkMode: ["class"]` is in tailwind.config.ts
3. Ensure `suppressHydrationWarning` is on the `<html>` element

### Backend Issues

#### "ModuleNotFoundError" when starting the server

```bash
cd backend
pip install -r requirements.txt
```

#### Database connection errors

1. Ensure PostgreSQL is running:
```bash
docker compose up -d postgres
```

2. Verify DATABASE_URL in your .env file matches the running instance

3. Check if the database exists:
```bash
docker compose exec postgres psql -U ailifeos -l
```

#### Alembic migration errors

```bash
cd backend
# Check current migration state
alembic current

# If migrations are out of sync, stamp to current
alembic stamp head

# Generate new migration
alembic revision --autogenerate -m "fix"
alembic upgrade head
```

#### CORS errors

Ensure the frontend URL is included in CORS_ORIGINS in backend .env:
```env
CORS_ORIGINS=["http://localhost:3000"]
```

### Docker Issues

#### Services not starting

```bash
# View logs
docker compose logs

# Rebuild images
docker compose build --no-cache

# Reset everything
docker compose down -v
docker compose up -d
```

#### Port already in use

```bash
# Find and kill the process using the port
lsof -i :3000  # or :8000, :5432, :6379
kill -9 <PID>
```

#### PostgreSQL data corruption

```bash
# Reset the database volume
docker compose down -v
docker compose up -d postgres
cd backend && alembic upgrade head
```

### API Key Issues

#### Gemini API "401 Unauthorized"
- Verify key is valid in [Google AI Studio](https://aistudio.google.com/)
- Ensure key is correctly set in backend .env
- Restart the backend after changing .env

#### Google Calendar "redirect_uri_mismatch"
- Ensure redirect URI in Google Console matches GOOGLE_REDIRECT_URI exactly
- Include the full path: `http://localhost:8000/api/v1/calendar/callback`

## Performance Issues

### Slow API responses
- Check database query performance with logging
- Verify Redis is running for caching
- Check if background tasks are blocking the event loop

### High memory usage
- Monitor with `docker stats`
- Consider connection pooling settings for PostgreSQL
- Check for memory leaks in long-running processes

## Getting Help

If you cannot resolve an issue:
1. Check existing GitHub issues
2. Include full error messages and logs
3. Specify your OS, Python version, and Node version
4. Describe steps to reproduce the issue
