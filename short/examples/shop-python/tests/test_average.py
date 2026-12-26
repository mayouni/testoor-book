from shop.prices import average


def test_three_prices():
    assert average([4, 10, 6]) == 6.67


def test_no_price():
    assert average([]) == 0
