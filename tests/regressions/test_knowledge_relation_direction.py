import pytest
from knowledge import KnowledgeGraph, Entity, Relation

def test_self_loop():
    g = KnowledgeGraph()
    g.add_entity(Entity("x", "node", "x"))
    edge = Relation("x", "x", "self")
    g.add_relation(edge)
    for direction in ("in", "out", "both"):
        assert g.get_relations("x", direction) == [edge]
    with pytest.raises(ValueError):
        g.get_relations("x", "bad")
