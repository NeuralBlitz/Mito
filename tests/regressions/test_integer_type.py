from validators import is_integer

def test_integer():
    assert is_integer("-42")
    assert is_integer(42)
    for value in (1.5, True, None, "1.2"):
        assert not is_integer(value)
