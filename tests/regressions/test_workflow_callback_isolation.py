from workflow import Workflow, StepConfig, WorkflowStatus, StepStatus

def test_observer_exception_isolated():
    for parallel in (False, True):
        w = Workflow("observer")
        w.add_step(StepConfig("step", lambda context: 42))
        if parallel:
            w.add_step(StepConfig("other", lambda context: 7))
        def observer(name, result):
            raise RuntimeError("observer failed")
        result = w.execute(on_step=observer)
        assert result.status is WorkflowStatus.SUCCESS
        assert result.step_results["step"].status is StepStatus.SUCCESS
