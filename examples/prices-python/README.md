# A program in Python, tested by Testoor

`prices.py` is a program of two functions, written in Python. `prices_test.py` is its test: four claims, printed as
lines of ordinary text. `manifest.json` tells Testoor how to start the test; it names this folder, so run it from the
folder that holds `prices-python`, the working folder of the book:

    testoor run prices-python/manifest.json --prose --seed 7

`record.txt` and `record.json` are what Testoor wrote on 2026-12-02 (testoor 3.5, built from stzlib `336b660ce`; Python
3.13): three claims true, and the fourth never reached, because the largest price of an empty list is a mistake of the
program that stops the test. Testoor ends on the number 1.

This is the run behind the book's sentence that Testoor serves software that has nothing to do with Softanza; chapter 17
and Part XI run it.
