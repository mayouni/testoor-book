---
id: a-report-for-those-who-decide
part: 11
number: 52
title: A report for those who decide
subject: the page that Testoor writes from a run, read by a person who decides without reading the code
says: "One page counts the functions of a program by the grade of their evidence, names each function that no test ran, and says what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code."
stage:
  built: "testoor report writes one page from the record of a run and the record of the program's graph, in seven sections: the functions counted by grade; the functions that no test ran, each by its name; the functions run only by tests that did not go well; the tests, with their claims counted; what a change reaches; the functions where one more check would add most; and seven lines on what the page does not claim; the team's title and its lines of origin are printed at the head (Testoor's protocol, version 3, section 6.9); the page of this chapter, written for a Python program"
  designed: "a reading of the page for a person who decides, one page on what is shown and what is not, taken from the report's sixth section (Testoor's protocol, version 3, section 6.9); the report's sentences for a program in another language, which name the tool of that language where they name Haro's compiler today (section 6.23)"
  next: "the line that names the judge, Testoor's own version, written at the head of the page by Testoor itself (Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter reads one page: the report that Testoor writes after a run. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs, and used in this part on a program written in Python, a programming language that was not made by Softanza. A test is a small program that runs another program and checks its results. Testoor calls one run of a test a tour. A claim is a result that a test says must come. A function is a named piece of a program that does one thing, and Testoor gives each function a grade, which says how strong the evidence for that function is.

The person who decides whether a program goes to its users is often not the person who wrote it. A manager, a customer or an auditor does not read the code, and still has to say yes or no. This chapter makes the page for the shop of chapters 49 to 51, and reads it with the four questions of such a person.

The first two sections after the principle are for the person who types the commands. A person who decides can go from the principle to "The head of the page".

## What is usually done

A person who decides is usually given two numbers. One is a count: all 312 tests passed. The other is a percentage: the tests run 80 lines of the program in every 100. Both are true, and neither replies to what that person needs to know. Which part of the program did no test check? Is that the part that handles the customer's money? What does the change that I am asked to accept put at risk?

## The principle of this chapter

**One page counts the functions of a program by the grade of their evidence, names each function that no test ran, and says what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code.**

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, with this book's examples copied into it, among them the folder `shop-python`. The chapter needs Testoor, which chapter 9 builds, and Python 3. It uses nothing of Haro, Softanza's programming language: any folder that holds `shop-python` serves as well. Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it; a sign `>` inside a command is typed, and sends what the command prints into the file named after it. In what a command prints, `…` stands for a part that the page leaves out.

## Three records, then the page

The program is the shop: `total`, `largest`, `average` and `receipt`, four functions on a list of prices. The report is made from three records, which chapters 49 to 51 make one by one.

The first is the program's graph, the record of its functions and of the calls between them. A tool of the team prints the functions and the calls, and Testoor writes its record of them (chapter 49).

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which Testoor calls nodes, and three calls, which it calls edges.

The second is the record of a run of the team's tests (chapter 51). `shop-python/both.json` lists three files of tests: two written with Testoor's lines, and the team's older tests, four of them in one file, written for another testing tool. `--graph` gives the run the graph, `--ladder` asks for the grades, and `--json` asks for the record in JSON, a format of text for data.

```run
> testoor run shop-python/both.json --graph shop-python.graph.json --ladder --json > shop-python.run.json
```

The third is the record of what a change reaches (chapter 50): the team is about to change `total`. `--diff` names the file that holds the change, `--tours` the folder of the tests, and `--suffix` the end of a test's file name.

