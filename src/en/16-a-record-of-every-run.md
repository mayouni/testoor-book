---
id: a-record-of-every-run
part: 3
number: 16
title: A record of every run, and of what did not run
subject: the record of a run
says: "Each run writes one record in two forms, a text for a person and a file for a program or an AI agent; it gives two numbers, how many tours a team of programmers has and how many ran, lists each tour that did not run with the reason, and, because Testoor is often started by another program, such as one that checks every change, it ends by giving that program one number: zero when no claim was false and every tour ran to its end, one otherwise, and two when Testoor itself could not run."
stage:
  built: "Testoor writes the record of each run as text or as JSON, as asked, counts the tests in its scope and the tests it ran, names each test that did not run to its end or did not run at all, stops a test at its deadline, and ends on 0, 1 or 2; every run of this chapter; in Softanza's library, a gate whose stage of evidence runs a program's tests on each change and reads their record"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "a reason written beside each test that a team leaves out, in the list of tests that Testoor reads"
status: draft
---

This chapter is about the record that Testoor, this book's testing framework, writes at the end of each run. A test is a small program that runs another program and checks its results. Each result that a test expects is a claim, and a tour is Testoor's word for a test as it runs it. The record says what the run counted, what it found, and, at its end, one number.

A person reads the record, and so does a program. A team of programmers changes its program often, and a program often checks each change before the change is kept in the team's program: it starts Testoor, reads the record, and keeps the change only when the record allows it. An AI agent, a program that writes and changes code for a person, reads the record in the same way.

I read a record line by line, on tests written in Haro, the programming language of Softanza, the platform that this book's programs are built with. Then I show a test that never ends, tests that did not run, and a run that Testoor refuses.

## What is usually done

Most testing tools, such as pytest for programs written in the language Python, end a run with a summary: the number of tests that passed, failed and were skipped, and the time taken. They also give the program that started them a number, called an exit code, which a program gives when it ends. Most tools give 0 when every test passed, and another number otherwise.

Two things are often missing. A test that never ends keeps the tool waiting. The program that started the tool, such as a program on another computer that checks each change, stops the whole run after a time limit, and the summary is then not written. And the summary counts the tests that the tool found: a test that it did not find is not in the count, and the summary does not name it.

## The principle of this chapter

**Each run writes one record in two forms, a text for a person and a file for a program or an AI agent; it gives two numbers, how many tours a team of programmers has and how many ran, lists each tour that did not run with the reason, and, because Testoor is often started by another program, such as one that checks every change, it ends by giving that program one number: zero when no claim was false and every tour ran to its end, one otherwise, and two when Testoor itself could not run.**

Four things, then: one record, in two forms; two numbers, the tests owned and the tests run; one list, of the tests that did not run; and one number at the end.

::: figure ch16-record
Each run writes one record in two forms, gives two numbers and the list of what did not run, and ends with 0, 1 or 2.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, where Haro keeps its examples, with this book's examples copied into it. One of them is the folder `first-test`, which holds the introduction's program and its test. Haro and Testoor must be on your computer (chapter 9). Open a command window in the working folder, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's files that it used: a commit is one saved state of a collection of files.

## The record, line by line

Save a test with two claims on totals, in a folder `record`. Its first two lines load, that is, bring in, the introduction's program and `narrated.haro`, the file of the functions that write a test (chapter 9); `..` means the folder that holds this one. `Scenario` opens a step, and `Then` makes a claim: its text, the result that the program gives, and the result expected.

```save record/totals_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Two totals")
Then("the total of 4, 10 and 6 is 20", Total([4, 10, 6]), 20)
Then("the total of no price is 0", Total([]), 0)
```

Run the folder. `testoor walk record` runs every test of the folder `record` whose name ends in `_narrated.haro`, and `--prose` asks for the record as text. In what Testoor prints, `…` stands for what changes from one run to the next, such as a time in seconds.

```run
> testoor walk record --prose
KEPT        record/totals_narrated.haro  1 stops: 2 kept  (… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  tours: 1 finished, 0 finished-timed, 0 not-started, 0 broke, 0 hung, 0 unreadable
  wall: … s, by testoor
  skipped by name: 0
exit 0
```

What does each line say?

