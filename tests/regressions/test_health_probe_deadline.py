from concurrent.futures import ThreadPoolExecutor
from threading import Event
from health import HealthCheck, HealthStatus

def test_probe_deadline():
    release = Event()
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(HealthCheck("slow", lambda: release.wait(10), timeout=0.05).run)
        try:
            result = future.result(timeout=2)
            assert result.status is HealthStatus.UNHEALTHY
            assert result.message
        finally:
            release.set()
