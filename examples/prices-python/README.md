# A program in Python, tested by Testoor

`prices.py` is a program of two functions, written in Python. `prices_test.py` is its test: four claims, printed as
lines of ordinary text. `manifest.json` tells Testoor how to start the test.

    testoor run manifest.json --prose --seed 7

`record.txt` and `record.json` are what Testoor wrote on 2026-12-01 (testoor 3.5, built from stzlib `a421598cb`; Python
3.13): three claims true, and the fourth never reached, because the largest price of an empty list is a mistake of the
program that stops the test. Testoor ends on the number 1.

This is the run behind the book's sentence that Testoor serves software that has nothing to do with Softanza.
