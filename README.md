# AI Incident Investigator

A multi-agent AI prototype for IT incident investigation. It analyzes logs, classifies incidents, retrieves company runbooks with RAG, runs simulated diagnostic workflows, and escalates unresolved incidents into structured tickets.

## Agents
- Investigation Agent: deterministic log analysis and evidence extraction.
- Intake Agent: incident classification, affected system, and severity.
- Knowledge Agent: RAG-grounded diagnosis using OpenAI + Chroma.
- Workflow Agent: simulated system diagnostics selected by incident type.
- Escalation Agent: creates structured incident tickets for human review.

LangGraph orchestrates the agents and routes incidents based on diagnostic evidence.

## Supported scenarios
Database connectivity, authentication, performance degradation, API failure, and deployment failure.

## Setup
1. `python3 -m venv .venv`
2. `source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your OpenAI API key.

## Run from terminal
`python3 main.py sample_logs/database_incident.log`

Try another scenario:
`python3 main.py sample_logs/deployment_incident.log`

## Run dashboard
`streamlit run app.py`

## Run deterministic validation
`python3 tests/test_scenarios.py`

## RAG behavior
The Chroma vector database is generated locally in `chroma_db/`. A knowledge-base hash is stored with it. If a runbook changes, the retriever automatically rebuilds the vector database on the next search.

## Prototype boundaries
The infrastructure checks are intentionally simulated. A production implementation would connect approved monitoring, ticketing, and deployment systems with authentication, authorization, audit logs, and human approval gates.

## MCP
MCP integration is the next integration step for the capstone. The recommended demo is to connect GitHub or Jira through an MCP client/server and use the escalation output to create or enrich an issue. Do not describe the current local JSON ticket writer as MCP.
