import asyncio
from events import EventBus, Event

def test_async_history(tmp_path):
    bus = EventBus(str(tmp_path))
    bus._max_history = 1
    asyncio.run(bus.emit_async(Event.create("first", {})))
    asyncio.run(bus.emit_async(Event.create("second", {})))
    assert [e.type for e in bus.history] == ["second"]
    assert len(list(tmp_path.glob("events-*.jsonl"))) == 1
    assert len(next(tmp_path.glob("events-*.jsonl")).read_text().splitlines()) == 2
