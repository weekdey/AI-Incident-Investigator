import json
import uuid
from datetime import datetime
from pathlib import Path

INCIDENT_DIRECTORY = Path("incidents")


def create_incident_ticket(incident, workflow_results, knowledge_analysis=""):
    INCIDENT_DIRECTORY.mkdir(exist_ok=True)
    incident_id = f"INC-{uuid.uuid4().hex[:6].upper()}"
    ticket = {
        "incident_id": incident_id,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "incident_type": incident["incident_type"],
        "affected_system": incident["affected_system"],
        "severity": incident["severity"],
        "status": "Open",
        "diagnostics": workflow_results.get("diagnostic_results", []),
        "knowledge_analysis": knowledge_analysis,
    }
    path = INCIDENT_DIRECTORY / f"{incident_id}.json"
    path.write_text(json.dumps(ticket, indent=2), encoding="utf-8")
    return ticket
