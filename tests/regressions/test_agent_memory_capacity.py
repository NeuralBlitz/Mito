import pytest
from agents import AgentMemory

def test_capacity_and_input_ownership():
    m = AgentMemory(0, 1)
    entry = {"content": "example"}
    m.add(entry)
    assert m.short_term == []
    m.add(entry, long_term=True)
    assert "timestamp" not in entry
    m.add({"content": "next"}, long_term=True)
    assert len(m.long_term) == 1
    with pytest.raises(ValueError):
        AgentMemory(-1, 1)
