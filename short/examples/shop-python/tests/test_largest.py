from shop.prices import largest


def test_three_prices():
    assert largest([4, 10, 6]) == 10


def test_no_price():
    assert largest([]) == 0
