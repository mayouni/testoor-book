def total(prices):
    return sum(prices)


def largest(prices):
    return max(prices, default=0)


def average(prices):
    if not prices:
        return 0
    return round(total(prices) / len(prices), 2)
