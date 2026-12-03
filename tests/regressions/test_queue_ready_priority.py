from msgqueue import MessageQueue, MessagePriority
def test_highest_ready_priority_wins_even_with_delayed_heap_root():
    q = MessageQueue()
    q.enqueue("work", {}, MessagePriority.CRITICAL, delay=100)
    q.enqueue("work", {"rank": "low"}, MessagePriority.LOW)
    q.enqueue("work", {"rank": "high"}, MessagePriority.HIGH)
    ready = q.dequeue("work")
    assert ready is not None
    assert ready.body["rank"] == "high"
    assert q.queue_size("work") == 2
