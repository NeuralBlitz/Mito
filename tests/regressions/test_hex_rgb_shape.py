import pytest
from converters import hex_to_rgb

def test_hex_rgb():
    assert hex_to_rgb("#ff0010") == (255, 0, 16)
    for value in ("#ff0010extra", "##ff0010", "ff0", None):
        with pytest.raises(ValueError):
            hex_to_rgb(value)
