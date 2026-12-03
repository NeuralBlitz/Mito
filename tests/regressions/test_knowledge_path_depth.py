from knowledge import KnowledgeGraph, Entity, Relation

def test_path_edge_depth():
    g = KnowledgeGraph()
    for n in "ab":
        g.add_entity(Entity(n, "node", n))
    g.add_relation(Relation("a", "b", "link"))
    assert g.find_path("a", "b", 1) == [["a", "b"]]
    assert g.find_path("a", "b", 0) == []
    assert g.find_path("missing", "missing") == []
    assert g.find_path("a", "a", 0) == [["a"]]
