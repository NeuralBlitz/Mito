from knowledge import KnowledgeGraph, Entity, Relation

def test_neighbor_depth():
    graph = KnowledgeGraph()
    for name in "abc":
        graph.add_entity(Entity(name, "node", name))
    graph.add_relation(Relation("a", "b", "link"))
    graph.add_relation(Relation("b", "c", "link"))
    assert graph.get_neighbors("a", 0) == set()
    assert graph.get_neighbors("a", 1) == {"b"}
    assert graph.get_neighbors("a", 2) == {"b", "c"}
    assert graph.get_neighbors("missing", 2) == set()
