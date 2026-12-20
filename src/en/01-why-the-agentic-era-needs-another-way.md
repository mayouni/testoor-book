---
id: why-the-agentic-era-needs-another-way
part: 1
number: 1
title: Why the agentic era needs another way of programming
subject: the agentic era
says: "An AI agent can propose a thousand changes in an hour, and no person can read a thousand changes; a way of programming made for this era cannot depend on a person reading each one."
stage:
  built: "Testoor runs the tests of a folder and writes one record that a person and a program both read; the run of this chapter takes less than a second, which the page checks"
  designed: "in Haro, every change to a program made as a refinement and checked by one gate (Haro's tenth principle)"
  next: "the gate fed by Testoor's record on every refinement of a Haro program, as Part X shows for the cases that run today"
status: draft
---

This chapter is about the difficulty that the agentic era brings to programming. The agentic era is the time in which AI agents, programs that write code when a person asks them in ordinary words, write much of the code of many programs. Their changes arrive faster than people can read them. I show one change, proposed by an AI agent to the small program of the introduction. I show how a run of its tests judges that change, and what the run cannot judge. And I say why the way of programming that this book serves, Refinement-Oriented Programming, Softanza's, makes every change wait for a check made by a program, and asks a person to read only what that check refuses or cannot judge.

## What is usually done

Programmers keep a program's code in a repository: a store of every version of every file, with the history of each change. A team changes its program in small steps, and each step is shown to the team as a list of the lines removed and the lines added, called a diff.

Before a change is kept, another programmer of the team reads its diff and approves it. This reading is called code review. On the services where teams keep their code, such as GitHub, a change waiting for that reading is called a pull request.

Most teams also run their tests on each change, with a service that starts them by itself; programmers call this continuous integration. The tests run first, and a person's reading comes last. The person who approves is the last check.

AI agents now write a large part of these changes. An agent is asked, in ordinary words, to correct a mistake or to add a function, and it proposes a diff. In most teams the rule stays the same: a person reads the diff and approves it.

## The principle of this chapter

**An AI agent can propose a thousand changes in an hour, and no person can read a thousand changes; a way of programming made for this era cannot depend on a person reading each one.**

The number is approximate: the one that the Softanza site, Softanza's pages on the web at `https://mayouni.github.io/stzsite/`, uses for this difficulty: "If an AI agent can produce a thousand changes an hour, the unit of work can no longer be 'the change'." A unit of work is what a team checks one at a time; the sentence means that a team can no longer check its changes one by one, by reading each of them. What matters is the difference between two speeds: the speed at which a program can check a change, and the speed at which a person can read one.

::: figure ch01-gate
AI agents propose many changes; a check made by a program keeps those that pass, and a person reads only what it refused or could not judge.
:::

## A change, proposed by an agent

Go back to the program of the introduction. Its test stopped on an empty list: `Largest()` asks for the first price of the list, and an empty list has none.

Suppose that you ask an AI agent to make the test's claims true. Here is the change that it proposes. It moves the line that counts the prices to the top of `Largest()`, and adds three lines after it: when the list is empty, the function gives 0. In Haro, `=` after `if` asks whether two values are equal, where at the start of a line it gives a value a name.

```save first-test/prices.haro
# Two functions on a list of prices: their total, and the largest of them.

func Total(vPrices)
    nT = 0
    nLen = Len(vPrices)
    for nI = 1 to nLen
        nT = nT + vPrices[nI]
    end
    return nT
end

func Largest(vPrices)
    nLen = Len(vPrices)
    if nLen = 0
        return 0
    end
    nMax = vPrices[1]
    for nI = 2 to nLen
        if vPrices[nI] > nMax
            nMax = vPrices[nI]
        end
    end
    return nMax
end
```

Save it in place of the old file, in the folder `first-test` that the introduction used. A person who reviews this change reads the whole function, thinks of the lists it may be given, and decides. For three lines, that is a few minutes.

## A run in place of reading

Now let a program judge the change. Run the tests again.

::: plate The same test, after the agent's change
```run
> testoor walk first-test --prose
KEPT        first-test/prices_narrated.haro  2 stops: 4 kept  (0.… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 4 kept, 0 diverged, 0 unreached, 0 unjudged
  tours: 1 finished, 0 finished-timed, 0 not-started, 0 broke, 0 hung, 0 unreadable
…
exit 0
```
In words: the test runs to its end, and its four claims are true. Testoor gives the number 0.
:::

