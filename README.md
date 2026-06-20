# Claude Capstone Project

Enterprise-grade AI Knowledge Assistant built using **RAG, MCP, Agentic AI, Reliability Patterns, and Multi-Agent Architecture**.

---

# Overview

Claude Capstone Project demonstrates how to evolve a simple Retrieval-Augmented Generation (RAG) system into an enterprise-ready AI platform with:

- Vector Search
- Multi-Agent Workflows
- MCP (Model Context Protocol)
- Parallel Agent Execution
- Reliability Layer
- Structured Logging
- Distributed Tracing
- Retry & Timeout Patterns
- Fallback Mechanisms
- Enterprise Report Generation

---

# Architecture

```text
User
 ↓
Frontend
 ↓
FastAPI Backend
 ↓
Vector Database
 ↓
Research Agent
 ↓
--------------------------------
↓             ↓               ↓
Access      Authentication     Risk
Control         Agent         Agent
Agent
--------------------------------
 ↓
Reviewer Agent
 ↓
Report Writer Agent
 ↓
Final Executive Report
```

---

# Features

## Retrieval-Augmented Generation (RAG)

- PDF document ingestion
- Text chunking
- Embedding generation
- ChromaDB vector storage
- Semantic search

---

## Multi-Agent Architecture

Specialized agents:

- Research Agent
- Access Control Agent
- Authentication Agent
- Risk Agent
- Reviewer Agent
- Report Writer Agent

---

## Parallel Execution

Uses ThreadPoolExecutor for concurrent execution of specialist agents.

```text
Research Agent
      ↓
-------------------------
↓         ↓          ↓
Access   Auth       Risk
-------------------------
      ↓
Reviewer
      ↓
Report Writer
```

---

## MCP Server

Custom Model Context Protocol server exposing enterprise tools.

Available tools:

- search_documents()
- list_documents()
- generate_summary()
- run_security_analysis()

Compatible with:

- Claude Desktop
- MCP Clients

---

## Reliability Layer

Includes:

### Structured Logging

JSONL logs for observability.

### Distributed Tracing

Tracks:

- Start time
- End time
- Duration
- Status

### Retry Mechanism

Automatic retries for transient failures.

### Timeout Handling

Prevents slow operations from blocking workflows.

### Fallback Chain

```text
Primary LLM
      ↓
Failure
      ↓
Retry
      ↓
Fallback Model
      ↓
RAG Response
```

---

# Project Structure

```text
ClaudeCapstoneProject

├── KnowledgeBase
├── agents
│     ├── researcher.py
│     ├── access_control_agent.py
│     ├── authentication_agent.py
│     ├── risk_agent.py
│     ├── reviewer.py
│     ├── report_writer.py
│     ├── orchestrator.py
│     └── state.py
│
├── backend
├── frontend
├── mcp_server
├── mcp_client
├── reliability
├── logs
├── vector_db
├── requirements.txt
└── output.md
```

---

# Technology Stack

### LLM

- Claude Sonnet

### Vector Database

- ChromaDB

### Embeddings

- SentenceTransformers

### Backend

- FastAPI

### Frontend

- Streamlit

### Multi-Agent Framework

- Custom Agent Architecture

### Concurrency

- ThreadPoolExecutor

### MCP

- FastMCP

### Language

- Python

---

# Example Workflow

User Query:

```text
Analyze access control, authentication and privileged access requirements.
```

Pipeline:

```text
Research Agent
 ↓
Parallel Specialists
 ↓
Reviewer Agent
 ↓
Report Writer Agent
 ↓
Executive Security Report
```

---

# Reliability Architecture

```text
Agent
 ↓
Retry
 ↓
Timeout
 ↓
Fallback
 ↓
RAG
 ↓
Response
```

---

# Logging & Tracing

Captures:

- Agent execution
- Duration
- Errors
- Retries
- Traces

Example:

```json
{
  "agent": "Research Agent",
  "duration": 0.373,
  "status": "completed"
}
```

---

# Future Enhancements

- LangGraph Integration
- Memory Layer
- Human-in-the-loop Workflows
- AI Guardrails
- Prompt Security
- Evaluation Framework
- Metrics & Monitoring
- Policy-as-Code
- Multi-LLM Routing
- Observability Dashboard

---

# Learning Areas Covered

- RAG
- MCP
- Agentic AI
- State Management
- Orchestrators
- Parallel Agents
- Reliability Engineering
- Retry Patterns
- Timeouts
- Fallback Chains
- Structured Logging
- Distributed Tracing
- AI Governance
- Prompt Security
- AI Guardrails

---

# Sample Use Cases

### Enterprise Security Review

Analyze ISO 27001 and internal policies.

### Compliance Assistant

Generate audit-ready reports.

### Internal Knowledge Assistant

Search and summarize enterprise documents.

### Multi-Agent Decision Systems

Coordinate specialized AI agents.

---

# Getting Started

Clone the repository:

```bash
git clone https://github.com/MainakNag/ClaudeCapstoneProject.git
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Windows

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python agents/orchestrator.py
```

---

# Author

**Mainak Nag**

---

## Built for Learning Enterprise AI Systems 
````
