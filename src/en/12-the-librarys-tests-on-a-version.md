---
id: the-librarys-tests-on-a-version
part: 2
number: 12
title: The library's tests, run on a version made from it
subject: a library's tests, inherited
says: "A version made from Softanza's library, such as an older release of it or a copy that a team has changed, should keep every claim that the library's own tests make; Testoor copies those tests, changes in each copy only the line that loads the library, so that it loads the version instead, runs the copies as tours, and lists each claim that was true for the library and is false for the version, so nothing is tested against a false copy of the library."
stage:
  built: "Testoor copies a library's tests, makes each copy load a version of the library in place of the library, runs them, and compares their record with the library's, claim by claim; every run of this chapter"
  designed: "the same comparison made at the gate, so that a refinement of a library is refused when a claim of the library's tests is no longer kept"
  next: "Part III: the verdicts of a run, and its record"
status: draft
---

This chapter is about a question that every team which builds on a library meets: when a team changes its own copy of a library, which promises of the library does the copy still keep? A library is a collection of ready-made code that programs are built with, such as Softanza's library. I show a small library with its own test, a copy of it that a team changed, and Testoor, the testing framework of this book, running the library's own test on the copy, then comparing the two records claim by claim.

## What is usually done

A team that uses a library and needs it to behave a little differently often makes a copy of it, called a fork, and changes the copy. From then on, the team tests its own program, and trusts that the rest of the library still works as before.

To test its program without the real library, a team often writes a small stand-in: a program that pretends to be the library and gives prepared results, which programmers call a mock. The tests then run against the stand-in, which gives the results that its author expected from the library, and not what the library, or the team's copy of it, really does.

The library's own tests, written by the people who made it, stay in the library's repository. They are rarely run on the team's copy.

## The principle of this chapter

**A version made from Softanza's library, such as an older release of it or a copy that a team has changed, should keep every claim that the library's own tests make; Testoor copies those tests, changes in each copy only the line that loads the library, so that it loads the version instead, runs the copies as tours, and lists each claim that was true for the library and is false for the version, so nothing is tested against a false copy of the library.**

## A library and its test

Here is a small library, in a folder `shelf` of this book's examples: the two functions of the introduction, written in Haro, Softanza's programming language. This library decided what the largest price of an empty list is: 0.

```file shelf/prices.haro
```

And here is the library's own test, beside it, written with the four functions of the introduction, `Scenario` and `Then` among them. It makes four claims, the last one on that decision.

```file shelf/prices_narrated.haro
```

## A team's copy

A team copied the library, and changed one decision: for them, an empty list has no largest price, and the function gives -1. Here is their copy, in a folder `my-shelf`. Only its first line and one line of `Largest()` differ from the library.

```file my-shelf/prices.haro
```

Does the team's copy still keep the library's claims? Three steps answer, and Testoor makes each one.

## First, the library's own record

Run the library's test on the library, and save its record, the data that Testoor writes for a program, in a file. In a command window, `> library.json` after a command saves what it prints to the file `library.json`.

```run
> testoor walk shelf > library.json
```

Nothing is printed: the record went to the file.

## Second, the same test on the copy

Now ask Testoor to copy the library's tests and make them load the team's copy.

::: plate The library's test, copied to run on the team's copy
```run err
> testoor inherit shelf --subject my-shelf/prices.haro --into shelf-on-mine --library prices.haro
testoor inherit: 1 tour(s) copied into shelf-on-mine, 1 with their load of prices.haro made a load of my-shelf/prices.haro; 2 other file(s) copied
```
In words: Testoor copied the library's one test into a new folder, `shelf-on-mine`, and in that copy changed the line that loads `prices.haro` so that it loads the team's copy. It copied the two other files of the folder as they are.
:::

Read the command. `inherit` is the command that makes the copy. `shelf` is the folder of the library's tests. `--subject` names the version to test, the team's copy. `--into` names the new folder. And `--library` names the file that the tests load as the library, so that Testoor knows which line to change.

