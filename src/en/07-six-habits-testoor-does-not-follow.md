---
id: six-habits-testoor-does-not-follow
part: 1
number: 7
title: Six habits that Testoor does not follow
subject: six habits of testing
says: "Six habits are common among programmers who test, and Testoor does not follow them: rewriting the tests that exist, bringing one more way of writing them, and testing against a false copy of a platform, a small program that only pretends to be it (Part II gives the reason); giving one percentage in place of the list of what the tests ran, and running every test after every change (Part IV); and calling a result verified when only a person can judge it, by seeing or hearing it (Part VIII)."
stage:
  built: "for each of the six habits, a command of Testoor that does the other thing: reading tests as they are, running a library's tests on a version made from it, naming the functions that the tests ran, choosing the tests that a change concerns, and keeping a person's verdict in the record"
  designed: "the graph of a program written in another language than Haro, taken from a tool written for that language, so that the list of what ran is given for any program"
  next: "each habit's other way, shown at the gate, in Part X"
status: draft
---

This chapter names six habits of testing that Testoor, the testing framework that this book is about, does not follow. Haro is Softanza's programming language, in which this book's examples are written; it reads a program and tells Testoor which functions it holds. Each habit is common, and each one has good reasons, which I give. For each, I say what Testoor does in its place, and which part of the book gives the reason. Two words from earlier chapters are used again: a platform is software that other programs are built with, such as Softanza and its library of ready-made code; and a gate is the check that a program makes on every change before it is kept (chapter 2). The chapter is a list of what the next parts change.

## What is usually done

Here are the six habits, as programmers who test practise them every day.

1. **Rewriting the tests that exist.** A team that adopts a testing tool rewrites its old tests in the way that the tool expects.
2. **Bringing one more way of writing them.** Each testing tool brings its own way of writing a test: its own functions, its own words, its own files.
3. **Testing against a false copy of a platform.** A program built on a platform is tested with a small program that stands in for the platform and gives prepared results. Programmers call such a stand-in a mock. A platform usually comes with tests of its own, written by the people who make it.
4. **Giving one percentage in place of the list of what ran.** A coverage tool says what share of the lines of code ran during the tests.
5. **Running every test after every change.** A service, a program on another computer called a server, starts the tests by itself when the code changes. It runs all of them, after each change, whatever the change touched.
6. **Calling a result verified when only a person can judge it.** A test that checks a sound or a picture by its size, or by the bytes it holds, the numbers in which a computer stores a file, passes, and the result is called verified, though nobody listened or looked.

## The principle of this chapter

**Six habits are common among programmers who test, and Testoor does not follow them: rewriting the tests that exist, bringing one more way of writing them, and testing against a false copy of a platform, a small program that only pretends to be it (Part II gives the reason); giving one percentage in place of the list of what the tests ran, and running every test after every change (Part IV); and calling a result verified when only a person can judge it, by seeing or hearing it (Part VIII).**

::: figure ch07-habits
Six common habits of testing, each beside what Testoor does in its place.
:::

## Three habits about the tests themselves

The first three habits are about the tests themselves: how they are written, and what they run against. Part II gives the reason why Testoor does not follow them.

| The habit | Why programmers keep it | What Testoor does in its place |
|---|---|---|
| Rewriting the tests that exist | one way of writing tests is easier to learn and to keep | it reads the tests as they are written, and changes no line of them |
| Bringing one more way of writing them | a tool's own way fits its own reports | it brings no way of its own; it reads the ways that exist |
| Testing against a false copy of a platform | a stand-in is fast, and it gives the same results every time | for what is made from the platform, such as a copy of Softanza's library that a team changed, it runs the platform's own tests, so that the copy is checked against the platform's own claims and not against a stand-in |

The first two habits cost time: on a large program, rewriting takes months, and while it lasts the old tests are not run in the new tool. The third can give wrong results: a stand-in gives the results that its author expected from the platform, and when the platform changes, the stand-in does not.

## Two habits about what ran

The next two habits are about what the tests ran, and when they run. Part IV gives the reason.

