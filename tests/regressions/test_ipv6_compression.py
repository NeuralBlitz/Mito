from validators import is_ipv6

def test_ipv6():
    assert is_ipv6("::1")
    assert is_ipv6("2001:db8::42")
    assert not is_ipv6("2001:::42")
    assert not is_ipv6(None)
