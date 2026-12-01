from pathlib import Path
import tempfile

import streamlit as st

from graph import incident_graph


st.set_page_config(
    page_title="AI Incident Investigator",
    page_icon="🔎",
    layout="wide"
)


SAMPLE_LOGS = {
    "Database Connectivity Failure": "sample_logs/database_incident.log",
    "Authentication Failure": "sample_logs/authentication_incident.log",
    "Performance Degradation": "sample_logs/performance_incident.log",
    "API Failure": "sample_logs/api_incident.log",
    "Deployment Failure": "sample_logs/deployment_incident.log",
}


def format_indicator(indicator):
    return indicator.replace("_", " ").title()


def format_source(source):
    return (
        source
        .replace(".md", "")
        .replace("_", " ")
        .title()
        + " Runbook"
    )


def display_status(status):
    status = status.upper()

    if status in ["UNREACHABLE", "DEGRADED", "FAILED"]:
        return f"🔴 {status}"

    if status in ["HEALTHY", "AVAILABLE", "OPERATIONAL"]:
        return f"🟢 {status}"

    return f"🟡 {status}"


st.title("AI Incident Investigator")

st.caption(
    "Multi-agent incident analysis using log inspection, "
    "RAG, automated diagnostics, and intelligent escalation."
)

st.divider()


# ---------------------------------------------------------
# INCIDENT INPUT
# ---------------------------------------------------------

st.subheader("1. Select Incident")

input_method = st.radio(
    "Choose how you want to investigate an incident:",
    ["Sample incident", "Upload log"],
    horizontal=True
)

log_file = None
selected_incident = None


if input_method == "Sample incident":

    selected_incident = st.selectbox(
        "Incident scenario",
        list(SAMPLE_LOGS.keys())
    )

    log_file = SAMPLE_LOGS[selected_incident]

    with st.expander("View incident log"):
        log_text = Path(log_file).read_text()
        st.code(log_text, language="text")


else:

    uploaded_file = st.file_uploader(
        "Upload an application log",
        type=["log", "txt"]
    )

    if uploaded_file:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".log"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            log_file = temp_file.name


# ---------------------------------------------------------
# RUN INVESTIGATION
# ---------------------------------------------------------

investigate = st.button(
    "Run Investigation",
    type="primary",
    use_container_width=True
)


