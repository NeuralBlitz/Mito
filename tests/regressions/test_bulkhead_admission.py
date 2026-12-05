import threading
import pytest
from resilience import Bulkhead

def test_bulkhead_rejects_without_blocking():
    bulkhead = Bulkhead("test", max_concurrent=1)
    assert bulkhead.semaphore.acquire(blocking=False)
    finished = threading.Event()
    errors = []
    def caller():
        try:
            bulkhead.call(lambda: None)
        except Exception as exc:
            errors.append(str(exc))
        finally:
            finished.set()
    thread = threading.Thread(target=caller, daemon=True)
    thread.start()
    try:
        assert finished.wait(2)
        assert errors and "full" in errors[0]
        assert bulkhead.get_stats()["rejected"] == 1
    finally:
        bulkhead.semaphore.release()
        thread.join(2)

def test_bulkhead_configuration():
    for kwargs in ({"max_concurrent": 0}, {"max_concurrent": True}, {"max_wait": -1}, {"max_wait": float("nan")}):
        with pytest.raises(ValueError):
            Bulkhead("test", **kwargs)
