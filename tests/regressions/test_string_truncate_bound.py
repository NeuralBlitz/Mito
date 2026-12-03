import pytest
from strings import truncate

def test_truncate_bounds():
    assert truncate("abcdef", 2) == ".."
    assert truncate("abcdef", 0) == ""
    assert truncate("abcdef", 5) == "ab..."
    assert truncate("abc", 3) == "abc"
    with pytest.raises(ValueError):
        truncate("abc", -1)
