from parsers import parse_query_string, build_query_string

def test_query_roundtrip():
    values = {"a b": "x+y /", "empty": "", "é": "?"}
    assert parse_query_string(build_query_string(values)) == values
    assert parse_query_string("https://example.com/?q=a+b#anchor") == {"q": "a b"}
    assert parse_query_string("flag&x=") == {"flag": "", "x": ""}
