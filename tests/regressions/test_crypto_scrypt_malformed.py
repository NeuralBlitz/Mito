from crypto import scrypt_hash, scrypt_verify

def test_scrypt_malformed():
    hashed = scrypt_hash("password", salt=b"a" * 16)
    assert scrypt_verify("password", hashed)
    assert not scrypt_verify("incorrect", hashed)
    for value in ("!!!!", "", "YQ==", None, hashed + "!"):
        assert not scrypt_verify("password", value)
