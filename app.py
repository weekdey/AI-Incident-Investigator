from pathlib import Path
import tempfile
import streamlit as st
from graph import incident_graph

st.set_page_config(page_title="AI Incident Investigator", page_icon="🔎", layout="wide")
st.title("AI Incident Investigator")
st.caption("Multi-agent incident analysis with log inspection, RAG, automated diagnostics, and escalation.")

sample_dir = Path("sample_logs")
samples = sorted(p.name for p in sample_dir.glob("*.log"))
mode = st.radio("Incident source", ["Sample incident", "Upload log"], horizontal=True)
log_path = None

if mode == "Sample incident":
    selected = st.selectbox("Choose an incident", samples)
    if selected:
        log_path = str(sample_dir / selected)
else:
    uploaded = st.file_uploader("Upload a .log or .txt file", type=["log", "txt"])
    if uploaded:
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".log")
        temp.write(uploaded.getvalue())
        temp.close()
        log_path = temp.name

if st.button("Investigate incident", type="primary", disabled=not log_path):
    with st.spinner("Agents are investigating the incident..."):
        try:
            result = incident_graph.invoke({"log_file": log_path})
            st.session_state["result"] = result
        except Exception as exc:
            st.error(f"Investigation failed: {exc}")

result = st.session_state.get("result")
if result:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Incident", result["incident_type"])
    c2.metric("Severity", result["severity"].upper())
    c3.metric("Errors", result["error_count"])
    c4.metric("Warnings", result["warning_count"])

    st.subheader("Agent investigation")
    with st.expander("1. Investigation Agent", expanded=True):
        st.write("Indicators:", result["indicators"])
        st.code(result["log_excerpt"])
    with st.expander("2. Intake Agent", expanded=True):
        st.write({"affected_system": result["affected_system"], "severity": result["severity"]})
    with st.expander("3. Knowledge Agent + RAG", expanded=True):
        st.markdown(result["knowledge_analysis"])
        st.write("Runbook sources:", result["knowledge_sources"])
    with st.expander("4. Workflow Agent", expanded=True):
        for d in result["workflow_results"]["diagnostic_results"]:
            st.write(f"**{d['service']}** — {d['status'].upper()}")
            st.write(d["details"])
    with st.expander("5. Escalation Agent", expanded=True):
        if "ticket" in result:
            st.error("ESCALATE")
            st.write(result["escalation_reason"])
            st.json(result["ticket"])
        else:
            st.success("NO ESCALATION REQUIRED")
