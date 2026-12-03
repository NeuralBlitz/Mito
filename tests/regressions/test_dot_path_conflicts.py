import pytest
from parsers import parse_dot_notation

def test_dot_conflicts():
    assert parse_dot_notation({"a.b": 1, "a.c": 2}) == {"a": {"b": 1, "c": 2}}
    for data in ({"a": 1, "a.b": 2}, {"a.b": 1, "a": 2}, {"a..b": 1}):
        with pytest.raises(ValueError):
            parse_dot_notation(data)
