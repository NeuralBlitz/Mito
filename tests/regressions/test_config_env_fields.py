from config import ConfigManager
def test_underscore_environment_keys_are_preserved(monkeypatch, tmp_path):
    monkeypatch.setenv("MITO_API_MAX_REQUEST_SIZE", "2048")
    monkeypatch.setenv("MITO_MODEL_DEFAULT_MODEL", "test-model")
    monkeypatch.setenv("MITO_PROFILE", "smoke")
    manager = ConfigManager(config_path=str(tmp_path / "missing.yaml"))
    loaded = manager.load()
    assert loaded.api.max_request_size == 2048
    assert loaded.model.default_model == "test-model"
    assert loaded.profile == "smoke"
def test_unknown_env_key_cannot_replace_dataclass(monkeypatch, tmp_path):
    monkeypatch.setenv("MITO_API___CLASS__", "bad")
    manager = ConfigManager(config_path=str(tmp_path / "missing.yaml"))
    assert manager.load().api.port == 8000
