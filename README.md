# AI Incident Investigator

A multi-agent AI prototype for IT incident investigation using log analysis, Retrieval-Augmented Generation (RAG), automated diagnostic workflows, and structured escalation.

The system analyzes IT incident logs, classifies the incident, retrieves relevant troubleshooting runbooks, performs simulated diagnostic checks, and determines whether the incident should be escalated for human review.

## Overview

IT incident investigation often requires support staff to manually review logs, identify the type and severity of an issue, search documentation, perform diagnostic checks, and determine whether escalation is necessary.

The AI Incident Investigator demonstrates how a multi-agent AI system can coordinate these tasks through a structured workflow.

The prototype supports five incident categories:

- Database Connectivity Failure
- Authentication Failure
- Performance Degradation
- API Failure
- Deployment Failure

## Multi-Agent Architecture

The system uses five specialized agents coordinated through LangGraph.

### Investigation Agent

Analyzes incident logs and identifies:

- Errors
- Warnings
- Incident indicators
- Relevant log evidence

### Intake Agent

Uses the investigation results to determine:

- Incident type
- Affected system
- Severity

### Knowledge Agent

Uses Retrieval-Augmented Generation (RAG) to retrieve relevant troubleshooting information from internal Markdown runbooks.

The Knowledge Agent provides:

- Likely root cause
- Supporting evidence
- Recommended diagnostic actions
- Escalation guidance

### Workflow Agent

Selects simulated diagnostic checks based on the incident type.

Examples include:

- Database connectivity checks
- Authentication service checks
- API service checks
- Application resource checks
- Deployment pipeline checks

### Escalation Agent

Determines when human intervention is required and generates a structured incident ticket containing:

- Incident ID
- Incident type
- Affected system
- Severity
- Diagnostic results
- Knowledge analysis
- Incident status

## Workflow

The investigation follows this general process:

Incident Log  
↓  
Investigation Agent  
↓  
Intake Agent  
↓  
Knowledge Agent + RAG  
↓  
Workflow Agent  
↓  
Escalation Decision  
↓  
Escalation Agent, if required

LangGraph manages the workflow and passes information between agents through shared incident state.

## Retrieval-Augmented Generation

The project uses RAG to ground troubleshooting recommendations in internal IT documentation.

The RAG pipeline follows this process:

Runbooks  
↓  
Document chunks  
↓  
OpenAI embeddings  
↓  
Chroma vector database  
↓  
Relevant runbook retrieval  
↓  
Knowledge Agent

The knowledge base contains Markdown runbooks for the five supported incident categories.

Chroma stores vector embeddings locally. When an incident is investigated, the system retrieves the most relevant runbook content and provides it to the Knowledge Agent as context.

This helps ground the generated troubleshooting recommendations in the supplied documentation rather than relying only on the language model's general knowledge.

## Technologies

- Python
- LangGraph
- LangChain
- OpenAI API
- OpenAI Embeddings
- Chroma
- Streamlit
- JSON
- GitHub MCP

## User Interface

The prototype includes a Streamlit dashboard that allows users to:

- Select a sample incident
- Upload an incident log
- Run an investigation
- View incident type and severity
- Review detected indicators
- View RAG-grounded troubleshooting recommendations
- Review retrieved runbook sources
- View automated diagnostic results
- Review escalation decisions
- View generated incident-ticket information

## Installation

Clone the repository:

```bash
git clone https://github.com/weekdey/AI-Incident-Investigator.git
cd AI-Incident-Investigator
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

Use `.env.example` as a reference.

Add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Do not commit the `.env` file or API keys to GitHub.

## Running the Application

To start the Streamlit dashboard:

```bash
python3 -m streamlit run app.py
```

Streamlit will provide a local address, typically:

```text
http://localhost:8501
```

## Running a Basic Scenario Test

From the project root with the virtual environment activated:

```bash
python3 tests/test_scenarios.py
```

This runs the basic scenario validation for the supported incident categories.

## Full Validation

The full validation suite contains 20 controlled incident scenarios across five incident categories.

Run:

```bash
python3 -m validation.run_validation
```

The validation evaluates:

- Incident classification accuracy
- RAG retrieval accuracy
- Workflow selection accuracy
- Escalation accuracy
- End-to-end investigation success
- Response time

Results are saved to:

```text
validation/validation_results.csv
```

## Validation Results

The system was evaluated using 20 controlled incident scenarios.

Results from the final validation
