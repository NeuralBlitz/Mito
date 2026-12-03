import pytest
from converters import rgb_to_hex

def test_rgb_bounds():
    assert rgb_to_hex(255, 0, 16) == "#ff0010"
    for values in ((256, 0, 0), (-1, 0, 0), (True, 0, 0)):
        with pytest.raises(ValueError):
            rgb_to_hex(*values)
