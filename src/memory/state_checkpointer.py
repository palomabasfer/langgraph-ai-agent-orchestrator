from typing import Dict, Any

class StateCheckpointer:
    def __init__(self):
        self._history = []

    def checkpoint(self, state: Dict[str, Any]) -> None:
        self._history.append(state)

    def get_last_checkpoint(self) -> Dict[str, Any]:
        return self._history[-1] if self._history else {}
