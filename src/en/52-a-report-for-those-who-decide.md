---
id: a-report-for-those-who-decide
part: 11
number: 52
title: A report for those who decide
subject: the page that Testoor writes from a run, read by a person who decides without reading the code
says: "One page counts the functions of a program by the grade of their evidence, names each function that no test ran, and says what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code."
stage:
  built: "testoor report writes one page from the record of a run and the record of the program's graph, in seven sections: the functions counted by grade; the functions that no test ran, each by its name; the functions run only by tests that did not run well; the tests, with their claims counted; what a change reaches; the functions where one more check would add most; and seven lines on what the page does not claim; the team's title and its lines of origin are printed at the head (Testoor's protocol, version 3, section 6.9); the page of this chapter, written for a Python program"
  designed: "a reading of the page for a person who decides, one page on what the evidence shows and what it does not, read from the report's sixth section (Testoor's protocol, version 3, section 6.9); the report's sentences for a program in another language, which name the tool of that language where they name Haro's compiler today (section 6.23)"
  next: "the line that names the judge, Testoor's own version, written at the head of the page by Testoor itself (Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter reads one page: the report that Testoor writes after a run. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs, and used in this part on a program written in Python, a programming language that was not made by Softanza. A test is a small program that runs another program and checks its results. A claim is a result that a test says must come. A function is a named piece of a program that does one thing; one function calls another when it asks the other to do its part. Testoor gives each function a grade, which says how much the tests show about that function.

The person who decides whether a program goes to its users is often not the person who wrote it. A manager, a customer or an auditor does not read the code, and still has to say yes or no. This chapter makes the page for a small program, a shop of four functions that chapters 49 to 51 test, and reads it with the four questions of such a person.

A person who decides can go from the principle to "The head of the page": the two sections between them are for the person who types the commands. Three things from those sections are enough. The team's tests are kept in three files, and the page calls each file of tests a tour. The team has a small tool that reads which function calls which. And the team is about to change one function, `total`.

## What is usually done

A person who decides is usually given two numbers. One is a count: all 312 tests passed. The other is a percentage: the tests run 80 lines of the program in every 100. Both are true, and neither tells that person three things. Which part of the program did no test check? Is that the part that handles the customer's money? What does the proposed change put at risk?

## The principle of this chapter

**One page counts the functions of a program by the grade of their evidence, names each function that no test ran, and says what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code.**

::: figure ch52-report
Four questions of a person who decides, each answered by sections of the report, and a last section on what the page does not claim.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, the place where the files of Haro, Softanza's programming language, are kept, with this book's examples copied into it. Among them is the folder `shop-python`. The chapter needs Testoor, which chapter 9 builds, and Python 3. It uses nothing of Haro: any other folder that holds `shop-python` can be used in the same way.

Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it. A sign `>` inside a command is typed: it sends what the command prints into the file whose name follows. In what a command prints, `…` stands for a part that the page leaves out.

## Three records, then the page

The program is the shop: `total`, `largest`, `average` and `receipt`, four functions on a list of prices. The report is made from three records, which chapters 49 to 51 make one by one. A record is a file that Testoor writes.

The first is the program's graph, the record of its functions and of the calls between them. A tool of the team prints the functions and the calls, and Testoor writes its record of them (chapter 49).

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which Testoor calls nodes, and three calls, which it calls edges. `complete` means that the graph holds every call of the program, as the team's tool says.

The second is the record of a run of the team's tests (chapter 51). `shop-python/both.json` lists three files of tests. Two print the lines that Testoor reads (chapter 49). The third holds the team's older tests, four of them, written for another testing tool. `--graph` gives the run the graph, `--ladder` asks for the grades, and `--json` asks for the record in JSON, a format of text for data.

```run
> testoor run shop-python/both.json --graph shop-python.graph.json --ladder --json > shop-python.run.json
```

The third is the record of what a change reaches: the changed function, and the functions that call it (chapter 50). The team is about to change `total`. `--diff` names the file that holds the change, `--tours` the folder of the tests, and `--suffix` the end of a test's file name.

