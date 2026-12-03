from validators import is_json

def test_strict_json():
    assert is_json('{"x":null}')
    for value in ('NaN', 'Infinity', '{"x":-Infinity}', None):
        assert not is_json(value)
