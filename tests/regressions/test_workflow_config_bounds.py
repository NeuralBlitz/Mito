import pytest
from workflow import Workflow, StepConfig

def test_configuration_bounds():
    for kwargs in ({"retries": -1}, {"retries": True}, {"timeout": float("nan")}, {"retry_delay": -1}):
        with pytest.raises(ValueError):
            StepConfig("test", lambda context: None, **kwargs)
    with pytest.raises(ValueError):
        Workflow("test").execute(max_workers=0)
