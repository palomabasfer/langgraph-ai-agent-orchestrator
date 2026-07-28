import pytest
from src.agents.state import AgentState
from src.tools.registry import SQLQueryTool, PythonCodeRunnerTool
from src.agents.planner import PlannerAgent
from src.agents.analyst import AnalystAgent
from src.agents.reporter import ReporterAgent
from src.graph.coordinator import MultiAgentGraphCoordinator


def test_tool_registry():
    sql_tool = SQLQueryTool()
    rows = sql_tool.execute_query("SELECT * FROM sales;")
    assert len(rows) > 0
    assert "total_sales" in rows[0]

    py_tool = PythonCodeRunnerTool()
    output = py_tool.run_code("print('test')")
    assert "Calculated mean" in output


def test_planner_agent():
    planner = PlannerAgent()
    state = AgentState(task_description="Analyze Q1 regional revenue")
    state = planner.plan(state)
    assert len(state.plan_steps) == 3
    assert state.status == "EXECUTING"


def test_full_multi_agent_workflow():
    coordinator = MultiAgentGraphCoordinator()
    task = "Analyze regional revenue distribution and generate summary"
    final_state = coordinator.run_workflow(task)

    assert final_state.status == "COMPLETED"
    assert len(final_state.sql_results) > 0
    assert len(final_state.python_outputs) > 0
    assert "# Executive Analytical Report" in final_state.final_report
