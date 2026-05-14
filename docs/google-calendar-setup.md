# Google Calendar API OAuth Setup

This guide explains how to set up Google Calendar API integration for syncing events.

## Prerequisites

- A Google Cloud Platform account
- A Google Cloud project

## Setup Steps

### 1. Enable the Google Calendar API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project (or create a new one)
3. Navigate to "APIs & Services" > "Library"
4. Search for "Google Calendar API"
5. Click "Enable"

### 2. Configure OAuth Consent Screen

1. Go to "APIs & Services" > "OAuth consent screen"
2. Select "External" user type (or "Internal" for workspace accounts)
3. Fill in the application information:
   - App name: "AI Life OS"
   - User support email: your email
   - Authorized domains: your domain
4. Add scopes:
   - `https://www.googleapis.com/auth/calendar.readonly`
   - `https://www.googleapis.com/auth/calendar.events`
5. Add test users (for development)
6. Save

### 3. Create OAuth Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Application type: "Web application"
4. Name: "AI Life OS Backend"
5. Authorized redirect URIs:
   - Development: `http://localhost:8000/api/v1/calendar/callback`
   - Production: `https://your-domain.com/api/v1/calendar/callback`
6. Click "Create"
7. Copy the Client ID and Client Secret

### 4. Configure Environment Variables

Add to your backend `.env` file:

```env
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
GOOGLE_REDIRECT_URI=http://localhost:8000/api/v1/calendar/callback
```

## How It Works

1. User clicks "Connect Google Calendar" in the app
2. User is redirected to Google OAuth consent screen
3. After approval, Google redirects back with an authorization code
4. Backend exchanges the code for access/refresh tokens
5. Tokens are stored securely for ongoing calendar sync

## Syncing Behavior

- Events are synced periodically (every 15 minutes)
- Users can trigger manual sync
- Two-way sync: changes in the app reflect in Google Calendar and vice versa
- Recurring events are supported via RRULE

## Troubleshooting

### "Access Denied" Error
- Ensure the user is added as a test user (during development)
- Verify redirect URI matches exactly

### "Invalid Client" Error
- Double-check Client ID and Secret
- Ensure credentials are for a "Web application" type

### Sync Issues
- Check that the Calendar API is enabled
- Verify token hasn't expired (auto-refresh should handle this)
- Check application logs for specific error messages
