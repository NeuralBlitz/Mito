import json
import os
import pytest
from sessions import SessionManager
def test_session_state_is_loadable_after_atomic_save(tmp_path):
    path = tmp_path / "private" / "sessions.json"
    mgr = SessionManager(persist_file=str(path))
    session = mgr.create(user_id="alice")
    assert json.loads(path.read_text())[session.id]["user_id"] == "alice"
    if os.name == "posix":
        assert path.stat().st_mode & 0o077 == 0
    assert SessionManager(persist_file=str(path)).get(session.id) is not None
def test_failed_replace_preserves_existing_session_file(tmp_path, monkeypatch):
    path = tmp_path / "sessions.json"
    mgr = SessionManager(persist_file=str(path))
    mgr.create(user_id="first")
    original = path.read_bytes()
    def fail(*args):
        raise OSError("simulated I/O failure")
    monkeypatch.setattr("sessions.os.replace", fail)
    with pytest.raises(OSError, match="simulated"):
        mgr.create(user_id="second")
    assert path.read_bytes() == original
    assert not list(tmp_path.glob(".sessions.json.*"))
