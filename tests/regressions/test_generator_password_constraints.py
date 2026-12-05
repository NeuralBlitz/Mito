import pytest
from unittest.mock import patch
from generators import password

def test_password_constraints():
    for kwargs in ({"length": 3}, {"uppercase": -1}, {"digits": True}, {"length": 0}):
        with pytest.raises(ValueError):
            password(**kwargs)
    with patch("generators.random.shuffle", side_effect=AssertionError("insecure shuffle")):
        value = password(12, uppercase=3, digits=2, symbols=1)
    assert len(value) == 12
    assert sum(c.isupper() for c in value) == 3
    assert sum(c.isdigit() for c in value) == 2
    assert sum(c in "!@#$%^&*" for c in value) == 1