| The line | What it says |
|---|---|
| `KEPT record/totals_narrated.haro 1 stops: 2 kept (… s)` | one line for each test: its verdict, `KEPT` when each of its claims was true; its file; its steps, which the record calls stops; its claims; and the seconds it took |
| `owned 1 tours, run 1` | two numbers. Owned counts the tests in the run's scope, that is, the tests that the team asked the run to cover: here every test of the folder. Run counts the tests that Testoor started. They count different things, and Testoor never adds them |
| `claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged` | the claims of the whole run, counted by verdict: true, different, not reached, could not be judged (chapter 13) |
| `tours: ...` | the tests, counted by how they ended |
| `wall: … s, by testoor` | the time of the whole run, as a clock on the wall measures it, and who started it: a run of `testoor walk` names Testoor itself |
| `skipped by name: 0` | the tests that the team named to be left out of the run |
| `exit 0` | the exit code, the number that Testoor gives at the end |

The line `tours:` has six words. `finished` counts a test that ran to its end, and `broke` a test that stopped because the program stopped with an error (chapter 13). `finished-timed` counts a test that ran to its end and printed the line `[testoor end timed]`, by which a test says that it measured how long it took. `not-started` counts a test that never started; Testoor gives it only for a language whose messages of refusal it is told how to read, and counts a Haro test that Haro refuses as `broke`. This chapter shows the last two words, `hung` and `unreadable`.

The same record, as data for a program, is written in JSON, a way of writing data as text that programs read easily (chapter 8). Ask for it with `--json`. Here is its beginning, with `…` for the parts left out.

```run
> testoor walk record --json
{"testoor":"logbook","kind":"run","by":"testoor","root":"record",…"exit":0,"owned":1,"run":1,…"claims":{"kept":2,"diverged":0,"unreached":0,"unjudged":0},…
```

The same numbers, each under a name: a program reads `"exit":0`, `"owned":1` and `"run":1` without reading a sentence. Logbook is Testoor's name for the record of a run.

## A test that never ends

Save a test that waits forever, in a folder `waits`.

```save waits/waits_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("A total that waits")
nWait = 0
while nWait >= 0
    nWait = nWait + 1
end
Then("the total of 4 and 6 is 10", Total([4, 6]), 10)
```

`while` repeats the lines up to its `end` for as long as what follows it is true, and `>=` asks whether a number is larger than or equal to another. `nWait` starts at 0 and only grows, so the lines repeat forever, and the claim after them is never checked. A test written by a team waits in the same way when, for example, it waits for a message from another computer that never comes.

Give the test a deadline. `--start 3000` gives it 3000 milliseconds, three seconds, to print its first line, and `--timeout 3000` three seconds more after that line. A test still running at its deadline is stopped by Testoor. Without these two options, `testoor walk` waits twenty minutes for a first line, and ten minutes more after it. In what Testoor prints, `seed …` is a starting number for random choices, which chapter 24 explains and this test does not use.

::: plate A test stopped at its deadline
```run
> testoor walk waits --prose --start 3000 --timeout 3000
HUNG        waits/waits_narrated.haro  1 stops: 0 kept, 1 unreached  seed …  (… s)
    unreached  A total that waits  (… s)
        unreached  the total of 4 and 6 is 10
owned 1 tours, run 1 (two figures, never summed)
  claims: 0 kept, 0 diverged, 1 unreached, 0 unjudged
…
exit 1
```
In words: Testoor stopped the test at its deadline, named it `HUNG`, and counted its claim as not reached; the record was written, and Testoor ends with the number 1.
:::

`HUNG` is the record's word for a test that Testoor stopped because it did not end in time. Under it, Testoor names the step and the claim that the run did not reach. In a folder of many tests, it then goes on to the next test.

## Tests that did not run

Testoor can also be given a team's list of its tests, in a file called a manifest, written in JSON. In JSON, braces `{ }` hold one record, brackets `[ ]` hold a list, and each pair `"name":value` is one part of a record. Save this manifest in the working folder.

```save team.json
{"run":{"by":"a person","root":"checks","topic":"prices"},
 "skipped":["checks/prices_slow_narrated.haro"],
 "tours":[{"file":"checks/prices_test.rb","readable":0}]}
```

`run` says who starts the run, `by`, and gives it a folder, `root`, and a topic, `topic`. `tours` lists the tests that the team owns, here one: a test written in Ruby, another programming language. `"readable": 0` says that the test cannot be read or started here. `skipped` names the tests that the team leaves out of this run, here a slow test. `testoor run` runs the tests of a manifest.

