# Multi-Agent AI Assistant Orchestrator with Stateful Workflows

![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Tools%20%26%20Agents-green.svg)
![State Machine](https://img.shields.io/badge/Architecture-Stateful%20Graph-purple.svg)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen.svg)

## 📌 Problem Overview
Complex data science workflows (e.g. data querying, statistical analysis, and executive report synthesis) require multi-step reasoning and dynamic tool execution. This repository implements an autonomous **Multi-Agent Orchestrator (LangGraph state machine architecture)** coordinating specialized sub-agents (**Planner**, **Analyst**, **Reporter**) to solve complex analytical objectives end-to-end.

---

## 🛠️ Key Technologies
- **GenAI Agent Engineering**: LangGraph state machine routing, typed state object updates (`AgentState`).
- **Tool Integration**: SQL query runner, Python code sandbox execution tool.
- **Agent Roles**:
  - 🧠 **Planner Agent**: Task decomposition and step-by-step routing plan generation.
  - 📊 **Analyst Agent**: SQL execution and statistical Python data analysis.
  - 📝 **Reporter Agent**: Executive Markdown report synthesis.
- **Quality Assurance**: Automated `pytest` unit test suite validating graph transitions and tool output parsing.

---

## 📐 Stateful Multi-Agent Architecture

```text
+------------------------+     +-------------------------------+     +---------------------------+
| User Task Objective    | --> | 🧠 Planner Agent              | --> | 📊 Analyst Agent          |
| ("Analyze Q1 Revenue") |     | (State: PLANNING -> STEPS)    |     | (SQL & Python Tool Calls) |
+------------------------+     +-------------------------------+     +---------------------------+
                                                                                   |
                                                                                   v
+------------------------+     +-------------------------------+     +---------------------------+
| Final Report Output    | <-- | 📝 Reporter Agent             | <-- | Graph Coordinator State   |
| (Markdown Document)    |     | (Markdown Report Synthesis)   |     | (State: REPORTING)        |
+------------------------+     +-------------------------------+     +---------------------------+
```

---

## 🚀 Quickstart Guide

### 1. Clone & Install
```bash
git clone https://github.com/palomabasfer/langgraph-ai-agent-orchestrator.git
cd langgraph-ai-agent-orchestrator
pip install -r requirements.txt
pip install -e .
```

### 2. Run Tests
```bash
pytest
```

---

## 👤 Author
**Paloma Bas Fernández** — Double Degree in Mathematics & Computer Engineering (University of Seville)  
[GitHub Profile](https://github.com/palomabasfer)
