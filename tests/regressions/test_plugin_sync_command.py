from plugins import PluginManager

def test_sync_command(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    manager = PluginManager()
    events = []
    manager.event_bus.subscribe("command.executed", lambda name, value: events.append((name, value)))
    manager.command_registry["example"] = lambda: 42
    assert manager.execute_command("example") == 42
    assert events == [("example", 42)]
