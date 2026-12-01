import csv
import statistics
import time
from pathlib import Path

from graph import incident_graph

BASE = Path(__file__).resolve().parent
SCENARIO_DIR = BASE / "scenarios"
RESULTS_CSV = BASE / "validation_results.csv"

CASES = [
    # id, file, expected incident, expected runbook, expected workflow service
    ("DB-01", "db_01.log", "Database Connectivity Failure", "database_connectivity.md", "Database"),
    ("DB-02", "db_02.log", "Database Connectivity Failure", "database_connectivity.md", "Database"),
    ("DB-03", "db_03.log", "Database Connectivity Failure", "database_connectivity.md", "Database"),
    ("DB-04", "db_04.log", "Database Connectivity Failure", "database_connectivity.md", "Database"),
    ("AUTH-01", "auth_01.log", "Authentication Failure", "authentication_failure.md", "Authentication Service"),
    ("AUTH-02", "auth_02.log", "Authentication Failure", "authentication_failure.md", "Authentication Service"),
    ("AUTH-03", "auth_03.log", "Authentication Failure", "authentication_failure.md", "Authentication Service"),
    ("AUTH-04", "auth_04.log", "Authentication Failure", "authentication_failure.md", "Authentication Service"),
    ("PERF-01", "perf_01.log", "Performance Degradation", "performance_degradation.md", "Application Resources"),
    ("PERF-02", "perf_02.log", "Performance Degradation", "performance_degradation.md", "Application Resources"),
    ("PERF-03", "perf_03.log", "Performance Degradation", "performance_degradation.md", "Application Resources"),
    ("PERF-04", "perf_04.log", "Performance Degradation", "performance_degradation.md", "Application Resources"),
    ("API-01", "api_01.log", "API Failure", "api_failure.md", "API Service"),
    ("API-02", "api_02.log", "API Failure", "api_failure.md", "API Service"),
    ("API-03", "api_03.log", "API Failure", "api_failure.md", "API Service"),
    ("API-04", "api_04.log", "API Failure", "api_failure.md", "API Service"),
    ("DEP-01", "deploy_01.log", "Deployment Failure", "deployment_failure.md", "Deployment Pipeline"),
    ("DEP-02", "deploy_02.log", "Deployment Failure", "deployment_failure.md", "Deployment Pipeline"),
    ("DEP-03", "deploy_03.log", "Deployment Failure", "deployment_failure.md", "Deployment Pipeline"),
    ("DEP-04", "deploy_04.log", "Deployment Failure", "deployment_failure.md", "Deployment Pipeline"),
]


def pct(value, total):
    return 100.0 * value / total if total else 0.0


def run():
    rows = []
    times = []

    print("\nFULL SYSTEM VALIDATION")
    print("=" * 88)
    print("20 held-out incident scenarios | Full LangGraph + RAG + workflow + escalation")
    print("=" * 88)

    for case_id, filename, expected_type, expected_runbook, expected_service in CASES:
        path = SCENARIO_DIR / filename
        started = time.perf_counter()
        try:
            result = incident_graph.invoke({"log_file": str(path)})
            elapsed = time.perf_counter() - started
            times.append(elapsed)

            actual_type = result.get("incident_type", "")
            sources = result.get("knowledge_sources", [])
            services = [d.get("service", "") for d in result.get("workflow_results", {}).get("diagnostic_results", [])]
            escalated = "ticket" in result

            classification_ok = actual_type == expected_type
            rag_ok = expected_runbook in sources
            workflow_ok = expected_service in services
            escalation_ok = escalated  # All 20 cases intentionally contain unresolved/degraded conditions.
            status = "PASS" if all((classification_ok, rag_ok, workflow_ok, escalation_ok)) else "CHECK"

            rows.append({
                "case_id": case_id,
                "scenario_file": filename,
                "expected_incident": expected_type,
                "actual_incident": actual_type,
                "classification_correct": classification_ok,
                "expected_runbook": expected_runbook,
                "retrieved_runbooks": "; ".join(sources),
                "rag_correct": rag_ok,
                "expected_workflow_service": expected_service,
                "workflow_services": "; ".join(services),
                "workflow_correct": workflow_ok,
                "expected_escalation": True,
                "actual_escalation": escalated,
                "escalation_correct": escalation_ok,
                "response_time_seconds": round(elapsed, 3),
                "status": status,
                "error": "",
            })
            print(f"{status:5} {case_id:7} | class={str(classification_ok):5} rag={str(rag_ok):5} workflow={str(workflow_ok):5} escalation={str(escalation_ok):5} | {elapsed:5.2f}s")
        except Exception as exc:
            elapsed = time.perf_counter() - started
            times.append(elapsed)
            rows.append({
                "case_id": case_id,
                "scenario_file": filename,
                "expected_incident": expected_type,
                "actual_incident": "ERROR",
                "classification_correct": False,
                "expected_runbook": expected_runbook,
                "retrieved_runbooks": "",
                "rag_correct": False,
                "expected_workflow_service": expected_service,
                "workflow_services": "",
                "workflow_correct": False,
                "expected_escalation": True,
                "actual_escalation": False,
                "escalation_correct": False,
                "response_time_seconds": round(elapsed, 3),
                "status": "ERROR",
                "error": str(exc),
            })
            print(f"ERROR {case_id:7} | {exc}")

    fields = list(rows[0].keys())
    with RESULTS_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    total = len(rows)
    class_n = sum(bool(r["classification_correct"]) for r in rows)
    rag_n = sum(bool(r["rag_correct"]) for r in rows)
    workflow_n = sum(bool(r["workflow_correct"]) for r in rows)
    escalation_n = sum(bool(r["escalation_correct"]) for r in rows)
    all_n = sum(r["status"] == "PASS" for r in rows)

    print("\n" + "=" * 88)
    print("VALIDATION SUMMARY")
    print("=" * 88)
    print(f"Scenarios run:                  {total}")
    print(f"Classification accuracy:        {class_n}/{total} = {pct(class_n, total):.1f}%")
    print(f"RAG retrieval accuracy:         {rag_n}/{total} = {pct(rag_n, total):.1f}%")
    print(f"Workflow selection accuracy:    {workflow_n}/{total} = {pct(workflow_n, total):.1f}%")
    print(f"Escalation accuracy:            {escalation_n}/{total} = {pct(escalation_n, total):.1f}%")
    print(f"End-to-end pass rate:           {all_n}/{total} = {pct(all_n, total):.1f}%")
    if times:
        print(f"Average response time:          {statistics.mean(times):.2f} seconds")
        print(f"Median response time:           {statistics.median(times):.2f} seconds")
        print(f"Fastest / slowest:              {min(times):.2f}s / {max(times):.2f}s")
    print(f"\nDetailed CSV: {RESULTS_CSV}")
    print("Note: user satisfaction is measured separately with human testers (1-5 rating).")


if __name__ == "__main__":
    run()
