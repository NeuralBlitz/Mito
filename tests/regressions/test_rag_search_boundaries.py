from unittest.mock import Mock
from agents.rag import VectorStore, Document

def test_empty_search():
    store = VectorStore()
    store._get_embedder = Mock(side_effect=AssertionError("model must not load"))
    assert store.search("empty") == []
    store.add_document(Document("x"))
    assert store.search("x", top_k=0) == []
    assert store.search("x", top_k=-1) == []
