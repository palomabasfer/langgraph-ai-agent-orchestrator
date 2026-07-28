from src.agents.state import AgentState
from src.tools.registry import SQLQueryTool, PythonCodeRunnerTool


class AnalystAgent:
    """Specialized Agent executing SQL queries and Python code analysis."""

    def __init__(self):
        self.sql_tool = SQLQueryTool()
        self.python_tool = PythonCodeRunnerTool()

    def execute_step(self, state: AgentState) -> AgentState:
        if state.current_step_idx == 0:
            query = "SELECT region, SUM(sales) FROM revenue_db GROUP BY region;"
            results = self.sql_tool.execute_query(query)
            state.sql_results = results
            state.current_step_idx += 1

        elif state.current_step_idx == 1:
            code = "df.groupby('region')['sales'].sum()"
            output = self.python_tool.run_code(code)
            state.python_outputs.append(output)
            state.current_step_idx += 1
            state.status = "REPORTING"

        return state
