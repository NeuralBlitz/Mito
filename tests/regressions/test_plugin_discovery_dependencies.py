from unittest.mock import patch
import pytest
from plugins import PluginManager, Plugin, PluginMetadata

def test_discovered_dependencies_and_duplicate_names(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    directory = tmp_path / "local"
    directory.mkdir()
    for name in ("a.py", "b.py", "c.py"):
        (directory / name).touch()
    manager = PluginManager(str(directory))
    first = Plugin(PluginMetadata("first", "1", "", "", dependencies=["base"]))
    duplicate = Plugin(PluginMetadata("first", "2", "", ""))
    base = Plugin(PluginMetadata("base", "1", "", ""))
    with patch.object(manager, "_load_plugin", side_effect=[first, duplicate, base]):
        assert manager.discover_plugins() == [first, base]
    assert manager.plugins["first"] is first
    assert manager.dependency_resolver.resolve("first") == ["base", "first"]

def test_discovered_missing_dependency(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    directory = tmp_path / "local"
    directory.mkdir()
    (directory / "a.py").touch()
    manager = PluginManager(str(directory))
    first = Plugin(PluginMetadata("first", "1", "", "", dependencies=["missing"]))
    with patch.object(manager, "_load_plugin", return_value=first):
        manager.discover_plugins()
    with pytest.raises(ValueError, match="Missing required dependency"):
        manager.dependency_resolver.resolve("first")
