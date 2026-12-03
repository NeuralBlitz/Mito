import math
import pytest
from scheduler import TaskScheduler
@pytest.mark.parametrize("seconds", [0, -1, float("nan"), float("inf"), -float("inf")])
def test_invalid_interval_is_rejected(seconds):
    with pytest.raises(ValueError, match="positive and finite"):
        TaskScheduler().schedule_interval("never", lambda: None, seconds)
def test_positive_interval_schedules():
    assert TaskScheduler().schedule_interval("ok", lambda: None, 0.5).interval_seconds == 0.5
