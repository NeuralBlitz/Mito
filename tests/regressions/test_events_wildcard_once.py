import asyncio
from events import EventBus, Event

def test_wildcard_once():
    bus = EventBus()
    calls = []
    bus.subscribe(["sample", "*"], lambda e: calls.append(e.type))
    bus.emit_simple("sample")
    asyncio.run(bus.emit_async(Event.create("sample", {})))
    assert calls == ["sample", "sample"]
