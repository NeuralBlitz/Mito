from unittest.mock import Mock
from agents.rag import RAG

def test_source_snapshot():
    rag = RAG()
    docs = [{"content": "first"}, {"content": "second"}]
    rag.retrieve = Mock(return_value=docs)
    rag.generate = Mock(return_value="answer")
    result = rag.query("question")
    rag.retrieve.assert_called_once_with("question")
    rag.generate.assert_called_once_with("question", context="first\n\nsecond")
    assert result["sources"] == docs
