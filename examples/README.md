# The book's examples

These folders are laid over Haro's `spike` folder at the book's pin (`tools/book_common.py`, `HARO_PIN`): a reader works
in that one folder, where Haro keeps its languages, their courts and their cases, with these files copied into it.

- `first-test/`: a program of two functions on a list of prices (`prices.haro`), its test in the way Softanza's library
  writes most of its tests (`prices_narrated.haro`), and the functions that write it (`narrated.haro`): `Scenario`,
  `Given`, `When` and `Then`, which prints the result expected and the result got under a claim that is not true, and
  `ThenPerceived`, for a claim that a person judges. The introduction and chapter 1 run it.
- `changed/prices.haro`: the same program, changed by a colleague so that `Largest()` starts from 0. Chapters 14 and 15
  run tests on it.
- `ledger/narrated.haro` and `ledger/day.haro`: the four functions of a narrated test, and a small program that posts
  one day of payments to an account, beside the bank's ledger, for the test that chapter 5 saves there.
- `prices-python/`: the same program written in Python, for chapter 17 and Part XI; its manifest is run from the
  working folder, which holds `prices-python`.
- `shelf/`: a small library of two functions on a list of prices, with its own test; `my-shelf/prices.haro`: a team's
  copy of that library, which gives -1 as the largest price of an empty list. Chapter 12 runs the library's test on the
  copy.
- `shop/`: the introduction's two functions with two more that call them, `Average()` and `Receipt()`, and tests of
  `Average()` and `Largest()`. Chapters 18, 19 and 21 draw its graph, probe a copy of it and choose its tests after a
  change.
- `asked/`: the same program with a fifth function, `Ask()`, which calls another by a name known only while the program
  runs, a test of it and a copy of the test of `Average()`. Chapters 20 and 21 run it.
- `testoor/testoor_clock.haro`: Testoor's clock face in Haro, byte for byte the file of Softanza's library at stzlib
  7566bfd38 (`base/testoor/testoor_clock.haro`): `Seed()`, `ClockTo()`, `ClockNow()`, `ClockTick()`, `Weather()`.
- `dice/`: two dice thrown at random and a throw stamped with the time read from `ClockNow()`. Chapters 22 to 26 run it.
- `worker/collect.haro`: a program that collects a price at each step from a worker, a function standing for a second
  program, and starts it again when the clock face says it stopped. Chapter 25 runs it.
- `testoor/testoor_input.haro`: Testoor's input file in Haro, byte for byte stzlib 3aaac8759
  (`base/testoor/testoor_input.haro`): `TestoorInput()` reads the input that `testoor property` gives a run, and
  `TestoorShown()` writes a value as JSON text, so that two values compare as texts. Chapters 27 to 29 and 32 use it.
- `sorter/`: a class of the book, `PriceList`, whose two operations are each written in three ways, as Softanza's library
  writes an operation (`price_list.haro`), and the two functions it orders a list with (`order.haro`). Chapter 32 checks
  that the three ways agree.
- `golden/H7_a_reported_error_is_not_a_break/`: one of Testoor's stored cases, byte for byte stzlib 61911b702
  (`base/testoor/golden/haro/judge/`): what a Haro tour printed, how it ended, and the verdict a person decided for it.
  Chapter 33 judges it again with `testoor golden`.
- `golden-changed/`: the same case again, byte for byte, which chapter 33 has the reader change, so that `golden/` stays
  as it was stored.
- `voices/`: a test of three claims about the voices of Softanza's sound plane, which only a person can settle
  (`voices_narrated.haro`, the claims and their names those of the library's own test of its voices), and the registry of
  what a person said of them (`perceptions.json`): stzlib's `base/perceptions.json` at c29b4e240, its verdicts, people,
  dates and words unchanged, each artefact named by the sound file that the person heard. Chapter 35 walks it.
- `sound/tone.haro`: two functions that write a tone as a WAV sound file, the rate at which to play it named only in the
  file's header. Chapter 36 writes the same second of tone with its own rate and with twice it.
- `branch/`: Part X's example, the program that a bank's branches run. `bank.haro`, twelve functions, reads four
  values of the ledger, the ledger a gate is judging (its path in the variable `TESTOOR_SUBJECT`) or the bank's own; two
  tests of it, `day_narrated.haro` and `message_narrated.haro`; `points.json`, where its authors say which function
  reads which value and what a mistake in it costs. Chapters 42 to 47 run it.
- `policy/`: a team's policy for the gate, `team.evidence`, with `weaker_llm.rfn`, an agent's proposal to weaken it, and
  `evidence_cases.json`, the cases of the policy's language. Chapter 44 runs it.
- `evidence_v1.haro`: the declaration of the language of policies, 56 lines, from which Haro's forge makes the court
  `evidence_court.haro` in chapter 44.
- `ledger/ceiling_low.rfn`: the refinement that chapter 5 saves, which lowers the ceiling of the account `main` to
  500,000, kept here for chapters 43, 46 and 47.
- `shop-python/`: Part XI's example, the shop of chapters 18 to 21 written again in Python. `shop.py` holds its four
  functions. `graph_lines.py` and `testoor_lines.py` are the two files that a team writes: the first prints the
  program's functions and calls for `testoor graph --lines`, the second holds the three functions that print Testoor's
  lines and the watcher that names each function a test runs. `average_test.py` and `largest_test.py` are tests
  written with those lines; `check_total.py`, `check_receipt.py` and `check_empty.py` are a team's older tests, with
  no line of Testoor (chapter 50); `shop_test.py` holds the same tests written for unittest, and
  `testoor_unittest.py` makes each of its results one of Testoor's lines (chapter 51). The manifests: `manifest.json`
  (chapter 49), `day1.json`, `required.json` and `money.json` (chapter 50), `unittest.json` and `both.json`
  (chapters 51 and 52). `total.diff` is a change to `total`, as `git diff` printed it. Every command is typed from the
  working folder, which holds `shop-python`. Python 3 is needed, and nothing else.
