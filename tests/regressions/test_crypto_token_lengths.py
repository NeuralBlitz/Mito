import pytest
from crypto import generate_token, generate_hex_token, generate_numeric_code, generate_otp, generate_nanoid

def test_token_lengths():
    for fn in (generate_token, generate_hex_token, generate_numeric_code, generate_otp, generate_nanoid):
        for value in (0, -1, True):
            with pytest.raises(ValueError):
                fn(value)
    assert len(generate_hex_token(16)) == 32
    assert len(generate_otp(6, True)) == 6
