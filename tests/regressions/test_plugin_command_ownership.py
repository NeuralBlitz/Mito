import asyncio
import pytest
from plugins import PluginManager, Plugin, PluginMetadata

def test_command_collision(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    manager = PluginManager()
    for name in ("a", "b"):
        plugin = Plugin(PluginMetadata(name, "1", "", ""))
        plugin.register_command("shared", lambda name=name: name)
        manager.plugins[name] = plugin
    asyncio.run(manager.enable_plugin("a"))
    asyncio.run(manager.enable_plugin("a"))
    with pytest.raises(ValueError, match="already registered"):
        asyncio.run(manager.enable_plugin("b"))
    asyncio.run(manager.disable_plugin("b"))
    assert manager.command_registry["shared"]() == "a"
