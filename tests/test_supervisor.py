from src.agent.supervisor_router import SupervisorRouter
from src.memory.state_checkpointer import StateCheckpointer

def test_router():
    router = SupervisorRouter()
    next_node = router.route_task({"intent": "execute code"})
    assert next_node == "code_interpreter_agent"

def test_checkpointer():
    cp = StateCheckpointer()
    cp.checkpoint({"step": 1})
    assert cp.get_last_checkpoint()["step"] == 1
