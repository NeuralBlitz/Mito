from agents import Tool, ToolRegistry

def test_tool_replacement():
    registry = ToolRegistry()
    registry.register(Tool("x", "old", lambda: 1, tags=["old"]))
    registry.register(Tool("x", "new", lambda: 2, tags=["new"]))
    assert registry.find_by_tag("old") == []
    assert registry.find_by_tag("new")[0].func() == 2
    assert registry.get_stats()["tags"] == {"new": 1}
