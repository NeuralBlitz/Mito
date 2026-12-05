from knowledge import KnowledgeGraph, Entity

def test_delete_alias():
    g = KnowledgeGraph()
    g.add_entity(Entity("x", "node", "Old", aliases=["old alias"]))
    assert g.delete_entity("x")
    g.add_entity(Entity("x", "node", "New"))
    assert g.find_by_name("old alias") == []
    assert "old alias" not in g._index_name
