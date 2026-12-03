import asyncio
from plugins import EventBus

def test_hook_priority():
    bus = EventBus()
    bus.subscribe("event", lambda: "low", priority=1)
    bus.subscribe("event", lambda: "high", priority=5)
    assert asyncio.run(bus.publish("event")) == ["high", "low"]
