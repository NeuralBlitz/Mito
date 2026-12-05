from concurrent.futures import ThreadPoolExecutor
from threading import Event
import pytest
from resilience import CircuitBreaker, CircuitBreakerConfig, CircuitState

def fail():
    raise ValueError("failed")

def test_half_open_single_probe():
    cb = CircuitBreaker("test", CircuitBreakerConfig(failure_threshold=1, recovery_timeout=0, success_threshold=1))
    with pytest.raises(ValueError):
        cb.call(fail)
    entered, release = Event(), Event()
    def probe():
        entered.set()
        assert release.wait(5)
        return "ok"
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(cb.call, probe)
        try:
            assert entered.wait(2)
            with pytest.raises(RuntimeError, match="probe already active"):
                cb.call(lambda: None)
        finally:
            release.set()
        assert future.result(timeout=2) == "ok"
    assert cb.state is CircuitState.CLOSED

def test_stale_completion_does_not_change_recovery():
    cb = CircuitBreaker("test", CircuitBreakerConfig(failure_threshold=1, recovery_timeout=0, success_threshold=1))
    entered, release = Event(), Event()
    def old_call():
        entered.set()
        assert release.wait(5)
        return "old"
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(cb.call, old_call)
        try:
            assert entered.wait(2)
            with pytest.raises(ValueError):
                cb.call(fail)
            assert cb.state is CircuitState.OPEN
        finally:
            release.set()
        assert future.result(timeout=2) == "old"
    assert cb.state is CircuitState.OPEN
    assert cb.failure_count == 1
