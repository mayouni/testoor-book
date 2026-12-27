---
id: a-page-for-those-who-decide
number: 16
title: A page for those who decide
says: "Testoor writes one page that says what the tests ran, what they did not, and what a change touches. You read it with four questions."
status: draft
---

You decide whether a program goes to its customers, and you do not read code. People give you a number: "all the tests pass", or "80 per cent is tested". Which part is in the other 20? This chapter is for you. Testoor writes one page about the program, and I read it with you, with four questions.

::: figure s16-questions
Four questions, and the section of the page that answers each one.
:::

## One command makes the page

Somebody in the team types it, and you may pass over it. The program is the shop of chapter 14, and the team is about to change its function `largest`. The small program `make_page.py` runs the commands of chapter 14, then `testoor report`, which writes the page.

```run
> cd shop-python
```

```run err
> python make_page.py shop.prices.largest "version of 26 December"
…
```

The page is the file `report.md`. It has seven sections, and four of them answer you. Three words before we open it. A **function** is a piece of the program that does one thing, such as adding the prices. A **test** runs a piece of the program and checks its results. The team keeps its tests in files, and the page calls each file a tour. A **claim** is one result that a test expects.

## How much did the tests run?

```file shop-python/report.md 5-13
```

The page calls the list of its grades a ladder, and a method is one kind of function. The shop has five functions. A test ran four of them, and all that it claimed was true: that is `exemplified`. One function is `named`, which means that no test ran it.

The page does not say "80 per cent". It would be exact, and you would stop there. The good question is: which one?

## What did no test run?

```file shop-python/report.md 28-30
```

It has a name: `receipt`. In the last column, `owed` means that a test is missing and that nothing prevents the team from writing it.

You do not need to open the file at line 10. Ask the team one thing: *what does `receipt` do for the customer?* They will tell you that it writes the line that the customer reads, with the total to pay. Now you know what is in the 20 per cent.

## Is anything wrong?

```file shop-python/report.md 36-42
```

Each line is a file of tests. `kept` means that every claim in it is true. Look at the three columns `diverged`, `unreached` and `unjudged`: they count the claims that are false, never reached, or impossible to judge. Everywhere a 0, so the tests found nothing wrong.

If you see another number there, do not send the program out before somebody explains it to you.

## What does the change touch?

```file shop-python/report.md 44-46
```

The words `by calls the compiler bound` tell you that Testoor read this in the program itself. The team changes one function, `largest`, and the page says that three functions can feel it: `largest` itself, `ask`, and `receipt`. It also gives the tests to run again.

Now put two answers side by side. The change reaches `receipt`, and `receipt` is the function that no test ran. So this change can alter what the customer reads, and nothing would tell you. No number would have shown it.

> A change that reaches a function without a test is a change that you accept without a check.

## What you can say

You have not read a line of code, and you can say this to the team:

- the tests ran four functions of five, and found nothing wrong;
- the receipt has no test, and it is what our customers read;
- your change can reach it: write a test of the receipt, then come back to me.

It is a precise answer, and the team knows what to do next.

## What the page refuses to say

```file shop-python/report.md 56-61
```

The page ends with this list, the same in every report, and a few technical lines follow for the team. Read it once, slowly. The first line is the most useful one: a function without a test is not a wrong function, and a function with a test is not a perfect one. The page tells you what was checked. It is for you to decide whether that is enough.

The line at the top of the page, "version of 26 December", was written by the team. A page speaks of one version of the program. When the version changes, ask for a new page.

## What to remember

- Ask which function has no test, and what it does for the customer. A percentage does not tell you.
- Read together what the change touches and what no test ran.
- The page says what was checked, and the decision stays with you.

## Try it yourself

Take a sheet of paper, and imagine the page of next week. The team has written a test of `receipt`, and every claim is true. Write down what the page will now answer to the first two questions.

Then check it with somebody of the team. In the shop as you downloaded it, ask them to save this test in `tests/test_receipt.py`, and to make the page again with the same command.

```text
from shop.desk import receipt


def test_three_prices():
    assert receipt([4, 10, 6]) == "total 20, largest 10"
```

The page says `5 exemplified`, and that every function was run. If it still says 4, look at the name of the new file: it must begin with `test_`.

In this part the program was yours, with its language, its tests and its team. In all of it, somebody ran the tests after the change was written. Part V goes one step further: the change arrives with its author and its reason, and a gate keeps it only when the tests are true.
