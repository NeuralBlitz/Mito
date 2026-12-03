import threading
from resilience import Timeout

def test_timeout_returns_before_worker_finishes():
    release = threading.Event()
    finished = threading.Event()
    errors = []
    def caller():
        try:
            Timeout(0.05).call(release.wait)
        except TimeoutError:
            errors.append(True)
        finally:
            finished.set()
    thread = threading.Thread(target=caller, daemon=True)
    thread.start()
    try:
        assert finished.wait(2)
        assert errors == [True]
    finally:
        release.set()
        thread.join(2)