```run err
> testoor impact shop-python.graph.json --diff shop-python/total.diff --tours shop-python --suffix _test.py > shop-python.impact.json
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

Now the page. `testoor report` takes the record of the run, and `--graph` and `--impact` name the two others. `--title` gives the page its title. Each `--stamp` adds a line at its head, in the team's words. `--out` names the file to write. The whole command is typed on one line.

```run
> testoor report shop-python.run.json --graph shop-python.graph.json --impact shop-python.impact.json --title "The shop" --stamp "program: shop-python/shop.py, as this book's examples hold it" --stamp "tests: shop-python/both.json, run on 20 December 2026" --stamp "runtime: Python 3.13" --stamp "judge: Testoor 3.5, commit 9656277c5 of Softanza's library" --out shop-python.report.md
```

The page is a text file of 66 lines, written in Markdown, a plain way of marking titles and tables that many programs show as a formatted page. The sections below show it part by part, as the file holds it. In it, `tour` stands for a file of tests, as Testoor ran it.

## The head of the page

```file shop-python.report.md 1-6
```

A title, and the four lines that the team gave. A report is true of one state of the program and one run of its tests. A person who reads it a month later needs to know which. The last section of the page says that it is true for "the commit, the runtime and the judge named above", so the head names them. The commit is the saved state of the program; a team writes here the name that Git, the program that keeps its files, gives to that state, where this page names the book's example. The runtime is the program that ran the tests, here Python. The judge is Testoor, with its version. Testoor did not see which state of the program was run: the team writes these lines, and the team is the one that stands behind them.

## First question: how much of the program is checked?

```file shop-python.report.md 8-20
```

The first sentence gives the count: of 4 functions, 3 are `exemplified` and 1 is `named`. The small table under it says what each word means. Here is the same in words for a person who decides.

| The grade | What to say to a person who decides |
|---|---|
| `exemplified` | a test ran this function, and that test went well: it made its checks, none of them failed, and it ran to its end |
| `observed` | a test ran this function, and no test that ran it went well: it made no check, or one of its checks failed, or it did not run to its end |
| `named` | no test ran this function |

So three of the four functions took part in a test that went well, and one was run by no test. The grades go from `named`, the lowest, to `exemplified`, the highest that this page gives.

The page counts the functions that are `exemplified`, and gives their names only by file. It names, one by one, the functions below that grade: those are the ones that a person who decides asks about.

## Second question: what is not tested?

```file shop-python.report.md 22-32
```

The function that no test ran has a name: `receipt`, at line 12 of the program's file. A person who decides does not need to read line 12. That person asks the team one thing: what does `receipt` do? The team's reply is not on the page: `receipt` writes the line that says what a customer pays.

The long sentence at the top uses two of Testoor's words. A function is `owed` a test when nothing in the program prevents a test from checking it as far as tests can: the work is to write the test. A function is `capped` when the program's text does not show every function that it calls, itself or through the functions that it calls (chapter 20); stronger kinds of evidence than a test's examples, which this book shows for programs in Haro, can then not be claimed for it. Here, one function is owed a test and none is capped. The words `the compiler` in that sentence were written for Haro: for this program they mean the team's tool.

The sixth section of the page looks at the same function in another way: where would one more check add most?

```file shop-python.report.md 50-56
```

When a program has hundreds of functions below `exemplified`, this section lists five of them: those that the most other functions call directly. The team spends its next hour of testing there.

## Third question: did the tests find anything wrong?

```file shop-python.report.md 38-44
```

Three files of tests, with the state of each. Two are `kept`: every claim true. One is `diverged`: three of its claims are true and one is false. The other columns count claims that a run did not reach and claims that Testoor could not judge, none here, and the functions that each file ran.

The page says that a claim is false, and in which file. It does not say which claim. The record of the run does (chapter 51), and the team reads it there: the largest price of an empty list, for which the program's `largest` halts with an error.

Here a careful reader stops. `largest` is one of the three functions that are `exemplified`, and a claim about `largest` is false. Both are true. Another test asks for the largest of three prices, and went well. The grade says that a test that went well ran the function. It does not say that the function is right for every input, and the page's last section says so itself. Read the first section and this one together.

The third section replies to a question that comes with this one.

```file shop-python.report.md 34-36
```

A function may be run only by tests that did not go well; the evidence for it is then weaker than a count of tests shows, and this section lists it by name. Here no function is in that case: each function that the third file ran was also run by a file whose every claim is true.

## Fourth question: what does the next change put at risk?

```file shop-python.report.md 46-48
```

The team is about to change `total`. The page says that the change reaches three functions: `total` itself, and the two that call it, `average` and `receipt`. `by calls the compiler bound` is a phrase written for programs in Haro; for this program it means: by calls that the team's tool read in the program (chapter 49). The page then names the files of tests to run again, two of the three.

Read with the second question, this is the line that matters most on the page. The change reaches `receipt`, and `receipt` is the function that no test ran.

## What the page does not claim

```file shop-python.report.md 58-66
```

Every report of Testoor ends with these seven lines, the same in each. They say what a reader must not take from the page.

| The line | What it guards against |
|---|---|
| a function no tour ran is not wrong, and one a tour ran is not correct | reading a grade as a verdict on the function |
| not a proof | reading examples as a proof |
| not a percentage | adding the functions up into one number |
| not more than its grade | reading `exemplified` as right for every input |
| not beyond its stamp | using the page for another state of the program |
| not an exact reach where the graph is not complete | trusting the list of the fifth section when the graph says that it misses calls |
| not a verdict on what a person perceives | taking the page for a judgement of a sound, a picture or a sentence, which a person gives |

## What the person decides

A person who decides can now say, without having read a line of code:

- three of the shop's four functions were run by a test that went well;
- the fourth, `receipt`, was run by no test in this run; the team says that it writes what the customer pays;
- one claim is false today, in the team's older tests; the team says which: the largest price of an empty list;
- the change proposed to `total` reaches the function that no test ran.

And that person can ask for two things before saying yes: a test of `receipt`, and a decision on the empty list. Chapter 50 shows how a team writes the first as a rule that its server applies at each change: a floor, the least evidence that a run must give, which refuses a change to the code that handles money until a claim about that code is kept.

## What I chose not to do

I refused to print a percentage. A percentage invites one question, whether it is high enough. It hides the question that a person who decides should ask: which function is not tested?

I refused to end the page on its figures. Its last section says what the figures do not show, in every report, so that no reader takes a count of examples for a proof.

I refused to let Testoor write where the figures come from. The lines at the head are the team's: Testoor did not see which state of the program was run, and does not say that it did.

## The tests behind this chapter

Testoor keeps earlier reports with the text that a person once checked as right, and must write that text again, byte for byte, each time its own tests run: among them a report with two functions owed a test, and one with a function owed a test and four capped. The 210 tests of Testoor's core, the main part of its program, passed on 20 December 2026, at commit 9656277c5 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

One number is read in a second, and can be compared from month to month on a chart. This page takes five minutes, and a person must read it with someone of the team the first time, for words such as `owed` and `capped`. For a board that follows forty programs, a number for each is what a slide can show; this page is for the day when one of the forty must be accepted or refused. And a tool that counts lines lists the lines that no test ran, inside a function too, which this page does not.

## What is built, what is designed

`testoor report`, used above, is built: one page in seven sections, from the record of a run, the record of the graph and the records of the changes named, with the team's title and its lines of origin.

Two things are designed, which means that Testoor's documents describe them and that they are not built. The first is a reading of the page for a person who decides: one page on what is shown and what is not, taken from the page's sixth section. Until it is built, the list under "What the person decides" above is that reading, written by hand. The second is the report's sentences for a program in another language than Haro, which will name the tool of that language where they name Haro's compiler today.

What is built next is the judge's line at the head of the page, written by Testoor itself, since Testoor knows its own version.

## Try it yourself

Write a test of `receipt` with a claim: chapter 50 prints one, the last text of `check_receipt.py`, six lines. Save it as `shop-python/receipt_test.py`, add it to a copy of `shop-python/both.json` as a fourth test, and make the three records and the page again. Before you open the page, write down the first sentence of its first section, and what its second and sixth sections will hold. Then read the page.

Then a question for you: the page of this chapter says that three functions of four are `exemplified`. A colleague reports it to a customer as "75 per cent tested". Two of the seven last lines of the page say why that sentence is wrong: which two? What would you say in its place?

This is the last chapter of the book's last part. The conclusion gathers the seven principles that the book has followed.
