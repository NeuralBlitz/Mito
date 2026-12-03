import numpy as np
from unittest.mock import Mock
from agents.rag import VectorStore, Document

def test_zero_and_large_embeddings():
    store = VectorStore()
    store.documents = [Document("zero"), Document("large")]
    store.embeddings = np.array([[0., 0.], [1e300, 1e300]])
    embedder = Mock()
    embedder.embed.return_value = np.array([1e300, 1e300])
    store._get_embedder = lambda: embedder
    results = store.search("query")
    assert len(results) == 1
    assert results[0]["content"] == "large"
    assert abs(results[0]["score"] - 1) < 1e-12
    embedder.embed.return_value = np.zeros(2)
    assert store.search("zero") == []
