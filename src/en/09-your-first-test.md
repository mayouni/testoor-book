---
id: your-first-test
part: 2
number: 9
title: Your first test, from start to finish
subject: a first test
says: "You copy Haro and the Testoor program to your computer, learn the few words of Haro that a test needs, and write a test of four lines for a small program, in the way that Softanza's library writes many of its tests: what is given, what is done, and what must follow; Testoor runs it as a tour, and you read, line by line, what it says of each claim."
stage:
  built: "Haro, one download for Windows or Linux; Testoor, one program built from the code of Softanza's library; a test of four lines, run and read; every run of this chapter"
  designed: "one download of Testoor, with its SHA-256, on the Testoor site's page for starting"
  next: "Part III: what each verdict of the record means, and what to do for each"
status: draft
---

This chapter is the one in which you write a test yourself. I take you from an empty computer to a test that Testoor runs: getting Haro, Softanza's programming language; getting Testoor, the testing framework of this book; getting the folder where this book's examples run; the few words of Haro that a test needs; a test of four lines; and the reading of what Testoor says of it, first when its claim is true, then when it is not.

## What is usually done

A programmer who starts with a testing tool installs it with the tool that installs the libraries of the language: pip for Python, for example, installs pytest. A test is then written in the way the tool expects, in a file whose name the tool recognises, and the tool is started on the folder that holds it.

The first test that the tool's guide shows is usually one line that checks one result. The guide shows what the tool prints when the test passes, and less often what it prints when the test fails.

## The principle of this chapter

**You copy Haro and the Testoor program to your computer, learn the few words of Haro that a test needs, and write a test of four lines for a small program, in the way that Softanza's library writes many of its tests: what is given, what is done, and what must follow; Testoor runs it as a tour, and you read, line by line, what it says of each claim.**

## Three things on your computer

**Haro.** Haro is one program, `haro`, one download for Windows or Linux from its page of releases, `https://github.com/mayouni/haro/releases`. Each download comes with its SHA-256: a long number computed from the bytes of the file, which you compute again on your computer to know that the file you received is the file that was published.

**Haro's folder of examples.** The commands of this book are run in the folder `spike` of Haro's repository, the place where Haro's files are kept with their history: `https://github.com/mayouni/haro`. Copy the repository to your computer with the program Git, or download it as one file from that page, and open a command window in its folder `spike`. A command window is the window in which a program is started by typing its name: Command Prompt or PowerShell on Windows, Terminal on Linux.

**Testoor.** Testoor is one program, `testoor`, built from the code of Softanza's library, `https://github.com/mayouni/stzlib`. To build it, you need Zig, the programming language in which Softanza's engine is written, in its version 0.15.2: in the library's folder `libraries/stzlib/engine`, the command `zig build testoor-exe` makes the program `testoor` in the folder `zig-out/bin`. Put the folders of `haro` and of `testoor` on your path, the list of folders in which your command window looks for a program, so that typing their names starts them.

## The few words of Haro that a test needs

A test written in the way of this chapter uses six things of Haro, and only six.

| What you write | What it means |
|---|---|
| `load "prices.haro"` | bring in another file of Haro, here the program to test |
| `Total([5, 10])` | call the function `Total()`, giving it a list |
| `[5, 10]` | a list of two values, 5 and 10 |
| `"their total is 15"` | a text, written between quotation marks |
| `15` | a number |
| `Scenario(...)`, `Then(...)` | two of the four functions of the introduction, which write the test |

`Scenario` opens a step of the test and gives it a title. `Then` makes a claim: its text, then the result that the program gave, then the result expected. The four functions are in a file of their own, `narrated.haro`, in the folder `first-test` of this book's examples. Here it is, whole: it is short, and you may write it yourself.

```file first-test/narrated.haro
```

Read `Then()`: if the result the program gave equals the result expected, it prints the claim's text followed by `[PASS]`; otherwise, by `[FAIL]`. Testoor reads those lines when the test runs.

## A test of four lines

