from unittest.mock import patch, MagicMock
import sys
from crypto import derive_key_hkdf

def test_hkdf_salt():
    module = MagicMock()
    hashes = MagicMock()
    with patch.dict(sys.modules, {"cryptography.hazmat.primitives": MagicMock(hashes=hashes), "cryptography.hazmat.primitives.kdf.hkdf": module}):
        derive_key_hkdf("input")
        assert module.HKDF.call_args.kwargs["salt"] is None
        derive_key_hkdf("input", salt=b"")
        assert module.HKDF.call_args.kwargs["salt"] == b""
