from testoor_lines import plan, stop, check
from shop import average

plan(1)
stop("Three prices")
check("their average is 6", average([4, 10, 4]) == 6)
