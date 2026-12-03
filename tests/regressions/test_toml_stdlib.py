from converters import toml_to_dict

def test_toml_types():
    assert toml_to_dict('value = "true"\nn = -3\na = [1, 2]') == {"value": "true", "n": -3, "a": [1, 2]}
