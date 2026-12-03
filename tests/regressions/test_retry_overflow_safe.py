from unittest.mock import patch
from resilience import RetryPolicy

def test_long_retry_sequence():
    count = 0
    def work():
        nonlocal count
        count += 1
        if count < 1100:
            raise RuntimeError("retry")
        return "ok"
    with patch("resilience.time.sleep") as sleep, patch("resilience.logger.warning"):
        assert RetryPolicy(max_attempts=1100, base_delay=1.0, max_delay=3.0, jitter=False).execute(work) == "ok"
        assert sleep.call_count == 1099
        assert [call.args[0] for call in sleep.call_args_list[:4]] == [1.0, 2.0, 3.0, 3.0]
