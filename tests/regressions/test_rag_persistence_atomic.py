import json
import pytest
from agents.rag import VectorStore, Document

def test_rag_save_failure(tmp_path):
    path = tmp_path / "nested" / "store.json"
    store = VectorStore()
    store.documents = [Document("valid")]
    store.save(str(path))
    store.documents.append(Document("invalid", {"not_json": object()}))
    with pytest.raises(TypeError):
        store.save(str(path))
    assert json.loads(path.read_text())["documents"][0]["content"] == "valid"
    assert len(json.loads(path.read_text())["documents"]) == 1
    assert list(path.parent.iterdir()) == [path]
