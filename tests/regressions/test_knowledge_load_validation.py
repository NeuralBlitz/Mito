import json
import pytest
from knowledge import KnowledgeGraph, Entity

def test_graph_load_transaction(tmp_path):
    g = KnowledgeGraph()
    g.add_entity(Entity("old", "node", "Old"))
    path = tmp_path / "graph.json"
    data = {"entities":{"a":{"id":"a","type":"node","name":"A"}},"relations":[{"source":"a","target":"missing","type":"link"}]}
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError):
        g.load(str(path))
    assert list(g.entities) == ["old"]
    data["relations"] = []
    path.write_text(json.dumps(data))
    g.load(str(path))
    assert list(g.entities) == ["a"]
