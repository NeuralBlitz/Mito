import base64
import hashlib
import hmac
import json
from unittest.mock import patch
import pytest
from crypto import jwt_encode, jwt_decode, jwt_get_claims

def test_standard_signature_and_validation():
    with patch("crypto.time.time", return_value=100):
        token = jwt_encode({"sub": "test"}, "key", expires_in=10, audience="api")
        head, body, signature = token.split(".")
        expected = hmac.new(b"key", (head + "." + body).encode(), hashlib.sha256).digest()
        assert base64.urlsafe_b64encode(expected).decode().rstrip("=") == signature
        assert jwt_decode(token, "key", audience="api")["sub"] == "test"
        assert jwt_get_claims(token)["sub"] == "test"
        with pytest.raises(ValueError):
            jwt_decode(token)
        with pytest.raises(ValueError):
            jwt_decode(token, "wrong")
        with pytest.raises(ValueError):
            jwt_encode({}, "key", algorithm="none")
    with patch("crypto.time.time", return_value=110):
        with pytest.raises(ValueError, match="expired"):
            jwt_decode(token, "key")
