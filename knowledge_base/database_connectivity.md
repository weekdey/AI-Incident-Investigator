# Database Connectivity Failure Runbook
A database connectivity failure occurs when an application cannot establish a database connection.

## Symptoms
Database connection timeouts, repeated retries, authentication failures, slow responses.

## Diagnostics
1. Verify database availability.
2. Check network connectivity between the application and database.
3. Inspect connection pool usage.
4. Verify credentials and recent configuration changes.

## Escalation
Escalate if connectivity cannot be restored, multiple services are affected, or the root cause remains unknown.
