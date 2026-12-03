import threading
from workflow import Workflow, StepConfig

def test_parallel_context_isolation():
    w = Workflow("isolated")
    wrote = threading.Event()
    def writer(context):
        context["private"] = 42
        wrote.set()
        return 1
    def reader(context):
        assert wrote.wait(2)
        return context.get("private")
    w.add_step(StepConfig("writer", writer))
    w.add_step(StepConfig("reader", reader))
    w.add_step(StepConfig("next", lambda context: (context["writer"], context["reader"], context.get("private")), depends_on=["writer", "reader"]))
    result = w.execute(max_workers=2)
    assert result.step_results["next"].result == (1, None, None)
