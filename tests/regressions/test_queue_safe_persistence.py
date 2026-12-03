import json
from msgqueue import MessageQueue, MessagePriority
def test_messages_persist_as_json_with_safe_name(tmp_path):
    folder = tmp_path / "safe"
    q = MessageQueue(persist_dir=str(folder))
    msg = q.enqueue("../../escape", {"payload": "ok"}, MessagePriority.HIGH)
    files = list(folder.glob("*.jsonl"))
    assert len(files) == 1
    assert files[0].parent == folder
    entry = json.loads(files[0].read_text().splitlines()[0])
    assert entry["id"] == msg.id
    assert entry["queue"] == "../../escape"
    assert entry["priority"] == MessagePriority.HIGH.value
    assert entry["state"] == "pending"
    assert not list(tmp_path.glob("escape.jsonl"))
