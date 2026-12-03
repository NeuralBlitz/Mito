from unittest.mock import patch
from crypto import hash_with_salt, verify_with_salt

def test_constant_time_salted():
    digest, salt = hash_with_salt("hello", "salt")
    with patch("crypto.hmac_mod.compare_digest", return_value=True) as compare:
        assert verify_with_salt("hello", digest, salt)
        compare.assert_called_once_with(digest, digest)
    assert not verify_with_salt("bad", digest, salt)
    assert not verify_with_salt("hello", "é", salt)
