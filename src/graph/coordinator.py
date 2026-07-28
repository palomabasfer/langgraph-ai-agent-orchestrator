from src.agents.state import AgentState
from src.agents.planner import PlannerAgent
from src.agents.analyst import AnalystAgent
from src.agents.reporter import ReporterAgent


class MultiAgentGraphCoordinator:
    """Stateful Graph Coordinator routing state between specialized sub-agents."""

    def __init__(self):
        self.planner = PlannerAgent()
        self.analyst = AnalystAgent()
        self.reporter = ReporterAgent()

    def run_workflow(self, task_description: str) -> AgentState:
        state = AgentState(task_description=task_description)

        # Step 1: Planning
        state = self.planner.plan(state)

        # Step 2: Analytical Execution Loop
        while state.status == "EXECUTING" and state.current_step_idx < len(state.plan_steps):
            state = self.analyst.execute_step(state)

        # Step 3: Reporting
        if state.status == "REPORTING":
            state = self.reporter.generate_report(state)

        return state
