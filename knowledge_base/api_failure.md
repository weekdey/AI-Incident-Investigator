# API Failure Runbook
An API failure occurs when an API cannot successfully process or respond to requests.

## Symptoms
HTTP 500 errors, failed API requests, service unavailable errors, request timeouts, increased response times.

## Diagnostics
1. Check API service availability.
2. Review HTTP status codes and response times.
3. Verify dependent services.
4. Review recent deployments and server-side logs.

## Escalation
Escalate when the API remains unavailable, HTTP 500 errors continue, multiple services are affected, or the root cause is unknown.