Make a folder of your own, `my-test`, beside `first-test`, and save this test in it. Its name ends in `_narrated.haro`: Testoor runs, in a folder, the files whose names end that way.

```save my-test/my_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 15)
```

Four lines. The first two bring in the program of the introduction and the four functions, from the folder beside: `..` means the folder above this one. The third opens a step titled "Two prices". The fourth claims that the total of 5 and 10 is 15.

## Testoor runs it

::: plate Your first test, run by Testoor
```run
> testoor walk my-test --prose
KEPT        my-test/my_narrated.haro  1 stops: 1 kept  (… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 1 kept, 0 diverged, 0 unreached, 0 unjudged
  tours: 1 finished, 0 finished-timed, 0 not-started, 0 broke, 0 hung, 0 unreadable
…
exit 0
```
In words: Testoor runs the one test of the folder; its one claim is true, and Testoor gives the number 0.
:::

Read it line by line. `KEPT` says that the test ran to its end and that every claim was true. `1 stops`: one step, the scenario "Two prices". `1 kept`: one claim, true. The next line gives two numbers, how many tests the folder holds and how many ran: one and one. Then the claims, counted by verdict, and the tests, counted by the way each ended: this one `finished`. The last line, `exit 0`, says that no claim had a different result and that every test ran to its end.

## When the claim is wrong

Now make the claim wrong. Save the test again, with 16 in place of 15.

```save my-test/my_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 16)
```

::: plate The same test, with a wrong expected result
```run
> testoor walk my-test --prose
DIVERGED    my-test/my_narrated.haro  1 stops: 0 kept, 1 diverged  seed …  (… s)
    diverged  Two prices  (… s)
        diverged  their total is 15
…
exit 1
```
In words: the test ran to its end, and its one claim had a result different from the one expected. Testoor names the step and the claim, and gives the number 1.
:::

`DIVERGED` is Testoor's word for a test that ran to its end with a claim whose result was different from the one expected. The two lines under it name the step, "Two prices", and the claim, "their total is 15". The seed, after the counts, is a number that chapter 24 explains; this test makes no random choice.

Notice what happened. The program is right: 5 and 10 make 15. The test is wrong: it expects 16, and its own text says 15. Testoor does not know which of the two is wrong. It says that they disagree, and names the claim. You decide which one to correct: that is the subject of chapter 14.

Save the test with 15 again before you go on.

## What I chose not to do

I refused to give Testoor a way of writing tests of its own. The four functions of this chapter are the library's, and Testoor reads the lines that they print.

I refused to start with a test that passes only. The first test of a reader should also be seen failing, with its claim named, so that the reader knows, from the first day, what a different result looks like.

## The tests behind this chapter

The two runs of this chapter, the test kept and the test with its claim different, are made each time the book is made. Testoor's own judgement of a narrated test, `[PASS]` and `[FAIL]` lines read under their step, is held by the tests of its core and by its stored verdicts, compared line by line each time the core is tested.

## Where the usual way is better

Installing pytest is one command, with a tool that Python programmers already have. Testoor, today, is built from the library's code, with a compiler to install first: that asks more of a reader on the first day.

And a tool used by many teams has a guide written for beginners, answers to the common questions, and people to ask. A reader of this book has this book.

## What is built, what is designed

Haro is one download for Windows or Linux, with its SHA-256. Testoor is one program, built from the code of Softanza's library with Zig. A test of four lines, written in the library's way, is run by Testoor and read line by line. Every run of this chapter shows it.

One download of Testoor, with its SHA-256, on the page of the Testoor site where a reader starts, is designed.

## Try it yourself

Add a second step to your test: a scenario titled "One price", with a claim that the largest of a list of one price, 7, is 7. Run the folder, and read the counts.

Then write a claim that you are not sure of: the total of a list of three prices, two of them negative. Decide what the total should be before you run it, then run it. If Testoor says that the result is different, decide which is wrong: your claim, or the program. Answer that question yourself before you read chapter 14.

The next chapter shows that the library writes its tests in more than one way, and that Testoor reads each of them as it is.
