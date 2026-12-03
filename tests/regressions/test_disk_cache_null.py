from data.store import DiskCache
def test_cache_has_accepts_stored_none(tmp_path):
    cache = DiskCache(str(tmp_path))
    cache.set("nullable", None)
    assert cache.has("nullable")
    assert cache.get("nullable") is None
    assert not cache.has("not-stored")
def test_cache_has_does_not_accept_invalid_json(tmp_path):
    cache = DiskCache(str(tmp_path))
    cache._get_path("broken").write_text("{invalid", encoding="utf-8")
    assert not cache.has("broken")
