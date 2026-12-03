from health import HealthCheck, HealthStatus

def test_false_probe():
    assert HealthCheck("bad", lambda: False).run().status is HealthStatus.UNHEALTHY
    assert HealthCheck("good", lambda: True).run().status is HealthStatus.HEALTHY
