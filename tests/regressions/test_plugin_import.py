def test_plugin_runtime_import():
    from plugins import PluginManager, DependencyResolver
    assert PluginManager is not None
    assert DependencyResolver is not None
