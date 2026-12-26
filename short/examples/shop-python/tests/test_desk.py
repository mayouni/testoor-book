from shop.desk import ask


def test_a_customer_asks_for_the_total():
    assert ask("total", [4, 10, 6]) == 20
