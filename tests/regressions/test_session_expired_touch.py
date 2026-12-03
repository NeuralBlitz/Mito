import time
from sessions import SessionManager
def test_touch_never_resurrects_expired_session(tmp_path):
    mgr = SessionManager(persist_file=str(tmp_path / "sessions.json"))
    session = mgr.create(user_id="alice")
    session.expires_at = time.time() - 1
    assert mgr.touch(session.id, ttl=3600) is False
    assert mgr.get(session.id) is None
    assert mgr.count() == 0
