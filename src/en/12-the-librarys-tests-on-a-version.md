---
id: the-librarys-tests-on-a-version
part: 2
number: 12
title: The library's tests, run on a version made from it
subject: a library's tests, inherited
says: "A version made from Softanza's library, such as an older release of it or a copy that a team has changed, should keep every claim that the library's own tests make; Testoor copies those tests, changes in each copy only the lines that load the library, so that they load the version instead, runs the copies as tours, and lists each claim that was true for the library and is different for the version, so nothing is tested against a false copy of the library."
stage:
  built: "Testoor copies a library's tests, makes each copy load a version of the library in place of the library, runs them, and compares their record with the library's, claim by claim; every run of this chapter"
  designed: "the record of the comparison read by the gate of Part X"
  next: "the same comparison made at the gate, before a refinement of a library is kept"
status: draft
---

This chapter is about a question that teams which build on a library meet: when a team changes its own copy of a library, which claims of the library's tests does the copy still keep? A library is a collection of ready-made code that programs are built with, such as Softanza's library; a test is a small program that runs another one and checks its results, and each result it expects is a claim. I show a small library with its own test, a copy of it that a team changed, and Testoor, the testing framework of this book, running the library's own test on the copy, then comparing the two results claim by claim. Three words first: a version made from a library is a copy of it, older or changed; a release is a version of a program given to the people who use it; and a tour is Testoor's word for a test as it runs it.

## What is usually done

A team of programmers that uses a library, and needs it to behave a little differently, often makes a copy of it, called a fork, and changes the copy. From then on, the team tests its own program, and trusts that the rest of the library still works as before.

To test its program without the real library, a team often writes a small stand-in: a program that pretends to be the library and gives prepared results, which programmers call a mock. The tests then run against the stand-in, which gives the results that its author expected from the library, and not what the library, or the team's copy of it, really does.

The library's own tests, written by the people who made it, stay in the library's repository, the place where its files are kept with their history. Teams seldom run them on their copy.

## The principle of this chapter

**A version made from Softanza's library, such as an older release of it or a copy that a team has changed, should keep every claim that the library's own tests make; Testoor copies those tests, changes in each copy only the lines that load the library, so that they load the version instead, runs the copies as tours, and lists each claim that was true for the library and is different for the version, so nothing is tested against a false copy of the library.**

In short: Testoor copies the library's tests, changes the lines that load the library, runs the copies, and compares the claims one by one. The three steps below show each action.

::: figure ch12-version
The library's own tests are copied, their load lines changed, and run on a version; Testoor lists each claim that the version no longer keeps.
:::

## A library and its test

Here is a small library, in a folder `shelf` of this book's examples: the two functions of the introduction, `Total()` and `Largest()`, written in Haro, Softanza's programming language, with one addition, lines 14 to 16: this library decided that the largest price of an empty list is 0.

```file shelf/prices.haro
```

You need not read every line: `Total()` adds the prices of a list, and `Largest()` finds the largest. And here is the library's own test, beside it in the same folder. It brings in the library and the file of the four functions that write a test, `Scenario`, `Given`, `When` and `Then`, in `narrated.haro`, which is in the folder too; this test uses `Scenario` and `Then`. Each `Then` makes a claim: its text, the result that the library gives, and the result expected. The last claim is on the library's decision.

```file shelf/prices_narrated.haro
```

## A team's copy

A team copied the library, and changed that decision: for them, an empty list has no largest price, and the function gives -1. Here is their copy, in a folder `my-shelf`. Only its first line and line 15 differ from the library.

```file my-shelf/prices.haro
```

Does the team's copy still keep the library's claims? Three steps answer, and Testoor makes each one. They are typed in a command window, the window in which a program is started by typing its name; in this book, a command is printed after the sign `>`, which is not typed.

## First, the record of the library

Run the library's test on the library, and save its record, the data that Testoor writes about a run, in a file. `walk` runs every test of a folder, here `shelf`. The second `>`, at the end of the command, is typed: it sends what the command prints into the file `library.json`, so that the record is written there and not on the screen.

```run
> testoor walk shelf > library.json
```

The screen stays empty: the record is in the file.

## Second, the test on the copy

Now ask Testoor to copy the library's tests and make them load the team's copy.

::: plate The library's test, copied to run on the team's copy
```run err
> testoor inherit shelf --subject my-shelf/prices.haro --into shelf-on-mine --library prices.haro
testoor inherit: 1 tour(s) copied into shelf-on-mine, 1 with their load of prices.haro made a load of my-shelf/prices.haro; 2 other file(s) copied
```
In words: Testoor copied the library's one test into a new folder, `shelf-on-mine`, and in that copy changed the lines that load `prices.haro` so that they load the team's copy. It copied the two other files of the folder, the library and `narrated.haro`, as they are.
:::

