import pytest
from crypto import generate_api_key

def test_api_key_entropy():
    key = generate_api_key()
    assert key.startswith("mk_") and len(key) >= 46
    assert key != generate_api_key()
    for value in (0, 31, True):
        with pytest.raises(ValueError):
            generate_api_key(nbytes=value)
    with pytest.raises(ValueError):
        generate_api_key("bad\n")
