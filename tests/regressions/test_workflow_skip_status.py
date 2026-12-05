from workflow import Workflow, StepConfig, StepStatus

def test_skipped_serial_and_parallel():
    for parallel in (False, True):
        w = Workflow("skip")
        def never(context):
            raise AssertionError("must not run")
        w.add_step(StepConfig("skip", never, condition=lambda ctx: False))
        if parallel:
            w.add_step(StepConfig("other", lambda context: 42))
        result = w.execute()
        assert result.step_results["skip"].status is StepStatus.SKIPPED
        assert result.step_results["skip"].attempts == 0
