---
id: a-seed-for-every-random-choice
part: 5
number: 24
title: A seed for every random choice
subject: the seed of a test
says: "A program that chooses at random computes each choice from a starting number, called a seed; a test that gives the same seed gets the same choices on the same system, and so the same run."
stage:
  built: "Testoor's clock file gives a test written in Haro the function Seed(), which seeds Haro's random choices and prints the line that Testoor keeps as the test's seed in its record of the run (base/testoor/testoor_clock.haro); in Softanza's library, Seed() seeds the library's generators and the engine's together; every run of this chapter"
  designed: "in Testoor, a model's reply written in the test as the seed is (the plan for Testoor on Haro, phase 8)"
  next: "the same choices from the same seed on every system, as Testoor's core gives Softanza's library with a generator of its own, where the clock file uses Haro's Random()"
status: draft
---

This chapter is about the seed of a test. I show how a test written in Haro, the programming language of Softanza, the platform of this book's programs, writes down with `Seed()` the number from which a program's random choices start, and gets the same choices at every run. A program that throws dice gives other throws at each run, and a test, a small program that checks the results of another, cannot claim a throw that it cannot foresee, unless the run starts from a number that the test wrote down.

## What is usually done

Programming languages give their random choices a starting number. In Python, a programming language, `random.seed(7)` sets it; in Java, `new Random(7)` makes a generator, a part of the program that makes the choices, that starts from 7. Programmers who test such a program write the seed in the test. Some testing tools choose a seed for each run and print it when a test fails, so that the failure can be made again: pytest-randomly, an addition to pytest, a testing tool for programs written in Python, prints the seed it used at the top of every run.

## The principle of this chapter

**A program that chooses at random computes each choice from a starting number, called a seed; a test that gives the same seed gets the same choices on the same system, and so the same run.**

::: figure ch24-seed
Random choices from a test's seed are the same at every run on one system.
:::

## Before the first command

The commands run in the folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as that chapter shows. They use the program of the folder `dice` (chapter 22) and the clock file of Testoor, this book's testing framework, in the folder `testoor`: the file whose functions set what a program reads from outside itself, the time and the random choices; you save new files in a folder `chance`. Type each command after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## The same seed, the same throws

The program of the folder `dice` throws two dice with `Throw()`, and adds them: `Die()` is `1 + Random(5)`, and `Random(5)` is Haro's own function that chooses at random a whole number from 0 to 5. Each choice of Haro's `Random()` is computed from the one before, starting from a seed. `Seed(7)` sets that seed to 7: `Seed()` is a function of the clock file of Testoor, this book's testing framework, `testoor_clock.haro`, a file of Haro whose functions a test calls to set the time and the random choices that a program reads.

Save a short program that throws twice from the seed 7, twice from the seed 8, and once more from the seed 7. `load` brings in the code of another file, here the program, and `print` writes a line.

```save chance/seeds.haro
load "../dice/dice.haro"

Seed(7)
print Throw()
print Throw()
Seed(8)
print Throw()
print Throw()
Seed(7)
print Throw()
```

Which throws do you expect after the second `Seed(7)`? Run it with `haro`, the program that runs a file written in Haro.

```run
> haro chance/seeds.haro
[testoor seed 7]
7
9
[testoor seed 8]
6
12
[testoor seed 7]
7
```

Read it line by line.

| The line | What it says |
|---|---|
| `[testoor seed 7]` | the line that `Seed(7)` prints, for Testoor to read |
| `7`, `9` | the first two throws from the seed 7 |
| `[testoor seed 8]`, then `6`, `12` | another seed, other throws |
| `[testoor seed 7]`, then `7` | the seed 7 again, and the first throw is again 7 |

Haro's `Random()` comes from the standard library of the language C, on which Haro's runtime is built and which differs from one system to another: these throws are those of the operating system on which this book was run, Windows, and another, such as Linux, can give others from the seed 7. On one operating system, the seed decides the sequence of choices: the same seed gives the same choices, in the same order.

## A test with its seed

A test that names its seed can claim the throws. Save one. `Scenario` opens a step of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected; they come from `narrated.haro`, in the folder `first-test`.

```save chance/throws_narrated.haro
load "../dice/dice.haro"
load "../first-test/narrated.haro"

Scenario("Two throws from the seed 7")
Seed(7)
Then("the first throw is 7", Throw(), 7)
Then("the second is 9", Throw(), 9)
```

