import pytest
from parsers import parse_size

def test_byte_sizes():
    assert parse_size("1.5 KB") == 1536
    assert parse_size("9007199254740993 B") == 9007199254740993
    assert parse_size("1 PB") == 1024**5
    for value in ("-1 GB", "NaN", "inf", "1 XB"):
        with pytest.raises(ValueError):
            parse_size(value)
