---
id: your-first-test
part: 2
number: 9
title: Your first test, from start to finish
subject: a first test
says: "You copy Haro and the Testoor program to your computer, learn the few words of Haro that a test needs, and write a test of four lines for a small program, in the way that Softanza's library writes many of its tests: what is given, what is done, and what must follow; Testoor runs it as a tour, and you read, line by line, what it says of each claim."
stage:
  built: "Haro, one download for Windows or Linux; Testoor, one program built from the code of Softanza's library with Zig; a test of four lines, run and read, kept and then made different; every run of this chapter"
  designed: "one download of Testoor, with its SHA-256, on the page of the Testoor site where a reader starts (the design of the book and its site, section 4.4)"
  next: "Part III: what each verdict of the record means, and what to do for each"
status: draft
---

This chapter is the one in which you write a test yourself. A test is a small program that runs another program and checks its results; each result that it expects is a claim; and Testoor, the testing framework of this book, runs tests and judges their claims. I take you from a computer that has none of the programs of this book to a test that Testoor runs: getting Haro, Softanza's programming language, and Testoor; the folder where this book's examples run; the words of Haro that a test needs; a test of four lines; and the reading of what Testoor says of it, first when its claim is true, then when it is not.

## What is usually done

A programmer who starts with a testing tool installs it with the tool that installs the libraries of the language, a library being a collection of ready-made code: for programs written in Python, a programming language, the tool pip installs the testing tool pytest. A test is then written in the way the tool expects, in a file whose name the tool recognises, and the tool is started on the folder that holds it.

The first test that a tool's guide shows is usually one line that checks one result. The guide shows what the tool prints when the test passes, and less often what it prints when the test fails.

## The principle of this chapter

**You copy Haro and the Testoor program to your computer, learn the few words of Haro that a test needs, and write a test of four lines for a small program, in the way that Softanza's library writes many of its tests: what is given, what is done, and what must follow; Testoor runs it as a tour, and you read, line by line, what it says of each claim.**

A tour is Testoor's word for a test as Testoor reads it and runs it.

::: figure ch09-words
The four functions that write a test, Scenario, Given, When and Then; testoor walk runs the test and judges each claim.
:::

## Six steps before your first test

Each step gives the command to type in a command window: the window in which a program is started by typing its name, called PowerShell on Windows and Terminal on Linux. The sign `>` is not typed.

**1. Get Haro.** From Haro's page of releases, `https://github.com/mayouni/haro/releases`, download the archive for your system and unpack it in a folder of your choice. Each archive is published with its SHA-256: a long number computed from the bytes of the file. The published SHA-256 is shown beside each archive on the page of releases. Compute it on your computer and compare the two, to know that the file you received is the file that was published; if they differ, do not use the file:

```text
> Get-FileHash <the archive>          (Windows)
> sha256sum <the archive>             (Linux)
```

**2. Get the working folder.** The commands of this book are run in the folder `spike` of Haro's repository, the place where Haro's files are kept with their history, with this book's examples copied into it. Copy the two repositories, Haro's and this book's, with the program Git, or download each as one file from its page and unpack it:

```text
> git clone https://github.com/mayouni/haro
> git -C haro checkout 854f02b
> git clone https://github.com/mayouni/testoor-book
```

The second command takes the version of Haro's files that this book was run with, the commit 854f02b, a commit being one saved state of a repository, named by a code of letters and digits. The third copies this book's repository, whose folder `examples` holds one folder for each example. Copy what that folder holds into `spike`:

```text
> Copy-Item -Recurse -Force testoor-book/examples/* haro/spike/        (Windows)
> cp -r testoor-book/examples/. haro/spike/                            (Linux)
```

The folder `spike` is then the working folder of every chapter. Git is one download, from `https://git-scm.com`.

**3. Get Zig.** Testoor is built with Zig, the programming language in which Softanza's engine, the fast part of its programs, is written. From `https://ziglang.org/download/`, download Zig in its version 0.15.2, unpack it, and add its folder to your path, as step 5 explains, so that typing `zig` starts it.

**4. Get Softanza's library, and build Testoor.** In the folder where you keep your work, copy the library's repository and take the version of it that this book was run with, the commit cf63db163. Then move into its folder `libraries/stzlib/engine` with `cd`, the command that changes the folder a command window is in, and build Testoor:

```text
> git clone https://github.com/mayouni/stzlib
> git -C stzlib checkout cf63db163
> cd stzlib/libraries/stzlib/engine
> zig build testoor-exe
```

The last command makes the program `testoor` in the folder `zig-out/bin`.

**5. Put the three programs on your path.** The path is the list of folders in which your command window looks for a program. On Windows, type "environment variables" in the search of the Start menu, open "Edit the system environment variables", and in it add the folders of `haro`, `zig` and `testoor` to the variable `Path`. On Linux, add a line `export PATH=$PATH:` followed by those folders, separated by `:`, to the file `.bashrc` in your home folder, which your command window reads when it opens. Then open a new command window in Haro's folder `spike`, and check that it finds Testoor:

```run
> testoor version
testoor 3.5 (protocol 2; the Zig core)
```

**6. Open the folder of the first example.** In the folder `spike`, the folder `first-test`, copied in step 2, holds three files that this book prints whole: the program, `prices.haro`, and its test, `prices_narrated.haro`, here; and `narrated.haro`, in the next section. The program holds two functions: `Total()` adds a list of prices, and `Largest()` finds the largest of them.

```file first-test/prices.haro
```

```file first-test/prices_narrated.haro
```

## Haro's words for a test

A test written in the way of this chapter uses six things of Haro.

