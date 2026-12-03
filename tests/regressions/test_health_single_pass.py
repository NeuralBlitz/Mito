from health import HealthRegistry
def test_report_runs_each_health_probe_once():
    calls = []
    reg = HealthRegistry()
    def check():
        calls.append(1)
        return {"status": "healthy" if len(calls) == 1 else "unhealthy"}
    reg.register("once", check)
    report = reg.get_report()
    assert calls == [1]
    assert report["status"] == "healthy"
    assert report["summary"]["healthy"] == 1
