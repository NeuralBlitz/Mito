import json
import pytest
from knowledge import KnowledgeGraph, Entity

def test_graph_save_failure(tmp_path):
    g = KnowledgeGraph()
    g.add_entity(Entity("a", "node", "A"))
    path = tmp_path / "graph.json"
    g.save(str(path))
    before = path.read_bytes()
    g.add_entity(Entity("b", "node", "B", {"bad": object()}))
    with pytest.raises(TypeError):
        g.save(str(path))
    assert path.read_bytes() == before
    assert list(tmp_path.iterdir()) == [path]