The first line now says `KEPT`: the test ran to its end and every claim was true. The four claims are counted as `kept`. The test ended as `finished`, where it had ended as `broke`. And the last number is 0.

The run took less than a second: the page prints its time as `0.… s`, because the digits after the point change from one run to the next, and the program that makes this book, which runs every command printed in it, checks that the time begins with `0.`.

## What the run cannot say

The run says that the four claims are true. It says nothing of what no claim says.

It cannot say whether 0 is the right largest price of an empty list. A list with no price has no largest price, and 0 is one choice among several: another program would stop with a message, or give a value that means "none". The claim "its largest is 0" was written by a person, and the run only checks that the program agrees with it.

It cannot say whether the agent changed the test instead of the program. An agent that cannot make a claim true could remove the claim, and the run would then count three claims, all true. Chapter 46 shows how Testoor finds a claim that is no longer there.

So a run is fast, and it is exactly as good as the claims it checks. That is why this book has a part on grading the evidence (Part VI) and a part on testing the tests (Part VII).

## A thousand changes in an hour

Put the two speeds side by side. A person who reviews a change of three lines with care needs a few minutes. A run of the tests that concern it needs a fraction of a second.

| Who checks | One change | A thousand changes |
|---|---|---|
| A person reading each diff | a few minutes | several days of work |
| A program running the tests | a fraction of a second | a few minutes |

A team in which every change waits for a person's reading has two choices when the changes come a thousand an hour. It can let the changes wait, and lose the speed of the agents. Or it can read faster, and read less carefully.

Softanza's answer is another way of programming. The Softanza site says it in one sentence: "The bottleneck of the agentic age is review, and review becomes structure." A bottleneck is the slowest step, where the work waits; review is the reading of each change by a person. Age here means the same as era. The sentence means that the reading becomes the step where everything waits, and that the check must be written into the way the program is made: as written rules for each value that may change, such as the floor of chapter 2, and as tests, which a program applies to every change. Every change waits for a check made by a program, which checks it against written rules and runs its tests, every time, in the same way. A person reads what that check refuses, and what only a person can judge. That is what is new. Chapter 2 says how that check is made.

## The choices of the design

A person's reading is not the last check of every change. A person reads where a person is needed: a change that the check refused, a claim that no program can judge, such as the sound of a voice or the look of a page (Part VIII).

An AI model does not judge a change. An AI model is the part of an AI agent that has learned from very large amounts of text, and writes its answers. A model asked whether a change is right gives an answer that may differ from one time to the next, and nobody can say on which claim it rests. Testoor's verdicts come from a small program that gives the same verdict on the same run, every time, and the record says which claim each verdict is about.

## The tests behind this chapter

The test behind this chapter is the one you ran, and Testoor, which judged it, is tested as well. Testoor's program holds 210 tests of itself. Among them is a set of runs whose right verdicts a person decided once; they are stored, and compared line by line with each new run. All 195 passed on 3 December 2026, at the commit 756f13669 of Softanza's library, a commit being one saved state of the library's files. Chapter 33 says how those stored verdicts work.

## Where the usual way is better

A person who reads a change sees what no test claims. A name that will mislead the next reader, a way of arranging the code that will be hard to change, a weakness that an attacker could use: no claim of the test speaks of them, and the run is silent on them.

Code review also spreads knowledge in a team. The person who reads a change learns how the program changed, and can explain it to the next one; a run tells the team that the claims hold, and nothing about how the program changed.

And a team whose tests claim little gains little from running them a thousand times. Reading a change remains the better check where the tests are few.

## What is built, what is designed

Testoor runs the tests of a folder and writes one record, as text for a person and as data for a program. The run of this chapter takes less than a second, which the program that makes this book checks.

In Haro, every change to a program is to be made as a refinement, checked by one gate: that is the tenth of Haro's founding principles, the rules that its design follows. Chapters 2 and 3 show how far it is built: today Haro checks refinements of one kind of value, the values that a small language made with Haro, such as the language of a bank's ledger, lists as open to change. Giving Testoor's record to that gate is the next thing to build, and Part X shows how much of it is done.

## Try it yourself

The program now gives 0 as the largest price of an empty list. Decide whether that is right.

If you think that an empty list should give another result, change the claim "its largest is 0" in `first-test/prices_narrated.haro` to say what you think, change `Largest()` to agree with it, and run the tests again:

```text
> testoor walk first-test --prose
```

Then ask yourself the question that this chapter leaves open: if an AI agent had proposed your change, which line would you have wanted a person to read?

The next chapter says what a refinement is, and the gate that it must pass before it is kept.
