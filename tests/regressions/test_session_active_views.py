import time
from sessions import SessionManager
def test_count_and_get_all_ignore_expired_sessions(tmp_path):
    manager = SessionManager(persist_file=str(tmp_path / "sessions.json"))
    a = manager.create(user_id="active")
    b = manager.create(user_id="expired")
    b.expires_at = time.time() - 1
    assert manager.count() == 1
    assert [session.id for session in manager.get_all()] == [a.id]
    assert manager.cleanup() == 1
