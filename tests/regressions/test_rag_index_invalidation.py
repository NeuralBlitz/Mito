from unittest.mock import Mock
import numpy as np
from agents.rag import VectorStore, Document

def test_index_invalidation():
    store = VectorStore()
    embedder = Mock()
    embedder.embed.return_value = np.array([0., 1.])
    embedder.embed_batch.side_effect = [np.array([[1., 0.]]), np.array([[1., 0.], [0., 1.]])]
    store._get_embedder = lambda: embedder
    store.add_document(Document("first"))
    store.build_index()
    store.add_document(Document("second"))
    assert store.search("second", top_k=1)[0]["content"] == "second"
