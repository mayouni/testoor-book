from shop.prices import average, largest, total

QUESTIONS = {"total": total, "largest": largest, "average": average}


def ask(question, prices):
    return QUESTIONS[question](prices)


def receipt(prices):
    return f"total {total(prices)}, largest {largest(prices)}"
