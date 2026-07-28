from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field


@dataclass
class AgentState:
    """Shared state object passed between stateful LangGraph node agents."""

    task_description: str
    plan_steps: List[str] = field(default_factory=list)
    current_step_idx: int = 0
    sql_results: List[Dict[str, Any]] = field(default_factory=list)
    python_outputs: List[str] = field(default_factory=list)
    final_report: str = ""
    status: str = "PENDING"  # PENDING, PLANNING, EXECUTING, REPORTING, COMPLETED, FAILED
