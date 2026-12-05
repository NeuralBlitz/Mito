import pytest
from resilience import CircuitBreakerConfig

def test_circuit_configuration():
    for kwargs in ({"failure_threshold": 0}, {"success_threshold": True}, {"recovery_timeout": -1}, {"monitor_window": float("inf")}):
        with pytest.raises(ValueError):
            CircuitBreakerConfig(**kwargs)
    assert CircuitBreakerConfig(recovery_timeout=0).recovery_timeout == 0
