"""Verify API key generation does not depend on predictable clocks or names."""
from config import observability


def test_api_key_generation_is_random_at_fixed_time(monkeypatch):
    monkeypatch.setattr(observability.time, "time", lambda: 1700000000.0)
    manager = observability.APIKeyManager()
    issued = [manager.create_key("same-name") for _ in range(10)]
    assert len(set(issued)) == len(issued)
    assert all(len(key) >= 32 for key in issued)
    assert all(manager.validate_key(key) for key in issued)


def test_api_key_rng_uses_32_bytes_of_entropy(monkeypatch):
    calls = []

    def fake_rng(bytes_of_entropy):
        calls.append(bytes_of_entropy)
        return "secret-token-used-for-unit-test"

    monkeypatch.setattr(observability.secrets, "token_urlsafe", fake_rng)
    manager = observability.APIKeyManager()
    key = manager.create_key("test-client", rate_limit=5)
    assert key == "secret-token-used-for-unit-test"
    assert calls == [32]
    assert manager.get_key_info(key)["rate_limit"] == 5
    assert manager.list_keys()[key] == "test-client"


def test_revoked_api_key_is_not_valid():
    manager = observability.APIKeyManager()
    key = manager.create_key("to-revoke")
    assert manager.validate_key(key)
    manager.delete_key(key)
    assert not manager.validate_key(key)
    assert manager.get_key_info(key) is None
