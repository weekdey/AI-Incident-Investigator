PRIORITY = [
    ("database_connectivity", "Database Connectivity Failure", "Database / Dependent Service"),
    ("deployment_failure", "Deployment Failure", "Deployment Pipeline"),
    ("api_failure", "API Failure", "API Service"),
    ("authentication_failure", "Authentication Failure", "Authentication Service"),
    ("performance_degradation", "Performance Degradation", "Application Service"),
]


def classify_incident(investigation_results):
    indicators = investigation_results.get("indicators", [])
    errors = investigation_results.get("error_count", 0)

    incident_type = "Unknown Incident"
    affected_system = "Unknown System"
    for indicator, name, system in PRIORITY:
        if indicator in indicators:
            incident_type, affected_system = name, system
            break

    severity = "high" if errors >= 5 else "medium" if errors >= 2 else "low"
    if "deployment_failure" in indicators and errors >= 3:
        severity = "high"

    return {
        "incident_type": incident_type,
        "affected_system": affected_system,
        "severity": severity,
        "requires_escalation": severity == "high" or incident_type == "Unknown Incident",
    }
