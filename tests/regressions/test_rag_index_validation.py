from unittest.mock import Mock
import numpy as np
import pytest
from agents.rag import VectorStore, Document

def test_invalid_batch():
    store = VectorStore()
    store.documents = [Document("one"), Document("two")]
    embedder = Mock()
    embedder.embed_batch.return_value = np.array([[1., 2.]])
    store._get_embedder = lambda: embedder
    with pytest.raises(ValueError, match="batch shape"):
        store.build_index()
    assert store.embeddings is None
    assert all(doc.embedding is None for doc in store.documents)
