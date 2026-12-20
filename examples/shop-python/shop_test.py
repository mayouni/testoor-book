import unittest
from shop import total, largest, average

class Totals(unittest.TestCase):
    def test_total_of_three_prices(self):
        self.assertEqual(total([4, 10, 6]), 20)

    def test_average_of_three_prices(self):
        self.assertEqual(average([4, 10, 4]), 6)

class Largest(unittest.TestCase):
    def test_largest_of_three_prices(self):
        self.assertEqual(largest([4, 10, 6]), 10)

    def test_largest_of_no_price(self):
        self.assertEqual(largest([]), 0)