Here is the first line of the copied test. It is the only line that Testoor changed.

```file shelf-on-mine/prices_narrated.haro 1-1
```

Every other line is the library's own: the claims, their texts, their expected results. Run the copy, and save its record.

```run
> testoor walk shelf-on-mine > version.json
```

## Third, the two records compared

Now compare the two records, claim by claim.

::: plate The library's claims, compared on the library and on the team's copy
```run err
> testoor inherited library.json version.json
{"testoor":"inherited",…"counts":{"held":3,"broken":1,"gained":0,"same":0,"moved":0,"missing":0},…"claims":[{"tour":"prices_narrated.haro","stop":"No price at all","claim":"its largest is 0","line":10,"library":"kept","subject":"diverged","kind":"broken"}]…
testoor inherited: 3 held, 1 broken, 0 gained, 0 same, 0 moved, 0 missing; 0 tour(s) missing, 0 ending(s) changed
```
In words: three of the library's claims are held by the team's copy, and one is broken: "its largest is 0", which the library keeps and the copy does not.
:::

Read the last line first. `3 held`: three claims are true on the library and on the copy. `1 broken`: one claim is true on the library and different on the copy. The line above it, the record for a program, names that claim: in the test `prices_narrated.haro`, in the step "No price at all", the claim "its largest is 0", on line 10. On the library it was `kept`, true; on the copy, `diverged`, different.

That is exactly the decision that the team changed. Testoor did not know it. It found it, by running the library's own claims on the copy.

The record has other counts, for other cases: `gained`, a claim that was false on the library and is true on the copy; `same`, a claim in the same state on both; `missing`, a claim of the library that the copy's run did not show at all.

## What the team does with it

The broken claim is not a mistake of the team. It is a promise of the library that the team's copy no longer keeps, on purpose. The team now knows it, by name, and decides: keep its change, and tell the programs that use its copy; or give up the change, and keep the library's promise.

What the team did not do is test its copy against a stand-in. The claims that it checked are the library's own, written by the people who made the library.

## What I chose not to do

I refused to test a version of a library against a stand-in that its own team wrote. A stand-in gives the results its author expected; the library's own tests say what the library promised.

I refused to rewrite the library's tests for the version. Testoor changes one line in each copy, the line that loads the library, and says how many lines it changed.

I refused to call a broken claim a mistake. The record says that a promise of the library is not kept by the version, and the team decides what that means.

## The tests behind this chapter

The runs of this chapter are made each time the book is made, on the library and the copy of this book's examples. Testoor's copying and its comparison are held by the tests of its core and by its stored verdicts. On Softanza's own library, the same comparison was measured on 29 November 2026: the seven tests of its folder of strings written in Haro make 231 claims, all kept by the library of that day; run on the library as it stood at an older commit, 2de2bf0e4, 90 of them were held and 141 broken, and each broken claim was a correction made since then.

## Where the usual way is better

A stand-in is fast, needs no copy of the library, and gives the same results every time, even when the real library is slow or reaches outside the computer. Running the library's own tests costs the time of those tests.

And the library's tests check the library's promises, not the team's own program. A team still needs tests of what its program does with the library.

## What is built, what is designed

Testoor copies a library's tests, makes each copy load a version of the library in place of the library, runs them, and compares their record with the library's, claim by claim. The runs of this chapter show it.

The same comparison made at the gate, so that a refinement of a library is refused when a claim of the library's tests is no longer kept, is designed. Part X comes back to it.

## Try it yourself

Change the team's copy a second time: make its `Total()` skip a price of 0. Run the three steps of this chapter again, and read which claims are held, broken or gained.

Then write a claim that the library's test does not make, and that the team's copy would break. Add it to the library's test, and run the three steps once more. Decide who should write such a claim: the people who made the library, or the team that copied it. Answer that question yourself.

Part III begins with the five verdicts that Testoor gives a claim, of which this chapter used two, `kept` and `diverged`.
