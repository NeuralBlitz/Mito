import pytest
from data.store import InMemoryCache
def test_overwriting_existing_key_does_not_evict_other_item():
    cache = InMemoryCache(max_size=2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("a", 3)
    assert set(cache.keys()) == {"a", "b"}
    assert cache.get("a") == 3
    assert cache.get("b") == 2
def test_new_key_evicts_lru_and_invalid_capacity_rejected():
    cache = InMemoryCache(max_size=1)
    cache.set("a", 1)
    cache.set("b", 2)
    assert cache.get("a") is None
    assert cache.get("b") == 2
    with pytest.raises(ValueError, match="positive"):
        InMemoryCache(max_size=0)