Run it with Testoor. `testoor walk chance` runs every test of the folder, and `--prose` asks for Testoor's account of the run as text for a person. In what Testoor prints, `(… s)` is a time in seconds, and `…` alone on a line stands for lines left out.

```run
> testoor walk chance --prose
KEPT        chance/throws_narrated.haro  1 stops: 2 kept  (… s)
…
exit 0
```

`KEPT`, on the line of a test, says that it ran to its end with each of its claims true; `1 stops` counts the steps of the test, which Testoor calls stops, and `exit 0` is the number that Testoor gives at its end when no claim had another result (chapter 16). Run it again: the same. Testoor also keeps the seed that a test writes down in its record of the run, in JSON, a format of text for data (chapter 16); `--json` asks for that form, and `…` stands for the parts of the line left out.

```run
> testoor walk chance --json
…"file":"chance/throws_narrated.haro",…"seed":7,…
```

`"seed":7` is the seed that the test named, read from the line `[testoor seed 7]`. A person who reads the record knows how to make the same run again.

## A run with no seed

What does a program throw when nobody sets a seed? Save one that throws three times.

```save chance/no_seed.haro
load "../dice/dice.haro"

print Throw()
print Throw()
print Throw()
```

Run it, wait a few seconds, and run it again.

```run
> haro chance/no_seed.haro
…
```

Compare the two runs on your screen. When no seed is written down, Haro takes its starting number from the time at which the run begins, counted in whole seconds: two runs a second or more apart start from different numbers, and so almost always throw differently; two runs started within the same second throw the same. Nothing in the program or in a test says from which number a run started. Chapter 26 shows how Testoor lists a test that reaches chance and sets no seed.

## The choices of the design

A test that chooses at random does not run without saying from which number. `Seed()` prints the seed, and Testoor keeps it in the record of the run, beside the claims: a failure found with the seed 7 is found again with the seed 7.

Testoor does not count the same throws at two runs as proof that a test controls chance. Two runs started a moment apart can agree, because Haro took the same starting number from the time both times; Testoor counts a test as controlling chance when the test itself names the seed.

## The tests behind this chapter

What this chapter says of the seed is checked by the test of the clock file in Softanza's library, the collection of ready-made code that holds Testoor's code, `base/test/testoor/testoor_clock_face_narrated.haro`: the same seed gives the same three random numbers. Its 25 claims were all true on 2 December 2026, at commit cf49a1eca, judged by Testoor. Testoor's core, the main part of its program, checks the same for the tests written with Softanza's library: "a seed names the draw: the same seed picks the same tick, anywhere", a tick being one step of the clock of chapter 23; all 188 of its tests passed at commit b707d1d8e.

## Where the usual way is better

A testing tool that chooses a new seed at each run, and prints it, tries other choices every day: a run with the seed 7 never tries the choices of the seed 8. A test that writes down one seed repeats one run of choices; it shows that run, and the others are left to tests that try many inputs, which Part VI shows. And the clock file's choices come from Haro's `Random()`, which differs from one system to another: the seed 7 gives the same throws on one system, and can give others on another. Testoor's core gives Softanza's library a generator of its own, the same everywhere.

## What is built, what is designed

Built, and used by the runs above: Testoor's clock file gives a test written in Haro the function `Seed()`, which seeds Haro's random choices and prints the line that Testoor keeps as the test's seed in its record of the run. In Softanza's library, `Seed()` seeds the library's generators and those of its engine, the fast part of its code, together. The runs of this chapter show the clock file at work.

Designed means that a document describes a thing before its code is written. A model's reply, the text that an AI model gives back to a program, written in the test as the seed is, is designed: the eighth step of the plan for Testoor on Haro, a document of Softanza's library.

The same choices from the same seed on every system, as Testoor's core gives Softanza's library with a generator of its own, is the next thing to build for the clock file, which uses Haro's `Random()`.

## Try it yourself

Change `throws_narrated.haro` to the seed 9. Its throws are not on this page: find them first with `seeds.haro`, changed to the seed 9, then write the two claims, and run the test.

Then a question for you: `Die()` gives `1 + Random(5)`. Over many throws from many seeds, does each face of a die come up as often as the others? Write a program that throws a die 6,000 times from one seed and counts each face, and say what you would have to change to be sure of your answer.

The next chapter writes into a test, before it runs, the moments when a run is interrupted.