Read the command. `inherit` is the command that makes the copy. `shelf` is the folder of the library's tests. `--subject` names the version to test, the team's copy. `--into` names the new folder. And `--library` names the file that the tests load as the library, so that Testoor knows which lines to change. Testoor says how many tests it changed: one.

Here is the first line of the copied test, the line that Testoor changed.

```file shelf-on-mine/prices_narrated.haro 1-1
```

Every other line is the library's own: the claims, their texts, their expected results. Run the copy, and save its record in a second file.

```run
> testoor walk shelf-on-mine > version.json
```

## Third, the two records compared

Now compare the two records, claim by claim. Testoor answers in two parts: one long line of data for a program, then one line for a person. Read the last line first.

::: plate The library's claims, compared on the library and on the team's copy
```run err
> testoor inherited library.json version.json
{"testoor":"inherited",…"counts":{"held":3,"broken":1,"gained":0,"same":0,"moved":0,"missing":0},…"claims":[{"tour":"prices_narrated.haro","stop":"No price at all","claim":"its largest is 0","line":10,"library":"kept","subject":"diverged","kind":"broken"}]…
testoor inherited: 3 held, 1 broken, 0 gained, 0 same, 0 moved, 0 missing; 0 tour(s) missing, 0 ending(s) changed
```
In words: three of the library's claims are held by the team's copy, and one is broken: "its largest is 0", which is true on the library and different on the copy.
:::

Read the last line first. `3 held`: three claims are true on the library and on the copy. `1 broken`: one claim is true on the library and different on the copy. `0 tour(s) missing`: every test of the library ran on the copy. `0 ending(s) changed`: each test ended in the same way on both.

The line above it is the record of the comparison, for a program to read. It names the broken claim: in the test `prices_narrated.haro`, in the step "No price at all" (`stop` is the record's word for a step), the claim "its largest is 0", on line 10. On the library it was `kept`, true; on the copy, `diverged`, its result different from the one expected.

The record has other counts, for other cases. `gained`: a claim that was not true on the library and is true on the copy. `same`: a claim true on neither, in the same state on both. `moved`: a claim true on neither, in another state, a claim's state being its verdict, such as different on one and not reached on the other. `missing`: a claim of the library that the copy's record does not hold at all.

That is the decision that the team changed. Testoor was not told of it: the comparison found it, by running the library's own claims on the copy.

## What the team does next

The broken claim is not a mistake of the team. It is a claim of the library that the team's copy no longer keeps, on purpose. The team now knows it, by name, and decides: keep its change, and tell the people who use its copy; or give up the change, and keep the library's claim.

What the team did not do is test its copy against a stand-in. The claims that it checked are the library's own, written by the people who made the library.

## The choices of the design

A version of a library is not tested against a stand-in that its own team wrote. A stand-in gives the results its author expected; the library's own tests say what the library claims.

Testoor does not rewrite the library's tests for the version. Testoor changes the lines that load the library, and nothing else, and says in how many tests it changed them.

Testoor does not call a broken claim a mistake. The record says that a claim of the library is not kept by the version, and the team decides what that means.

## The tests behind this chapter

Testoor's copying and its comparison are held by the tests of its core, the main part of its program, and by its stored verdicts, among them a case in which a library's tests are run on an older version of the library: the line that loads the library is changed in one test, and three tests are compared.

On Softanza's own library, the comparison was measured on 29 November 2026. The seven tests of its folder of strings written in Haro make 231 claims, all kept by the library of that day. Run on the library as it stood at an older commit, 2de2bf0e4 (a commit being one saved state of the library's files), 90 of them were held and 141 broken, and each broken claim was a change made since then: a correction, or a function added.

## Where the usual way is better

A stand-in is fast, needs no copy of the library, and gives the same results every time, even when the real library is slow or uses the network or another computer. Running the library's own tests costs the time of those tests.

And the library's tests check the library's claims, not the team's own program. A team still needs tests of what its program does with the library.

## What is built, what is designed

Testoor copies a library's tests, makes each copy load a version of the library in place of the library, runs them, and compares their record with the library's, claim by claim. The runs of this chapter show it.

The gate is the check that every change to a program must pass before it is kept (chapter 2), and a refinement is such a change, written down with its author. Making the same comparison at the gate, so that a refinement of a library is refused when a claim of the library's tests is no longer kept, is the next thing to build. Part X shows the gate.

## Try it yourself

Change the team's copy a second time: make its `Total()` leave out the last price of the list, as a mistake in a loop would. Run the three steps of this chapter again, and read which claims are held and which are broken.

Then write a claim that the library's test does not make, and that the team's first copy would break: a claim that the largest of an empty list, added to 5, is 5, for example. Add it to the library's test, and run the three steps once more. Who should write such a claim, the people who made the library or the team that copied it? This book does not settle it; answer it yourself.

Part III begins with the five verdicts that Testoor gives a claim, of which this chapter used two, `kept` and `diverged`.
