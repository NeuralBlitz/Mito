from health import HealthRegistry, HealthStatus

def test_critical_aggregation():
    registry = HealthRegistry()
    registry.register("optional", lambda: {"status": "unhealthy"}, critical=False)
    assert registry.get_status() is HealthStatus.DEGRADED
    assert registry.get_report()["status"] == "degraded"
    registry.register("critical", lambda: {"status": "unhealthy"})
    assert registry.get_status() is HealthStatus.UNHEALTHY
    assert registry.get_report()["summary"]["critical_unhealthy"] == 1
