import pytest
from vectorstores import VectorStore, VectorDocument

def test_vector_validation():
    store = VectorStore(2)
    valid = VectorDocument("valid", "", [1, 0])
    invalid = VectorDocument("bad", "", [float("nan"), 0])
    with pytest.raises(ValueError):
        store.add_batch([valid, invalid])
    assert store.count() == 0
    store.add(valid)
    with pytest.raises(ValueError):
        store.upsert(VectorDocument("wrong", "", [1]))
    with pytest.raises(ValueError):
        store.search([1])
    assert store.count() == 1
