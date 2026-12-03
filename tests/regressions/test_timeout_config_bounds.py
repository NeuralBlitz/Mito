import pytest
from resilience import Timeout

def test_timeout_configuration():
    for value in (-1, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            Timeout(value)
    assert Timeout(1).call(lambda: 42) == 42
