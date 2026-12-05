from workflow import WorkflowStep, StepConfig, StepStatus

def test_retry_state():
    states = []
    def work(context):
        states.append(step.status)
        if len(states) == 1:
            raise RuntimeError("temporary")
        return 42
    step = WorkflowStep(StepConfig("step", work, retries=1, retry_delay=0))
    assert step.execute({}) == 42
    assert states == [StepStatus.RUNNING, StepStatus.RUNNING]
    assert step.error == ""
    assert step.status is StepStatus.SUCCESS
    assert step.attempts == 2
