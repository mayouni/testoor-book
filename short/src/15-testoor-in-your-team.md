---
id: testoor-in-your-team
number: 15
title: Testoor in your team
says: "On the first day you change nothing. Then one command judges each change, and it says no when a changed function has no test."
status: draft
---

A new tool often arrives in a team with a long list of things to do, and people are right to be tired of it. So here is the shortest way that I know: nothing to change on the first day, a little work in the first weeks, and one command at each change. We try that command on two proposals of an agent, and it refuses both, for two different reasons.

::: figure s15-check
One command stands between a proposal and the program. When it says no, it also says why.
:::

## The first day: change nothing

Draw the graph and run the tests that you have, with `--ladder`, as in chapter 13 or 14. Keep what Testoor answers. You learn two things: which claims are true today, and how many functions no test runs.

Do not try to repair everything. If a test is false on the first day, write down who will look at it. What you keep says how things were when you started, and in three months you will be glad to compare.

## The first weeks: begin where it costs most

A team with four hundred functions and no time cannot test them all, and it does not have to. Take the list of the functions that no test runs. The page of chapter 16 gives you their names. Then ask, for each one, what a mistake would cost.

| If a mistake there means | Then |
|---|---|
| a customer pays the wrong amount | write its test this week |
| somebody loses an hour of work | write its test when you next change it |
| a title is in the wrong place | leave it |

This is a decision for people. Testoor counts and names, and you know what your customers cannot forgive.

## At each change: one command

In chapter 14 you typed the commands one by one. A small program types them for the team. This one is in the folder of the shop, and you can copy it into yours.

```file shop-python/check_change.py
```

You know every step. It asks Git what changed since the branch `main`. It draws the graph, and asks what the change reaches. Then it runs all the tests, with the demand of chapter 10: each function that the change reaches must have the grade `exemplified`. At its end, it gives back Testoor's number, 0 for yes and 1 for no.

If you come from chapter 14, you are in the folder and its repository exists: pass over the next four commands, and check that `git diff` prints nothing. If not, prepare the shop.

```run
> cd shop-python
```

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

## The first proposal

The shop wants to give discounts: 10 per cent less for a good customer. An agent adds the function at the end of `prices.py`.

```save shop-python/shop/prices.py
def total(prices):
    return sum(prices)


def largest(prices):
    return max(prices, default=0)


def average(prices):
    if not prices:
        return 0
    return round(total(prices) / len(prices), 2)


def discount(prices, percent):
    return round(total(prices) * (100 + percent) / 100, 2)
```

`round(…, 2)` keeps two decimals. Read the last line once more if you like, then ask the program for its opinion.

```run
> python check_change.py
KEPT        tests/test_average.py  1 stops: 2 kept  …
KEPT        tests/test_desk.py  1 stops: 1 kept  …
KEPT        tests/test_largest.py  1 stops: 2 kept  …
…
  claims: 5 kept, 0 diverged, 0 unreached, 0 unjudged
…
  evidence: NOT MET -- shop.prices.discount is named, below the floor's min_grade exemplified; …
…
exit 1
```

Five claims, all true, and the answer is no. The reason is written: `discount` is `named`, so no test runs it. A tool that only counts the tests that pass would accept this change.

## The second proposal

You send the reason back to the agent, and it writes a test.

```save shop-python/tests/test_discount.py
from shop.prices import discount


def test_ten_per_cent_less():
    assert discount([4, 10, 6], 10) == 18
```

Did you check the claim? The total is 20, ten per cent of it is 2, and 18 remain. The claim is right.

```run
> python check_change.py
…
DIVERGED    tests/test_discount.py  1 stops: 0 kept, 1 diverged  …
    diverged  test_discount  …
        diverged  test_ten_per_cent_less
            expected: the comparison to be true
            got:      assert 22.0 == 18
…
  evidence: NOT MET -- 1 claim diverged; …
…
exit 1
```

The good customer pays 22 in place of 20! The function adds the ten per cent that it should take away. The mistake was there from the first proposal, in a line that is easy to read too fast. The first no asked for a test, and the test found the mistake.

Correct the sign, and ask a third time.

```save shop-python/shop/prices.py
def total(prices):
    return sum(prices)


def largest(prices):
    return max(prices, default=0)


def average(prices):
    if not prices:
        return 0
    return round(total(prices) / len(prices), 2)


def discount(prices, percent):
    return round(total(prices) * (100 - percent) / 100, 2)
```

```run
> python check_change.py
…
  claims: 6 kept, 0 diverged, 0 unreached, 0 unjudged
…
  evidence: met -- 6 kept, 0 diverged, 0 unreached, 0 unjudged, …
…
exit 0
```

`met`: the demand is satisfied, and the change can join the program. Give it to Git, with its test.

```run err
> git add shop tests
```

```run err
> git commit -m "Discounts"
…
```

## Who types the command?

At first, you do, before you share your work. It is a good habit, and like every habit it is forgotten on the day when everybody is in a hurry.

So most teams give the command to a **server**, a computer that works for the whole team. When somebody proposes a change, the server runs `check_change.py` on it and reads the number at the end. With 0, the change may join. With 1, it waits. The sites where teams keep their repositories, GitHub for example, offer such a server.

The rule is then the same for a person and for an agent, on a quiet Monday and on the evening before a delivery.

> A rule that a machine checks does not depend on who is tired.

## What stays with you

The command knows that the claim about `discount` is true. It does not know whether a good customer should pay 18, or whether 10 per cent is a good idea. Read the claims of each change: they are short, they are written in words, and they say what the shop will do.

Choose the demand too. `exemplified` for all changes is severe for an old program with few tests. You can begin with `observed`, which asks only that a test runs the function, and go up later. It is one word to change in `check_change.py`.

## What to remember

- First day: run what you have, change nothing, and keep the record.
- First weeks: write tests where a mistake costs most.
- At each change: one command, the same for people and for agents. It says no when a changed function has no test.

## Try it yourself

Be the agent. In `shop/desk.py`, change the words of the receipt: `the largest is` in place of `largest`. Before you run `check_change.py`, write down its answer, and the name of the function that it will give.

You should read `NOT MET`, with `shop.desk.receipt`. If you read another function, a change from before is not in Git, and `git diff` shows it. Now write the test that the receipt has waited for since the introduction, and make the answer `met`.

Your program can now say no to a change. But somebody must also say yes to the whole program, on the day when it goes to the customers. That person does not read code, and the next chapter is for them.
