import pytest
from crypto import encode_base64, decode_base64, encode_url64, decode_url64

def test_base64_strict():
    assert decode_base64(encode_base64(b"test")) == b"test"
    assert decode_url64(encode_url64(b"\xfb\xff")) == b"\xfb\xff"
    for fn in (decode_base64, decode_url64):
        with pytest.raises(ValueError):
            fn("aGk=!")
    with pytest.raises(ValueError):
        decode_url64("+/8=")
