def result(service, status, details, **metrics):
    return {"service": service, "status": status, "details": details, **metrics}


def run_workflow(incident):
    incident_type = incident.get("incident_type", "")
    checks = {
        "Database Connectivity Failure": [
            result("Database", "unreachable", "Database connection timed out."),
            result("Authentication Service", "degraded", "Dependent authentication requests are failing."),
        ],
        "Authentication Failure": [
            result("Authentication Service", "degraded", "Authentication requests are failing.", failed_requests=14),
        ],
        "Performance Degradation": [
            result("Application Resources", "degraded", "CPU is critically high and memory is elevated.", cpu_usage=96, memory_usage=88),
            result("Application Performance", "degraded", "Response time exceeds the acceptable threshold.", response_time_ms=4200),
        ],
        "API Failure": [
            result("API Service", "degraded", "API is returning repeated HTTP 500 errors.", http_status=500, response_time_ms=3500),
        ],
        "Deployment Failure": [
            result("Deployment Pipeline", "failed", "Production health check failed after deployment.", deployment_status="failed"),
            result("Application Health", "degraded", "New release is not passing health checks."),
        ],
    }
    diagnostics = checks.get(incident_type, [result("Unknown", "no_check_available", "No automated diagnostic is available.")])
    return {"workflow_status": "completed", "diagnostic_results": diagnostics}
