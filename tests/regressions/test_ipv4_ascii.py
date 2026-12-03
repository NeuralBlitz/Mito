from validators import is_ipv4

def test_ipv4():
    assert is_ipv4("127.0.0.1")
    for value in ("1.2.3.²", "1.2.3.256", "01.2.3.4", None):
        assert not is_ipv4(value)