if investigate:

    if not log_file:
        st.warning("Select or upload an incident log first.")
        st.stop()

    with st.spinner(
        "Agents are investigating the incident..."
    ):
        result = incident_graph.invoke({
            "log_file": log_file
        })


    # -----------------------------------------------------
    # INCIDENT SUMMARY
    # -----------------------------------------------------

    st.divider()
    st.subheader("2. Incident Summary")

    severity = result["severity"].upper()

    if severity == "HIGH":
        st.error(
            f"High severity incident detected: "
            f"{result['incident_type']}"
        )

    elif severity == "MEDIUM":
        st.warning(
            f"Medium severity incident detected: "
            f"{result['incident_type']}"
        )

    else:
        st.info(
            f"Low severity incident detected: "
            f"{result['incident_type']}"
        )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Incident Type",
            result["incident_type"]
        )

    with col2:
        st.metric(
            "Severity",
            severity
        )

    with col3:
        st.metric(
            "Errors",
            result["error_count"]
        )

    with col4:
        st.metric(
            "Warnings",
            result["warning_count"]
        )

    st.write(
        f"**Affected system:** "
        f"{result['affected_system']}"
    )


    # -----------------------------------------------------
    # AGENT PIPELINE
    # -----------------------------------------------------

    st.divider()
    st.subheader("3. Agent Investigation")

    st.caption(
        "Each specialized agent contributes a different "
        "part of the incident investigation."
    )


    # Investigation Agent

    with st.expander(
        "1. Investigation Agent — Log Analysis",
        expanded=True
    ):

        st.write(
            "The Investigation Agent scans the log for "
            "errors, warnings, and known incident patterns."
        )

        st.write("**Detected indicators:**")

        for indicator in result["indicators"]:
            st.write(
                f"• {format_indicator(indicator)}"
            )

        if input_method == "Sample incident":
            with st.expander("View analyzed log"):
                st.code(
                    Path(log_file).read_text(),
                    language="text"
                )


    # Intake Agent

    with st.expander(
        "2. Intake Agent — Classification",
        expanded=True
    ):

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Incident classification**")
            st.write(result["incident_type"])

        with col2:
            st.write("**Affected system**")
            st.write(result["affected_system"])

        st.write("**Severity**")
        st.write(severity)


    # Knowledge Agent

    with st.expander(
        "3. Knowledge Agent — RAG Analysis",
        expanded=True
    ):

        st.write(
            "The Knowledge Agent retrieves relevant "
            "company runbooks from the vector database "
            "and grounds its analysis in those sources."
        )

        st.markdown(result["knowledge_analysis"])

        st.write("**Knowledge sources used:**")

        for source in result["knowledge_sources"]:
            st.write(
                f"• {format_source(source)}"
            )


    # Workflow Agent

    with st.expander(
        "4. Workflow Agent — Automated Diagnostics",
        expanded=True
    ):

        st.write(
            "The Workflow Agent runs diagnostic checks "
            "based on the detected incident type."
        )

        for diagnostic in result[
            "workflow_results"
        ]["diagnostic_results"]:

            st.markdown(
                f"#### {diagnostic['service']}"
            )

            st.write(
                display_status(
                    diagnostic["status"]
                )
            )

            st.write(
                diagnostic["details"]
            )

            extra_details = {
                key: value
                for key, value in diagnostic.items()
                if key not in [
                    "service",
                    "status",
                    "details"
                ]
            }

            if extra_details:
                with st.expander(
                    "Diagnostic details"
                ):
                    st.json(extra_details)


    # -----------------------------------------------------
    # ESCALATION
    # -----------------------------------------------------

    st.divider()
    st.subheader("4. Escalation Decision")

    if "ticket" in result:

        ticket = result["ticket"]

        st.error("ESCALATION REQUIRED")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Incident ID**")
            st.write(ticket["incident_id"])

            st.write("**Incident Type**")
            st.write(ticket["incident_type"])

        with col2:
            st.write("**Severity**")
            st.write(
                ticket["severity"].upper()
            )

            st.write("**Status**")
            st.write(ticket["status"])

        failed_services = [
            diagnostic
            for diagnostic in result[
                "workflow_results"
            ]["diagnostic_results"]
            if diagnostic["status"]
            in [
                "unreachable",
                "degraded",
                "failed"
            ]
        ]

        if failed_services:

            st.write("**Reason for escalation:**")

            for service in failed_services:
                st.write(
                    f"• {service['service']} returned "
                    f"{service['status'].upper()}"
                )

        elif result.get(
            "requires_escalation",
            False
        ):
            st.write(
                "**Reason for escalation:** "
                "Incident severity triggered the "
                "escalation policy."
            )

        st.success(
            "Incident ticket created successfully."
        )

        with st.expander(
            "View technical ticket details"
        ):
            st.json(ticket)

    else:

        st.success(
            "NO ESCALATION REQUIRED"
        )

        st.write(
            "Automated diagnostics did not identify "
            "conditions requiring human intervention."
        )


    # -----------------------------------------------------
    # PIPELINE SUMMARY
    # -----------------------------------------------------

    st.divider()
    st.subheader("5. Investigation Pipeline")

    st.write(
        "✓ Log analyzed  →  "
        "✓ Incident classified  →  "
        "✓ Runbooks retrieved  →  "
        "✓ Diagnostics executed  →  "
        "✓ Escalation evaluated"
    )

    st.caption(
        "The prototype uses specialized agents coordinated "
        "through LangGraph. RAG grounds incident analysis "
        "in internal runbooks while deterministic workflow "
        "rules control automated diagnostics and escalation."
    )