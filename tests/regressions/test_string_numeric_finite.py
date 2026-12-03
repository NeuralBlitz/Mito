from strings import is_numeric

def test_numeric_values():
    assert is_numeric("-1.25e3")
    for value in ("nan", "inf", "-Infinity", None, True, "abc"):
        assert not is_numeric(value)
