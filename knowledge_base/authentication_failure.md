# Authentication Failure Runbook
Authentication failures prevent users from successfully authenticating.

## Symptoms
Failed logins, token validation failures, authentication timeouts.

## Diagnostics
1. Check authentication service availability.
2. Review repeated failures and token errors.
3. Verify dependent services are reachable.
4. Determine whether one or multiple users are affected.

## Escalation
Escalate if multiple users are affected, the service remains unavailable, suspicious activity appears, or the root cause is unknown.
