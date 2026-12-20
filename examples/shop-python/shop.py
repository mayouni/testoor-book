# A shop's prices: four functions on a list of prices.

def total(prices):
    return sum(prices)

def largest(prices):
    return max(prices)

def average(prices):
    return total(prices) / len(prices)

def receipt(prices):
    return "total %d, largest %d" % (total(prices), largest(prices))
