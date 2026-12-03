from events import EventStore, Event

def test_query_limit(tmp_path):
    store = EventStore(str(tmp_path))
    store.append(Event.create("sample", {}))
    assert store.query(limit=0) == []
    assert store.query(limit=-1) == []
    assert len(store.query(limit=1)) == 1
