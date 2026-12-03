import pytest
from agents.rag import create_rag

def test_factory_model_and_metadata():
    rag = create_rag(["a"], embedding_model="custom", llm_model="custom-llm")
    assert rag.vector_store.embedding_model == "custom"
    assert rag.llm_model == "custom-llm"
    with pytest.raises(ValueError, match="document count"):
        rag.add_documents(["b", "c"], [{}])
    assert len(rag.vector_store.documents) == 1
