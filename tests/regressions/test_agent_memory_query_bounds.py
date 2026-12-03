from agents import AgentMemory
from unittest.mock import patch

def test_memory_limits_and_chronology():
    m = AgentMemory()
    with patch("agents.time.time", side_effect=[1, 2]):
        m.add({"content": "early"}, long_term=True)
        m.add({"content": "late"})
    assert m.recall("", 0) == []
    assert m.get_recent(0) == []
    assert m.get_recent(1)[0]["content"] == "late"
