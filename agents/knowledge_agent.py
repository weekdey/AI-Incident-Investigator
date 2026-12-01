from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from rag.retriever import search_runbooks

load_dotenv()
llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)


def knowledge_agent(incident):
    query = (
        f"Incident type: {incident['incident_type']}\n"
        f"Affected system: {incident['affected_system']}\n"
        f"Severity: {incident['severity']}\n"
        f"Indicators: {incident.get('indicators', [])}"
    )
    docs = search_runbooks(query, k=3)
    context = "\n\n".join(d.page_content for d in docs)
    sources = list(dict.fromkeys(d.metadata.get("source", "unknown") for d in docs))
    prompt = f"""You are the Knowledge Agent in an IT incident investigation system.
Use ONLY the supplied company runbooks. Do not invent procedures.

INCIDENT\n{query}

RUNBOOK CONTEXT\n{context}

Return a concise analysis with these headings:
Likely root cause
Evidence
Recommended diagnostic actions
Escalation guidance
"""
    response = llm.invoke(prompt)
    return {"analysis": response.content, "sources": sources}
