import pytest
from resilience import FallbackChain, fallback

def test_empty_fallback():
    with pytest.raises(ValueError, match="at least one"):
        FallbackChain([]).execute()
    @fallback()
    def valid():
        return 42
    assert valid() == 42
