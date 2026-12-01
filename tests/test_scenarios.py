from agents.investigation_agent import analyze_logs
from agents.intake_agent import classify_incident

CASES = [
    ("sample_logs/database_incident.log", "Database Connectivity Failure"),
    ("sample_logs/authentication_incident.log", "Authentication Failure"),
    ("sample_logs/performance_incident.log", "Performance Degradation"),
    ("sample_logs/api_incident.log", "API Failure"),
    ("sample_logs/deployment_incident.log", "Deployment Failure"),
]


def main():
    correct = 0
    print("SCENARIO VALIDATION")
    print("=" * 60)
    for path, expected in CASES:
        investigation = analyze_logs(path)
        actual = classify_incident(investigation)["incident_type"]
        passed = actual == expected
        correct += int(passed)
        print(f"{'PASS' if passed else 'FAIL'} | {path} | expected={expected} | actual={actual}")
    accuracy = correct / len(CASES) * 100
    print("=" * 60)
    print(f"Classification accuracy: {correct}/{len(CASES)} = {accuracy:.1f}%")


if __name__ == "__main__":
    main()
