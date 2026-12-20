from testoor_lines import plan, stop, check
from shop import largest

plan(1)
stop("Three prices")
check("their largest is 10", largest([4, 10, 6]) == 10)
