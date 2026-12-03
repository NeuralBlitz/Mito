from unittest.mock import Mock
import numpy as np
from agents.rag import VectorStore, Document

def test_metadata_ownership():
    original = {"nested": {"value": 1}}
    doc = Document("text", original)
    original["nested"]["value"] = 2
    assert doc.metadata["nested"]["value"] == 1
    store = VectorStore()
    store.documents = [doc]
    store.embeddings = np.array([[1., 0.]])
    embedder = Mock()
    embedder.embed.return_value = np.array([1., 0.])
    store._get_embedder = lambda: embedder
    result = store.search("text")[0]
    result["metadata"]["nested"]["value"] = 3
    assert doc.metadata["nested"]["value"] == 1
