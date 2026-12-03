import pytest
from health import HealthCheck

def test_probe_config():
    for value in (0, -1, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            HealthCheck("x", lambda: True, timeout=value)
    with pytest.raises(TypeError):
        HealthCheck("x", None)
