from knowledge import KnowledgeGraph, Entity

def test_replacement_index():
    graph = KnowledgeGraph()
    graph.add_entity(Entity("x", "old", "Old", aliases=["alias"]))
    graph.add_entity(Entity("x", "new", "New"))
    assert graph.find_by_type("old") == []
    assert graph.find_by_name("alias") == []
    assert graph.find_by_name("old") == []
    assert graph.find_by_name("new")[0].id == "x"
