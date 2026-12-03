import json
import pytest
from vectorstores import VectorStore, VectorDocument

def test_load_is_transactional(tmp_path):
    store = VectorStore(2)
    store.add(VectorDocument("existing", "", [0, 1]))
    path = tmp_path / "vectors.json"
    path.write_text(json.dumps([{"id": "good", "content": "", "embedding": [1, 0]}, {"id": "bad", "content": "", "embedding": [1]}]))
    with pytest.raises(ValueError):
        store.load(str(path))
    assert list(store.documents) == ["existing"]
