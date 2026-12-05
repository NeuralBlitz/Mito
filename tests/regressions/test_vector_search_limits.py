from vectorstores import VectorStore, VectorDocument

def test_vector_search_limits():
    store = VectorStore(2)
    for name in ("z", "a", "m"):
        store.add(VectorDocument(name, "", [1, 0]))
    assert store.search([1, 0], -1) == []
    assert store.list_all(-1) == []
    assert [d.id for d, _ in store.search([1, 0], 2)] == ["a", "m"]
