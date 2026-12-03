from unittest.mock import patch
from resilience import RetryPolicy

def test_fixed_backoff_cap():
    attempts = iter([False, True])
    def work():
        if not next(attempts):
            raise RuntimeError("retry")
        return 42
    with patch("resilience.time.sleep") as sleep:
        assert RetryPolicy(max_attempts=2, base_delay=10, max_delay=2, exponential=False, jitter=False).execute(work) == 42
        sleep.assert_called_once_with(2)
