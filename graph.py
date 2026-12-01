from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agents.investigation_agent import analyze_logs
from agents.intake_agent import classify_incident
from agents.knowledge_agent import knowledge_agent
from agents.workflow_agent import run_workflow
from agents.escalation_agent import create_incident_ticket


class IncidentState(TypedDict, total=False):
    log_file: str
    error_count: int
    warning_count: int
    indicators: list
    log_excerpt: str
    incident_type: str
    affected_system: str
    severity: str
    requires_escalation: bool
    knowledge_analysis: str
    knowledge_sources: list
    workflow_results: dict
    escalation_reason: str
    ticket: dict


def investigation_node(state):
    result = analyze_logs(state["log_file"])
    if result.get("status") == "error":
        raise FileNotFoundError(result["message"])
    return {k: result[k] for k in ("error_count", "warning_count", "indicators", "log_excerpt")}


def intake_node(state):
    return classify_incident(state)


def knowledge_node(state):
    result = knowledge_agent(state)
    return {"knowledge_analysis": result["analysis"], "knowledge_sources": result["sources"]}


def workflow_node(state):
    return {"workflow_results": run_workflow(state)}


def should_escalate(state):
    bad = {"unreachable", "degraded", "failed", "critical"}
    failed = [d for d in state["workflow_results"]["diagnostic_results"] if d.get("status") in bad]
    if failed:
        return "escalate"
    if state.get("requires_escalation"):
        return "escalate"
    return "resolved"


def escalation_node(state):
    bad = {"unreachable", "degraded", "failed", "critical"}
    failed = [d for d in state["workflow_results"]["diagnostic_results"] if d.get("status") in bad]
    if failed:
        reason = "; ".join(f"{d['service']} returned {d['status'].upper()}" for d in failed)
    else:
        reason = "Incident severity or unknown classification triggered escalation policy"
    ticket = create_incident_ticket(state, state["workflow_results"], state.get("knowledge_analysis", ""))
    return {"ticket": ticket, "escalation_reason": reason}


builder = StateGraph(IncidentState)
builder.add_node("investigation", investigation_node)
builder.add_node("intake", intake_node)
builder.add_node("knowledge", knowledge_node)
builder.add_node("workflow", workflow_node)
builder.add_node("escalation", escalation_node)
builder.add_edge(START, "investigation")
builder.add_edge("investigation", "intake")
builder.add_edge("intake", "knowledge")
builder.add_edge("knowledge", "workflow")
builder.add_conditional_edges("workflow", should_escalate, {"escalate": "escalation", "resolved": END})
builder.add_edge("escalation", END)
incident_graph = builder.compile()
