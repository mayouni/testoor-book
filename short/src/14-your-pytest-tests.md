---
id: your-pytest-tests-as-they-are
number: 14
title: Your pytest tests, as they are
says: "You add one plug-in to pytest and change no test. Testoor records what each file of tests runs, and picks the ones to run after a change."
status: draft
---

You have a program in Python and tests that pytest runs, perhaps hundreds of them. You will not write them again, and I do not ask you to. We add one plug-in, we run the tests as they are, and then we change one function and ask which tests must run again. Testoor will choose very few, and you will see why.

::: figure s14-ran
`largest` changed. Testoor looks at what each file of tests ran the last time, and one of the three is enough.
:::

If you begin the book here, install Testoor and get the examples first: steps 2, 3 and 4 of chapter 2.

## The shop in Python

The folder `shop-python` holds the shop. Its first file calculates.

```file shop-python/shop/prices.py
```

Its second file is the desk, where a customer asks a question.

```file shop-python/shop/desk.py
```

`QUESTIONS` is a table: beside each word, the function that answers it. `ask("total", prices)` looks for the word `total` in the table and runs the function that it finds there. Keep this table in mind, because it will play a part in our story.

Three files hold the tests: `test_average.py`, `test_desk.py` and `test_largest.py`. Here is the last one.

```file shop-python/tests/test_largest.py
```

These are ordinary pytest tests. `assert` says what must be true, and Testoor is not named anywhere.

## Add the plug-in

A **plug-in** is a small addition to a program. This one tells Testoor what each test did. Install it once, with Python 3.11 or later.

```text
pip install "git+https://github.com/mayouni/testoor#subdirectory=python"
```

Go into the folder of the shop, and stay there for the whole chapter.

```run
> cd shop-python
```

First comes the list of the tests to run, the manifest.

```run
> python -m pytest_testoor manifest tests > tours.json
```

Then the run.

```run
> testoor run tours.json --prose
KEPT        tests/test_average.py  1 stops: 2 kept  …
KEPT        tests/test_desk.py  1 stops: 1 kept  …
KEPT        tests/test_largest.py  1 stops: 2 kept  …
owned 3 tours, run 3 …
  claims: 5 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

One file of tests is one tour, and each of its tests is one claim. When you run pytest without Testoor, the plug-in does nothing, and your work is as before.

## Which functions does no test run?

Two words first. The **graph** of a program is a drawing of which function calls which (chapter 6). A **grade** says how strong the evidence for a function is (chapter 10): `exemplified` means that a test ran it and was kept, and `named` that no test ran it.

Draw the graph. The word `shop` is the folder to read.

```run err
> python -m pytest_testoor graph shop --out lines.txt
testoor_graph: 3 files, 5 functions, 0 place(s) that cannot be followed
```

```run err
> testoor graph --lines lines.txt --out graph.json
testoor graph: … complete: …
```

Then run the tests again. `--ladder` asks for the grades.

```run
> testoor run tours.json --graph graph.json --ladder --prose
…
  ladder: 4 exemplified, 0 observed, 1 named, of 5 owned
…
```

One function of five is only `named`: no test runs it. Look for it in the two files before you read on. It is `receipt`, once again the line that the customer reads.

## Keep a record of today

Now we prepare the choice of the tests. Testoor must know what each file ran, so we write one complete run into a file.

```run
> testoor run tours.json --json > run.json
```

We also need to know, later, what changed in the program. Programmers use **Git** for that, a program that keeps every version of their files. The folder in which Git works is a **repository**. If your program is in one, you have what you need. For the shop, make one now, and put the files in it.

```run err
> git init -b main
…
```

```run err
> git add .gitignore pyproject.toml check_change.py make_page.py shop tests
```

```run err
> git commit -m "The shop"
…
```

A **commit** is one version that Git keeps, with a sentence that says what it is. `main` is the name of the **branch**, the line of versions that you work on. If Git asks who you are, it prints the two commands to answer with.

## Somebody makes largest shorter

An agent proposes a shorter `largest`: sort the prices, and take the last one. In Python, `[-1]` means the last of a list.

```save shop-python/shop/prices.py
def total(prices):
    return sum(prices)


def largest(prices):
    return sorted(prices)[-1]


def average(prices):
    if not prices:
        return 0
    return round(total(prices) / len(prices), 2)
```

Ask Git what changed. The answer is called a **diff**, and we keep it in a file.

```run
> git diff > change.diff
```

Which tests must run? `testoor impact` answers: it says what a change touches. Ask first with the graph alone, as in chapter 8.

```run
> testoor impact graph.json --diff change.diff --tours tests --suffix .py --list
test_desk.py
test_largest.py
```

Two files of three. Why `test_desk.py`? Because of the table: `ask` can run `largest`, if somebody asks for it. The graph shows what *can* happen, so Testoor keeps this test.

Now give it the record of the run in place of the folder.

```run
> testoor impact graph.json --diff change.diff --logbook run.json --list
tests/test_largest.py
```

One file. The record shows what *did* happen: `test_desk.py` asked for the total, and it never ran `largest`. Nothing that it ran has changed, so it can wait.

## Run the one that matters

```run
> python -m pytest_testoor manifest tests/test_largest.py > some.json
```

```run
> testoor run some.json --prose --values
DIVERGED    tests/test_largest.py  1 stops: 1 kept, 1 diverged  …
    diverged  test_largest  …
        diverged  test_no_price
            expected: no error
            got:      IndexError: list index out of range
…
exit 1
```

One file of tests was run in place of three, and the mistake is there. On a day without a sale, the list is empty, and an empty list has no last price. The shorter version is not accepted.

On three files, you save a second or two. On three hundred, you can ask after each change, and not once a day.

## What Testoor chooses

A choice is useful only if you can trust what it leaves out. So Testoor chooses a test each time it has a doubt.

| The case | Testoor chooses |
|---|---|
| the inside of a function changed | the files of tests that ran it |
| a file of tests changed | that file |
| a function is new | the files that ran a function which can now call it |
| something changed outside every function, such as a table or a setting | every file |
| a file of tests did not run to its end, the last time | that file, each time |

`QUESTIONS` is outside every function. If you add a word to this table, Testoor chooses every file, and it is right: who knows which tests read the table?

The record speaks of the program as it was on that day. When a change is accepted, make a complete run again, and keep its record.

## What to remember

- With the plug-in, pytest tests become Testoor's tours, and not one line of them changes.
- The graph shows what a test can run. The record shows what it did run, so the choice is shorter.
- When there is a doubt, Testoor chooses the test.

## Try it yourself

Put `largest` back as it was, with `max(prices, default=0)`. Then change `total`: write `return sum(prices) + 0`, which gives the same result in another way.

Before you ask, write down the files that Testoor will choose. Read the three files of tests if you need to. Then make the diff again, and ask with the record.

You should read two names, `tests/test_average.py` and `tests/test_desk.py`. If you also read `test_largest.py`, then `largest` is not back as it was: `git diff` shows you what still differs. Did you find `test_average.py` without help? It never names `total`, but `average` calls it.

Put `total` back too. You typed several commands to judge one change. A team writes them in a small program, and then types only its name. That is the next chapter.