```run err
> testoor impact shop-python.graph.json --diff shop-python/total.diff --tours shop-python --suffix _test.py > shop-python.impact.json
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

Now the page. `testoor report` takes the record of the run, and `--graph` and `--impact` name the two others. `--title` gives the page its title. Each `--stamp` adds a line at its head, in the team's words. `--out` names the file to write. The whole command is typed on one line.

```run
> testoor report shop-python.run.json --graph shop-python.graph.json --impact shop-python.impact.json --title "The shop" --stamp "program: shop-python/shop.py, as this book's examples hold it" --stamp "tests: shop-python/both.json, run on 27 December 2026" --stamp "runtime: Python 3.13" --stamp "judge: Testoor 3.7.1, commit 664c800" --out shop-python.report.md
```

The page is a text file of 66 lines, written in Markdown, a plain way of marking titles and tables that many programs show as a formatted page. The sections below show it part by part, as the file holds it.

## The head of the page

```file shop-python.report.md 1-6
```

A title, and the four lines that the team gave. A report is true of one state of the program and one run of its tests. A person who reads it a month later needs to know which. The last section of the page says that it is true for "the commit, the runtime and the judge named above", so the head names them.

- The commit is one saved state of the program. A team writes here the name that Git, the program that keeps its files, gives to that state. This page names the book's example in its place.
- The runtime is the program that ran the tests, here Python.
- The judge is Testoor, with its version.

Testoor did not see which state of the program was run. The team writes these lines and is responsible for them.

## First: how much do tests run?

```file shop-python.report.md 8-20
```

The first sentence gives the count: of 4 functions, 3 are `exemplified` and 1 is `named`. The small table under it says what each word means. Here is the same in words for a person who decides, from the lowest grade to the highest that this page gives.

| The grade | What to say to a person who decides |
|---|---|
| `named` | no test ran this function |
| `observed` | a test ran this function, and no test that ran it ran well |
| `exemplified` | a test ran this function, and that test ran well |

A test ran well when at least one of its checks was found true, none was found false, none was left without a result because the test ended first, and the test ran to its end, with the same results each time if it was run more than once.

So three of the four functions were run by a test that ran well, and one was run by no test. The page gives the count of the functions that are `exemplified`, for each file of the program. It names, one by one, the functions below that grade: those are the ones that a person who decides asks about.

## Second: what is not tested?

```file shop-python.report.md 22-32
```

The function that no test ran has a name: `receipt`, at line 12 of the program's file. A person who decides does not need to read line 12. That person asks the team one thing: what does `receipt` do? The team's reply is not on the page: `receipt` writes the line that says what a customer pays.

The long sentence at the top uses two of Testoor's words. A function is `owed` a test when nothing in the program prevents a test from checking it: the work is to write the test. A function is `capped` when reading the program does not show every function that it calls (chapter 20). For such a function, tests can give examples, and no stronger kind of evidence can be claimed. Here, one function is owed a test and none is capped. The words `the compiler` in that sentence name the program that reads a Haro program before it runs; for this program they mean the team's tool.

The sixth section of the page asks a second thing about the same function: where would one more check add most?

```file shop-python.report.md 50-56
```

When a program has hundreds of functions below `exemplified`, this section lists five of them: those that the most other functions call directly. The team writes its next tests for those.

## Third: is any claim false?

```file shop-python.report.md 38-44
```

Three files of tests, with the state of each. Two are `kept`: every claim true. One is `diverged`: three of its claims are true and one is false. The next two columns count claims that a run did not reach, because the test ended first, and claims that Testoor could not judge. A number above 0 in either is a question for the team, as a false claim is. Both are 0 here. The last column counts the functions that each file ran.

The page says that a claim is false, and in which file. It does not say which claim. The record of the run does (chapter 51), and the team reads it there: the test asks for the largest price of an empty list, and the program's `largest` halts with an error.

This raises a question. `largest` is one of the three functions that are `exemplified`, and a claim about `largest` is false. Both are true. Another file of tests asks for the largest of three prices, and ran well. The grade says that a test that ran well ran the function. It does not say that the function is right for every input, and the page's last section says so itself. Read the first section of the page and the fourth together.

The third section of the page adds one thing to this.

```file shop-python.report.md 34-36
```

A function may be run only by tests that did not run well. The tests then show less about it than their number suggests, and this section lists it by name. Here no function is in that case: each function that `shop_test.py` ran, the file with the false claim, was also run by a file whose every claim is true.

## Fourth: what does the change reach?

```file shop-python.report.md 46-48
```

The team is about to change `total`. The page says that the change reaches three functions: `total` itself, and the two that call it, `average` and `receipt`. A change to `total` can change what each of the three does. `by calls the compiler bound` means, for this program: by calls that the team's tool read in the program (chapter 49). The page then names the files of tests to run again, two of the three.

When the graph of a program is not complete, this section says so and lists every test. It does not say so here: the graph holds every call.

Read with the second question, this line changes the decision. The change reaches `receipt`, and `receipt` is the function that no test ran.

## What the page does not claim

```file shop-python.report.md 58-66
```

Every report of Testoor ends with these seven lines, the same in each. Each one prevents a wrong reading of the page.

| The line begins | The wrong reading that it prevents |
|---|---|
| `that a function no tour ran is wrong, …` | "no test ran it, so it is wrong", and "a test ran it, so it is correct" |
| `a proof` | reading examples as a proof |
| `a percentage` | adding the functions up into one number |
| `more than its grade` | reading `exemplified` as right for every input |
| `beyond its stamp` | using the page for another state of the program |
| `an exact reach where the graph is not complete` | trusting the list of the fifth section when the graph says that it misses calls |
| `a verdict on what a person perceives` | taking the page for a judgement of a sound, a picture or a sentence, which a person gives |

## What the person decides

A person who decides can now say, without having read a line of code:

- three of the shop's four functions were run by a test that ran well;
- the fourth, `receipt`, was run by no test in this run; the team says that it writes what the customer pays;
- one test found a mistake today; the page names the file, and the team says what the mistake is: the program halts with an error when it is asked for the largest price of an empty list;
- the change proposed to `total` reaches the function that no test ran.

And that person can ask for two things before saying yes: a test of `receipt`, and a decision on what the largest price of an empty list must be. Chapter 50 shows how a team writes the first as a rule that its server, the computer that checks each change, applies every time. The rule is a floor, the least evidence that a run must give. It refuses a change to the code that handles money until a claim about that code is kept.

## The choices of the design

The report prints no percentage. A percentage leads to one question, whether it is high enough. It hides the question that a person who decides should ask: which function is not tested?

The page does not end on its figures. Its last section says what the figures do not show, in every report, so that no reader reads a count of examples as a proof.

Testoor does not write where the figures come from. The lines at the head are the team's: Testoor did not see which state of the program was run, and does not say that it did.

## The tests behind this chapter

Testoor keeps earlier reports with the text that a person once checked as right, and must write that text again, exactly, each time its own tests run. Among them: a report with two functions owed a test, and one with a function owed a test and four capped. The 215 tests of Testoor's core, the main part of its program, passed on 23 December 2026, on the code of Testoor 3.7.1, commit 664c800 of Testoor's repository, the place where its files are kept with their history, a commit being one saved state of them.

## Where the usual way is better

One number is read in a second, and can be compared from month to month on a chart. This page takes five minutes, and a person must read it with someone of the team the first time, for words such as `owed` and `capped`. For a board that follows forty programs, a number for each is what a slide can show; this page is for the day when one of the forty must be accepted or refused. And a tool that counts lines lists the lines that no test ran, inside a function too, which this page does not.

## What is built, what is designed

`testoor report`, used above, is built: one page in seven sections, from the record of a run, the record of the graph and the records of the changes named, with the team's title and its lines of origin.

Two things are designed, which means that Testoor's documents describe them and that they are not built. The first is a reading of the page for a person who decides: one page on what the evidence shows and what it does not. The list under "What the person decides" above gives that reading for this page. The second is the report's sentences for a program in another language than Haro, which will name the tool of that language where they name Haro's compiler today.

Built next: the judge's line at the head of the page, written by Testoor itself, since Testoor knows its own version.

## Try it yourself

Write a test of `receipt` with a claim: chapter 50 prints one, the last text of `check_receipt.py`, six lines. Save it as `shop-python/receipt_test.py`, add it to a copy of `shop-python/both.json` as a fourth test, and make the three records and the page again. Before you open the page, write down the first sentence of its first section, and what its second and sixth sections will hold. Then read the page.

Then a question for you: the page of this chapter says that three functions of four are `exemplified`. A colleague reports it to a customer as "75 per cent tested". Two of the seven last lines of the page say why that sentence is wrong: which two? What would you say in its place?

This is the last chapter of the book's last part. The conclusion gathers the seven principles that the book has followed.
