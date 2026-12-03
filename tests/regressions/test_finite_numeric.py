from validators import is_numeric

def test_finite_numeric():
    assert is_numeric("1.25")
    for value in ("nan", "inf", "-inf", None, True):
        assert not is_numeric(value)
