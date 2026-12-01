from prices import total, largest

def stop(title):  print("[testoor stop %s]" % title)
def check(text, cond):  print("[testoor %s %s]" % ("ok" if cond else "fail", text))

print("[testoor plan 4]")
stop("Three prices")
prices = [4, 10, 6]
check("their total is 20", total(prices) == 20)
check("their largest is 10", largest(prices) == 10)
stop("An empty list")
check("its total is 0", total([]) == 0)
check("its largest is 0", largest([]) == 0)