| The habit | Why programmers keep it | What Testoor does in its place |
|---|---|---|
| Giving one percentage in place of the list of what ran | one number is easy to read and to follow week by week | it names the functions that the tests ran, and the paths they took through the program, the chains of functions that ask one another for their work |
| Running every test after every change | it is simple, and nothing is forgotten | it chooses the tests whose paths pass through what the change touched |

Here is the first step of that list, on the program of the introduction: Testoor asks Haro for the program's graph, the drawing of its functions and of the calls between them, and lists its functions, each with the line where it begins.

```run
> testoor graph first-test/prices.haro
{"testoor":"graph",…"id":"Total",…"line":3},{"id":"Largest",…"line":12}…
```

A percentage says how much of the code ran. Part IV joins this list with a run, and names the functions that each test ran: that says which code. A gate that must decide on one change needs to know whether the tests ran the code that the change touched. And running every test after every change costs time that grows with the program; with a thousand changes in an hour (chapter 1), it costs more than the time there is.

## A habit of judging

The last habit is about what a test can judge at all. Part VIII gives the reason.

| The habit | Why programmers keep it | What Testoor does in its place |
|---|---|---|
| Calling a result verified when only a person can judge it | a test that passes is easy to count | it does not call the claim verified until a person has listened or looked, and it records that person's name and words |

A test can check that a sound file has the right length, and that a page holds the right words. It cannot hear that a voice is played at twice its speed. In the part of Softanza that plays sound, for programs that speak, four mistakes of that kind were found by a person who listened, while every test passed, as a rule written in the library's instructions for its programmers records them: chapter 36 tells them.

## The six habits, seen by a gate

Read the six habits again from the side of a gate that must decide on a thousand changes an hour.

A gate cannot wait for the tests to be rewritten: it needs the tests that exist (habits 1 and 2). It cannot trust a stand-in that its own author wrote: it needs the platform's own tests (habit 3). It needs to know which code the tests ran, and which tests a change concerns (habits 4 and 5). And it must not call verified what no person has judged (habit 6).

So each habit that Testoor does not follow is a habit that a gate must not have, and Parts II to VIII all follow this idea.

## The choices of the design

This book does not call these habits mistakes. Each one serves many teams well, and each chapter of the following parts has a section, "Where the usual way is better", that says where.

Testoor does not forbid them. A team that uses Testoor may keep a mock, a percentage or a full run of its tests where it wants them; Testoor gives the other way beside it.

## The tests behind this chapter

Each way that Testoor follows in place of a habit is a command of Testoor, a word typed after `testoor`, such as `walk` or `graph`. Each command is tested by Testoor's own tests: verdicts saved once and compared with each new run, each time Testoor's core is tested.

## Where the usual way is better

Each habit is common because it works where it is used. One way of writing tests is easier for a newcomer. A stand-in is fast, and needs no copy of the platform. A percentage is one number. A full run forgets nothing. And a test that counts bytes can run a thousand times a day, where a person can listen a few times.

## What is built, what is designed

For the six habits, Testoor has five commands that do the other thing, one of them for the first two habits: it reads tests as they are and brings no way of its own (`walk`), runs a library's tests on a version made from it (`inherit`), names the functions that the tests ran (`graph`, with `probe`, the command that notes which functions a run calls), chooses the tests that a change concerns (`impact`), and keeps a person's verdict in the record (`perceive`).

For a program written in Haro, each of these commands runs today. For a program in another language, Testoor runs its tests and writes the record. Taking that program's graph, the drawing of its functions and of the calls between them, from a tool written for its language is designed; chapter 49 says how far it has come.

## Try it yourself

Take the program and its tests from the exercise of chapter 6: a program that you know, and the answers that you wrote to its four questions. For each of the six habits, write down whether its team follows it.

Then choose the one habit that you would keep, whatever this book says, and write in two sentences why. Keep that page: when you reach the part that gives the reason for that habit, read your two sentences again, and decide whether they are still true.

Part II begins with the first of the six: a test is read before it is run, and Testoor reads it as it is.
