import pytest
from parsers import parse_duration

def test_duration_validation():
    assert parse_duration("1.5h") == 5400
    assert parse_duration("0") == 0
    for value in ("-1s", "nan", "inf", "1e308w", ""):
        with pytest.raises(ValueError):
            parse_duration(value)
