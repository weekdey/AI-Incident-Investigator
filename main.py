import argparse
from pathlib import Path
from graph import incident_graph


def print_report(result):
    print("\n================================")
    print("INCIDENT REPORT")
    print("================================")
    print(f"Incident Type: {result['incident_type']}")
    print(f"Affected System: {result['affected_system']}")
    print(f"Severity: {result['severity'].upper()}")
    print(f"Errors: {result['error_count']} | Warnings: {result['warning_count']}")
    print(f"Indicators: {', '.join(result['indicators']) or 'none'}")
    print("\nKNOWLEDGE ANALYSIS\n----------------------")
    print(result["knowledge_analysis"])
    print("\nRUNBOOK SOURCES\n----------------------")
    for source in result["knowledge_sources"]:
        print(f"- {source}")
    print("\nAUTOMATED DIAGNOSTICS\n----------------------")
    for d in result["workflow_results"]["diagnostic_results"]:
        print(f"- {d['service']}: {d['status'].upper()} — {d['details']}")
    print("\nESCALATION DECISION\n----------------------")
    if "ticket" in result:
        print("Decision: ESCALATE")
        print(f"Reason: {result['escalation_reason']}")
        print(f"Ticket: {result['ticket']['incident_id']}")
    else:
        print("Decision: NO ESCALATION")


def main():
    parser = argparse.ArgumentParser(description="Multi-agent AI incident investigator")
    parser.add_argument("log_file", nargs="?", default="sample_logs/database_incident.log")
    args = parser.parse_args()
    if not Path(args.log_file).exists():
        raise SystemExit(f"Log file not found: {args.log_file}")
    print("\nAI INCIDENT INVESTIGATOR")
    result = incident_graph.invoke({"log_file": args.log_file})
    print_report(result)


if __name__ == "__main__":
    main()
