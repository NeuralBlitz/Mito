import pytest
from resilience import RetryPolicy

def test_retry_policy_bounds():
    for kwargs in ({"max_attempts": 0}, {"max_attempts": True}, {"base_delay": -1}, {"max_delay": float("inf")}):
        with pytest.raises(ValueError):
            RetryPolicy(**kwargs)
    assert RetryPolicy(max_attempts=1).execute(lambda: 42) == 42
