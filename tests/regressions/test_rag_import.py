def test_rag_import():
    from agents.rag import VectorStore, RAG
    assert VectorStore is not None
    assert RAG is not None
