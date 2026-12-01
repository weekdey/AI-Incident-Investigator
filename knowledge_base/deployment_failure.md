# Deployment Failure Runbook
A deployment failure occurs when a release cannot be deployed successfully or fails post-deployment health checks.

## Symptoms
Failed pipeline stages, missing environment variables, failed health checks, automatic rollback, application startup errors.

## Diagnostics
1. Review deployment and build logs.
2. Verify required environment variables and secrets are configured.
3. Check application health endpoints.
4. Compare the release with the last known-good deployment.
5. Review recent configuration and dependency changes.

## Resolution and Escalation
Do not force a broken release into production. Roll back to the last known-good version when approved. Escalate if rollback fails, production remains unhealthy, or the cause cannot be identified.
