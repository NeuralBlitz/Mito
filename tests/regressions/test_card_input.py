from validators import is_credit_card

def test_card_input():
    assert is_credit_card("4111 1111 1111 1111")
    assert not is_credit_card("x4111111111111111")
    assert not is_credit_card("0000000000000000")
