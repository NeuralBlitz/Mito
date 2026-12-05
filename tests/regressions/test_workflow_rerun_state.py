from workflow import Workflow, StepConfig

def test_workflow_rerun():
    w = Workflow("repeat")
    w.add_step(StepConfig("value", lambda context: context["input"]))
    assert w.execute({"input": 1}).step_results["value"].result == 1
    assert w.execute({"input": 2}).step_results["value"].result == 2