::: plate A test owned and not run, and a test left out
```run
> testoor run team.json --prose
UNREADABLE  checks/prices_test.rb  0 stops: 0 kept  (… s)
owned 1 tours, run 0 (two figures, never summed)
  claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged
  tours: 0 finished, 0 finished-timed, 0 not-started, 0 broke, 0 hung, 1 unreadable
  wall: … s, by a person
  skipped by name: 1
    checks/prices_slow_narrated.haro
exit 1
```
In words: Testoor owns one test and ran none. It names the test it could not run, `UNREADABLE`, and the test left out by name.
:::

Now the two numbers differ: `owned 1 tours, run 0`. Testoor counted the test in Ruby as owned, did not run it, and named it `UNREADABLE`. The slow test is listed under `skipped by name`, and is not counted as owned: the team took it out of the run's scope, and the record names it.

Each test that did not run to its end is named with the reason: `BROKE`, it stopped with an error; `HUNG`, it did not end in time; `UNREADABLE`, Testoor could not read or start it; and, under `skipped by name`, the team chose to leave it out.

## Exit codes 0, 1 and 2

A program that checks every change before it is kept starts Testoor and reads, first, the exit code that Testoor gives when it ends. Testoor prints it as the last line of the text, after the word `exit`, and writes it in the JSON as `"exit"`.

| The number | When |
|---|---|
| 0 | no claim had a different result, and every test ran to its end |
| 1 | a claim had a different result; or a test stopped, did not end in time, or did not run; or a test gave different verdicts when it was run twice, as a test can when it depends on the time or on chance (Part V) |
| 2 | Testoor itself could not run: when it is given a run that it cannot make, it says why after the word `REFUSED` |

The runs above ended with 0 and with 1. Here is 2: there is no folder `nowhere`.

```run
> testoor walk nowhere --prose
REFUSED: no such root: nowhere (FileNotFound)
exit 2
```

Testoor refuses the run, and prints why: no such root, that is, no such folder. `FileNotFound` is the name of the error: no file or folder has that name.

## The choices of the design

A test that never ends does not stop the run. Testoor stops the test at its deadline, names it `HUNG`, and writes the record of every test, the one that did not end among them.

Testoor does not add the two numbers, the tests owned and the tests run, or print one as a share of the other. The record prints both, and says that they are never added.

No test that did not run is left out of the record. A test that Testoor could not read or start is counted as owned and named, and a test that a team leaves out is named. A count of the tests that passed, beside no count of the tests that did not run, says more than it knows.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. A test of Testoor's core, the main part of its program, checks that "a tour that cannot be read is named and not run; a refused run walks nothing": a test that cannot be read is named and not run, and a run that Testoor refuses runs no test. Others check the deadlines: a test that does not end in time is stopped at its deadline, and a test that prints nothing before its start deadline is counted as hung. Testoor's stored verdicts and stored records are runs whose right verdicts and records a person decided once, and which each new build of Testoor, each new version of its program, must write again exactly. They hold a test that never ends, a test that cannot be read, a run whose tests stopped, did not end or did not run, and a run that Testoor refuses, in both forms of the record. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

A summary of three numbers, passed, failed and skipped, is shorter to read than the six lines of Testoor's summary.

And a test that pytest skips carries its reason, written beside it in the test, as in `@pytest.mark.skip(reason="too slow")`, and printed when asked. Testoor's manifest names a test left out by the team, and the reason stays with the team.

## What is built, what is designed

Testoor writes the record of each run as text or as JSON, as it is asked. It counts the tests in the run's scope and the tests it ran, names each test that did not run to its end or did not run at all, stops a test at its deadline, and ends with 0, 1 or 2. The runs of this chapter show it.

A gate is the check that a change to a program must pass before it is kept (chapter 2). Softanza's library has one: its last stage, the stage of evidence, runs the program's tests on the program as the change would leave it, and reads their record. Part X shows it at work. In Haro, one gate over every change of a program is designed: it is Haro's tenth principle, one of the principles that Haro is designed on (chapter 2).

A reason written beside each test that a team leaves out, in its manifest, is the next thing to build.

## Try it yourself

Run the folder `waits` again with deadlines of one second, then of ten. Then decide how long a test of yours should be allowed to run before Testoor calls it hung, and what a team should do with a test that Testoor calls hung twice.

And add to `team.json` a second test left out by name. Decide what reason you would give for it, where a team should write that reason, and who should read it.

The next chapter starts Testoor on a test written in another programming language, and shows that a person, a program and an AI agent read the same record.
