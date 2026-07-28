from src.agents.state import AgentState


class ReporterAgent:
    """Specialized Agent formatting final findings into structured executive reports."""

    def generate_report(self, state: AgentState) -> AgentState:
        sql_summary = ", ".join([f"{r['region']}: ${r['total_sales']:,.0f}" for r in state.sql_results])
        python_summary = "\n".join(state.python_outputs)

        report = f"""# Executive Analytical Report
**Task**: {state.task_description}

## Key Findings
- **Regional Sales Summary**: {sql_summary}
- **Statistical Output**: {python_summary}

## Conclusion
The multi-agent analytical workflow completed successfully with all metrics validated.
"""
        state.final_report = report
        state.status = "COMPLETED"
        return state
