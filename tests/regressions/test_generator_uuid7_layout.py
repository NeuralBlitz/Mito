import uuid
from unittest.mock import patch
from generators import uuid7

def test_uuid7_layout():
    with patch("time.time", return_value=1700000000), patch("generators.secrets.randbits", side_effect=[0xabc, 123]):
        value = uuid.UUID(uuid7())
    assert value.version == 7
    assert value.variant == uuid.RFC_4122
    assert value.int >> 80 == 1700000000000
    assert (value.int >> 64) & 0xfff == 0xabc
    assert value.int & ((1 << 62) - 1) == 123
