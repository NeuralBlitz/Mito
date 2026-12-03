import pytest
from workflow import WorkflowStep, StepConfig, StepStatus

def test_condition_error_state():
    def broken(context):
        raise ValueError("condition broken")
    step = WorkflowStep(StepConfig("step", lambda context: None, condition=broken))
    with pytest.raises(ValueError, match="condition broken"):
        step.execute({})
    assert step.status is StepStatus.FAILED
    assert step.error == "condition broken"
    assert step.attempts == 0