| What you write | What it means |
|---|---|
| `load "prices.haro"` | bring in another file of Haro, here the program to test |
| `Total([5, 10])` | call the function `Total()`, giving it a value: ask it to compute its result for that value |
| `[5, 10]` | a list of two values, 5 and 10 |
| `"their total is 15"` | a text, written between quotation marks |
| `15` | a number |
| `Scenario(...)`, `Then(...)` | two of the functions that write a test |

`Scenario` opens a step of the test and gives it a title. `Then` makes a claim: its text, then the result that the program gave, then the result expected. The four functions, `Scenario`, `Given`, `When` and `Then`, are in the file `narrated.haro` of the folder `first-test`, with a fifth, `ThenPerceived`, for a claim that a person judges, which chapter 13 shows. They follow the library's own, shortened: the library's `Then` also keeps counts. Here is this book's file, whole.

```file first-test/narrated.haro
```

It uses more of Haro than a test does, and you may copy it without reading every line: `func` begins a function and `end` closes it, `print` prints a line, and `if`, `else` and `end` choose between two groups of lines. Read only `Then()`: when the result that the program gave equals the result expected, it prints the claim's text followed by `[PASS]`; otherwise it prints the text followed by `[FAIL]`, then the result expected and the result got, each on a line of its own, which chapter 14 uses. `String()` writes a number as a text, so that `+` can join it to another text. Testoor reads the claims in the text of the test before the run, as chapter 8 shows, and reads those printed lines during the run to judge each claim.

## A test of four lines

Make a folder of your own, `my-test`, beside `first-test`, and save this test in it. Its name ends in `_narrated.haro`: Testoor runs, in a folder, the files whose names end that way.

```save my-test/my_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 15)
```

Four lines. The first two bring in the program of the introduction and the functions that write a test, from the folder beside: `..` means the folder above this one. The third opens a step titled "Two prices". The fourth claims that the total of 5 and 10 is 15.

## Testoor runs it, and you read

What will Testoor say of a test whose one claim is true? Run it.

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
In words: Testoor runs the one test of the folder; its one claim is true, and Testoor ends with the number 0.
:::

Read it line by line. `walk` asks Testoor to run every test of a folder, here `my-test`, and `--prose` asks for the result as text for a person.

`KEPT` says that the test ran to its end and that every claim was true. `1 stops`: one step, the scenario "Two prices", stop being the record's word for a step. `1 kept`: one claim, true. The time of the run, in seconds, is printed as `…` because it changes from one run to the next.

The next line gives two numbers: how many tests the folder holds, and how many ran; tour is the record's word for a test. Testoor gives them side by side and never adds them together, because a test that the folder holds and that did not run is not a test that ran.

Then the claims, counted by verdict: `kept`, true; `diverged`, a result different from the one expected; `unreached`, not reached by the run; `unjudged`, not judged. And the tests, counted by the way each one ended: `finished`, run to its end; `finished-timed`, run to its end and closed by a line that gives the test's own time, as some of the library's tests close; `not-started`; `broke`, stopped by an error; `hung`, stopped because it ran too long; `unreadable`, a file that Testoor could not read. A line printed as `…` stands for lines left out. The last line, `exit 0`, is the number that Testoor gives at the end: 0 when no claim had a different result and every test ran to its end.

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
In words: the test ran to its end, and its one claim had a result different from the one expected. Testoor names the step and the claim, and ends with the number 1.
:::

`DIVERGED` is Testoor's word for a test that ran to its end with a claim whose result was different from the one expected. The two lines under it name the step, "Two prices", and the claim, "their total is 15". The seed, after the counts, is a starting number for random choices, which chapter 24 explains; this test makes none.

Notice what happened. The program is right: 5 and 10 make 15. The test is wrong: it expects 16, and its own text says 15. Testoor does not know which of the two is wrong. It says that they disagree, and names the claim. You decide which one to correct: that is the subject of chapter 14.

Save the test with 15 again before you go on.

## The choices of the design

Testoor has no way of writing tests of its own. The functions of this chapter follow the library's own, and Testoor reads the lines that they print.

The first test of this chapter is not only seen passing. A first test should also be seen with a claim that differs, named, so that its reader knows from the first day what a different result looks like.

## The tests behind this chapter

Testoor's judgement of a test written with `Scenario` and `Then`, the `[PASS]` and `[FAIL]` lines read under their step, is held by the tests of its core, the main part of its program, and by its stored verdicts: the records of runs whose right verdicts a person decided once, which each new build of Testoor must write again, byte for byte. On 2 December 2026, at commit 336b660ce of Softanza's library, all 187 tests of the core passed.

## Where the usual way is better

Installing pytest is one command, with a tool that Python programmers already have. Testoor, today, is built from the library's code, with a compiler, the program that turns code into a program, installed first: that asks more of a reader on the first day.

And a tool used by many teams has a guide written for beginners, answers to the common questions, and people to ask.

## What is built, what is designed

Haro is one download for Windows or Linux, with its SHA-256. Testoor is one program, built from the code of Softanza's library with Zig. A test of four lines, written in the library's way, is run by Testoor and read line by line. Every run of this chapter shows it.

One download of Testoor, with its SHA-256, on the page of the Testoor site where a reader starts, is designed.

## Try it yourself

Add a second step to your test: a scenario titled "One price", with a claim that `Largest([7])`, the largest of a list of one price, is 7. Run the folder, and read the counts.

Then write a claim that you are not sure of: the total of a list of three prices, two of them negative. Decide what the total should be before you run it, then run it. If Testoor says that the result is different, decide which is wrong, your claim or the program; this book leaves that question open until chapter 14, so answer it yourself first.

The next chapter shows that the library writes its tests in more than one way, and that Testoor reads each of them as it is.
