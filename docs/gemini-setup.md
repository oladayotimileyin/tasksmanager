# Gemini API Setup

This guide explains how to get and configure a Google Gemini API key for the AI assistant features.

## Getting Your API Key

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key" in the left sidebar
4. Click "Create API Key"
5. Select or create a Google Cloud project
6. Copy the generated API key

## Configuration

Add the API key to your environment file:

### Backend (.env)

```env
GEMINI_API_KEY=your-api-key-here
```

## Usage in the Application

The AI assistant uses Gemini for:
- Natural language task creation
- Smart task prioritization
- Productivity insights and suggestions
- Conversational assistance

## API Limits

The free tier includes:
- 60 requests per minute
- 1 million tokens per minute
- No daily limit on requests

For production use, consider upgrading to a paid plan for higher limits.

## Troubleshooting

### "API key not valid" Error
- Ensure the API key is copied correctly
- Check that the key is active in Google AI Studio
- Verify the associated Google Cloud project is active

### Rate Limiting
- The application implements exponential backoff for rate limit errors
- Consider caching AI responses for common queries

### Region Restrictions
- Gemini API is not available in all regions
- Check [supported regions](https://ai.google.dev/available_regions) if you encounter access issues

## Security Notes

- Never commit API keys to version control
- Use environment variables for all sensitive configuration
- Rotate keys periodically
- Monitor usage in Google Cloud Console
