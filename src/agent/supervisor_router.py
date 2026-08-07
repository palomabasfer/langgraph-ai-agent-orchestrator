from typing import Dict, Any

class SupervisorRouter:
    def route_task(self, state: Dict[str, Any]) -> str:
        intent = state.get("intent", "search")
        if "code" in intent:
            return "code_interpreter_agent"
        elif "math" in intent:
            return "calculator_agent"
        return "search_agent"
