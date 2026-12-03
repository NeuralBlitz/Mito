from events import EventBus

def test_history_limit():
    bus = EventBus()
    bus.emit_simple("sample")
    assert bus.get_history(limit=0) == []
    assert bus.get_history(limit=-1) == []
    assert len(bus.get_history(limit=1)) == 1
