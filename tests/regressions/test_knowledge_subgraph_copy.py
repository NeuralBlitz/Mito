from knowledge import KnowledgeGraph, Entity, Relation

def test_subgraph_independence():
    g = KnowledgeGraph()
    g.add_entity(Entity("a", "node", "A", {"nested": [1]}))
    g.add_relation(Relation("a", "a", "self", {"x": [1]}))
    sub = g.subgraph({"a"})
    sub.entities["a"].properties["nested"].append(2)
    sub.relations[0].properties["x"].append(2)
    assert g.entities["a"].properties["nested"] == [1]
    assert g.relations[0].properties["x"] == [1]
