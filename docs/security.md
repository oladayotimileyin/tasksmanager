# Security Best Practices

## Authentication

- JWT tokens are used for API authentication
- Tokens have a configurable expiration time (default: 30 minutes)
- Refresh tokens should be stored securely (httpOnly cookies in production)
- Passwords are hashed using bcrypt

## Environment Variables

- Never commit `.env` files to version control
- Use `.env.example` as a template without real values
- Rotate secrets periodically, especially SECRET_KEY
- Use different keys for development and production

## API Security

### CORS
- CORS is configured to allow only the frontend origin
- In production, specify exact origins (no wildcards)

### Input Validation
- All API inputs are validated using Pydantic schemas
- String lengths are constrained to prevent abuse
- File uploads are validated for type and size

### Rate Limiting
- Implement rate limiting for public endpoints
- Use stricter limits for authentication endpoints
- Consider per-user rate limits for API access

## Database Security

- Use parameterized queries (SQLAlchemy ORM handles this)
- Database credentials are stored in environment variables
- Use least-privilege database users
- Enable SSL for database connections in production

## Frontend Security

- Use CSP headers to prevent XSS attacks
- Sanitize any user-generated content before rendering
- Store tokens in httpOnly cookies (not localStorage)
- Implement CSRF protection for state-changing requests

## Third-Party Integration Security

### Google APIs
- Store OAuth tokens encrypted at rest
- Request minimal scopes needed
- Implement token refresh properly
- Revoke tokens when user disconnects

### Gemini AI
- Do not send sensitive user data to AI APIs
- Sanitize AI responses before displaying to users
- Implement content filtering for AI-generated content

## Deployment Security

- Use HTTPS everywhere
- Keep dependencies updated
- Run security audits: `npm audit`, `pip-audit`
- Enable security headers (HSTS, X-Content-Type-Options, etc.)
- Use Docker images from trusted sources
- Scan container images for vulnerabilities

## Data Privacy

- Minimize data collection
- Implement data export functionality
- Provide account deletion capability
- Log access to sensitive data
- Comply with relevant privacy regulations

## Incident Response

- Monitor error logs for suspicious activity
- Set up alerts for unusual patterns
- Have a plan for credential rotation
- Document security contacts and escalation procedures
