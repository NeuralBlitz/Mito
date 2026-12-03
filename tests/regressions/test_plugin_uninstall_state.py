import asyncio
from plugins import PluginManager, PluginState

def test_uninstall_state(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    manager = PluginManager()
    async def scenario():
        plugin = await manager.install_plugin("demo", "1", "", "")
        await manager.enable_plugin("demo")
        await manager.uninstall_plugin("demo")
        assert plugin.info.state is PluginState.DISCOVERED
        assert plugin.info.installed_at is None
        assert plugin.info.enabled_at is None
        assert "demo" not in manager.dependency_resolver.graph
        assert "demo" not in manager.plugins
    asyncio.run(scenario())
