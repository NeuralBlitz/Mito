"""Core unit-suite bootstrap checks run independently of ML model downloads."""
from health import HealthRegistry, HealthStatus
from scheduler import TaskScheduler
from sessions import SessionManager


def test_core_modules_load_without_ml_models(tmp_path):
    health = HealthRegistry()
    health.register("smoke", lambda: {"status": "healthy"})
    assert health.get_status() == HealthStatus.HEALTHY
    scheduler = TaskScheduler()
    assert scheduler.get_tasks() == []
    sessions = SessionManager(persist_file=str(tmp_path / "sessions.json"))
    assert sessions.count() == 0
