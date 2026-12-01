from pathlib import Path


def analyze_logs(log_file):
    path = Path(log_file)
    if not path.exists():
        return {"status": "error", "message": f"Log file not found: {log_file}"}

    text = path.read_text(encoding="utf-8")
    indicators = []

    rules = [
        ("database_connectivity", ["Database connection timeout", "database unreachable"]),
        ("authentication_failure", ["Authentication request failed", "Token validation failed"]),
        ("api_failure", ["HTTP 500", "API request failed", "Service dependency unavailable"]),
        ("deployment_failure", ["Deployment failed", "rollback initiated", "Missing environment variable", "health check failed"]),
        ("performance_degradation", ["response time exceeded", "CPU usage reached", "Memory usage reached", "Request timeout"]),
    ]

    for indicator, phrases in rules:
        if any(phrase.lower() in text.lower() for phrase in phrases):
            indicators.append(indicator)

    return {
        "status": "success",
        "error_count": text.count("ERROR"),
        "warning_count": text.count("WARN"),
        "indicators": indicators,
        "log_excerpt": "\n".join(text.splitlines()[-8:]),
    }
