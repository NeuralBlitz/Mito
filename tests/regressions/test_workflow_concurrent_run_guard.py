from concurrent.futures import ThreadPoolExecutor
from threading import Event
import pytest
from workflow import Workflow, StepConfig

def test_single_active_execution():
    entered = Event()
    release = Event()
    w = Workflow("single-active")
    def step(context):
        entered.set()
        assert release.wait(5)
        return context["value"]
    w.add_step(StepConfig("step", step))
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(w.execute, {"value": 1})
        try:
            assert entered.wait(2)
            with pytest.raises(RuntimeError, match="already executing"):
                w.execute({"value": 2})
        finally:
            release.set()
        assert future.result(timeout=2).step_results["step"].result == 1
    assert w.execute({"value": 3}).step_results["step"].result == 3
