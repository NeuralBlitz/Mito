from unittest.mock import patch
import pytest
from datetime_utils import Timer

def test_timer_restart():
    timer = Timer()
    assert timer.elapsed == 0
    with pytest.raises(RuntimeError):
        timer.stop()
    with patch("datetime_utils.time.perf_counter", side_effect=[0, 2, 5, 6, 8]):
        timer.start()
        assert timer.stop() == 2
        assert timer.stop() == 2
        timer.start()
        assert timer.elapsed == 1
        assert timer.stop() == 3
