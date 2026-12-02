# The book's examples

These folders are laid over Haro's `spike` folder at the book's pin (`tools/book_common.py`, `HARO_PIN`): a reader works
in that one folder, where Haro keeps its languages, their courts and their cases, with these files copied into it.

- `first-test/`: a program of two functions on a list of prices (`prices.haro`), its test in the way Softanza's library
  writes most of its tests (`prices_narrated.haro`), and the four functions that write it (`narrated.haro`). The
  introduction and chapter 1 run it.
- `ledger/narrated.haro` and `ledger/day.haro`: the same four functions, and a small program that posts one day of
  payments to an account, beside the bank's ledger, for the test that chapter 5 saves there.
- `prices-python/`: the same program written in Python, for Part XI.
- `shelf/`: a small library of two functions on a list of prices, with its own test; `my-shelf/prices.haro`: a team's
  copy of that library, which gives -1 as the largest price of an empty list. Chapter 12 runs the library's test on the
  copy.
