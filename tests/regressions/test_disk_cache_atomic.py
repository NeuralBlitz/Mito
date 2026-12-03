import pytest
from data.store import DiskCache
def test_cache_set_writes_readable_entry(tmp_path):
    cache = DiskCache(str(tmp_path))
    cache.set("item", {"a": 1})
    assert cache.get("item") == {"a": 1}
    assert not list(tmp_path.glob(".mito-cache-*"))
def test_failed_atomic_replace_preserves_old_value(tmp_path, monkeypatch):
    cache = DiskCache(str(tmp_path))
    cache.set("item", "original")
    def fail(*args):
        raise OSError("replace failed")
    monkeypatch.setattr("data.store.os.replace", fail)
    with pytest.raises(OSError, match="replace failed"):
        cache.set("item", "new")
    assert cache.get("item") == "original"
    assert not list(tmp_path.glob(".mito-cache-*"))
