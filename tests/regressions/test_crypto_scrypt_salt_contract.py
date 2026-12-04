import pytest
from crypto import scrypt_hash, scrypt_verify

def test_legacy_scrypt_contract():
    for kwargs in ({"salt": b""}, {"salt": b"short"}, {"n": 8192}, {"p": 2}):
        with pytest.raises(ValueError):
            scrypt_hash("secret", **kwargs)
    assert scrypt_verify("secret", scrypt_hash("secret", salt=b"x"*16))
