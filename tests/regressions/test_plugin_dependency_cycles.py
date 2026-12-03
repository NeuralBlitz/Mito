import pytest
from plugins import DependencyResolver, PluginDependency

def test_dependency_cycles_and_missing():
    resolver = DependencyResolver()
    resolver.add_plugin("a", [PluginDependency("b", "1")])
    with pytest.raises(ValueError, match="Missing"):
        resolver.resolve("a")
    resolver.add_plugin("b", [PluginDependency("a", "1")])
    with pytest.raises(ValueError, match="cycle"):
        resolver.resolve("a")
    resolver.add_plugin("b", [PluginDependency("optional", "1", optional=True)])
    assert resolver.resolve("a") == ["b", "a"]
