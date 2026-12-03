import pytest
from strings import random_string, random_hex

def test_random_token_bounds():
    assert random_string(5, "x") == "xxxxx"
    assert random_string(0) == random_hex(0) == ""
    assert len(random_hex(7)) == 7
    for fn in (random_string, random_hex):
        for value in (-1, True, 1.5):
            with pytest.raises(ValueError):
                fn(value)
    with pytest.raises(ValueError):
        random_string(5, "")
