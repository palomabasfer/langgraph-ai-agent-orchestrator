from src.agents.state import AgentState


class PlannerAgent:
    """Specialized Agent responsible for decomposing tasks into execution graphs."""

    def plan(self, state: AgentState) -> AgentState:
        state.status = "PLANNING"
        # Task decomposition logic
        state.plan_steps = [
            "Execute SQL analytics query for regional revenue data",
            "Perform statistical analysis and total sum calculation in Python",
            "Compile executive Markdown report with findings"
        ]
        state.current_step_idx = 0
        state.status = "EXECUTING"
        return state
