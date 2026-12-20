---
id: a-report-for-those-who-decide
part: 11
number: 52
title: A report for those who decide
subject: the page that Testoor writes from a run, read by a person who decides without reading the code
says: "One page says how much of a program its tests run, and at which grade, function by function, with what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code."
stage:
  built: "testoor report writes one page from the record of a run and the record of the program's graph, in seven sections: the grade of each function, counted; the functions that no test ran; the functions run only by a test that did not keep its claims; the tests, with their claims counted; what a change reaches; the functions where a check would add most; and seven lines on what the page does not claim; the team's title and its lines of origin stand at the head (Testoor's protocol, version 3, section 6.9); the page of this chapter, written for a Python program"
  designed: "a shorter reading of the same figures for a person who decides, on what is shown and what is not (Testoor's protocol, version 3, section 6.9)"
  next: "the report's sentences for a program in another language, which name the tool of that language where they name Haro's compiler today (Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter reads one page: the report that Testoor writes after a run. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs, and used in this part on a program written in Python, a programming language that was not made by Softanza. Testoor calls one run of a test a tour, and a result that a test says must come a claim. It gives each function a grade, which says how strong the evidence for that function is.

The person who decides whether a program goes to its users is often not the person who wrote it. A manager, a customer or an auditor does not read the code, and still has to say yes or no. This chapter makes the page for the shop of chapters 49 to 51, and reads it as such a person would, with four questions.

## What is usually done

A person who decides is usually given two numbers. One is a count: all 312 tests passed. The other is a percentage: the tests run 80 lines of the program in every 100. Both are true, and neither answers the questions that matter to that person. Which part of the program did no test check? Is that the part that handles the customer's money? What does the change that I am asked to accept put at risk?

## The principle of this chapter

**One page says how much of a program its tests run, and at which grade, function by function, with what a change reaches and what the page does not claim; a person who decides reads it with four questions, without knowing the code.**

## Before the first command

This chapter needs Testoor, which chapter 9 builds, and Python 3; it needs nothing of Haro, Softanza's programming language. Its files are in the folder `shop-python` of this book's examples, in the working folder of the book that chapter 9 makes. Type each command in a command window opened in that working folder, without the sign `>` that the page puts before it. In what a command prints, `…` stands for a part that the page leaves out.

## Four records, then the page

The program is the shop: `total`, `largest`, `average` and `receipt`, four functions on a list of prices. The report is made from records that chapters 49 to 51 make one by one. First the program's graph, the record of its functions and of the calls between them (chapter 49).

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Then the record of a run of the team's tests, in JSON, a format of text for data: two tests written with Testoor's lines, and the team's older tests, written for another tool (chapter 51). The sign `>` near the end sends the record into a file.

```run
> testoor run shop-python/both.json --graph shop-python.graph.json --ladder --json > shop-python.run.json
```

Then the record of what a change reaches (chapter 50): the team is about to change `total`.

```run err
> testoor impact shop-python.graph.json --diff shop-python/total.diff --tours shop-python --suffix _test.py > shop-python.impact.json
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

Now the page. `testoor report` takes the record of the run, and `--graph` and `--impact` name the two others. `--title` gives the page its title. Each `--stamp` adds a line at its head, in the team's words, that says where the figures come from. `--out` names the file to write. The whole command is typed on one line.

```run
> testoor report shop-python.run.json --graph shop-python.graph.json --impact shop-python.impact.json --title "The shop" --stamp "program: shop-python/shop.py, as it was on 20 December 2026" --stamp "tests: shop-python/both.json, run by Testoor" --out shop-python.report.md
```

The page is a text file of 64 lines, written in Markdown, a plain way of marking titles and tables that many programs show as a formatted page. The sections below show it part by part, as the file holds it.

## The head of the page

```file shop-python.report.md 1-4
```

A title, and the two lines that the team gave. A report holds for one state of the program and one run of its tests. A person who reads it a month later needs to know which state and which run; these lines say so, and the team is the one that vouches for them.

## First question: how much of the program is checked?

```file shop-python.report.md 6-18
```

The page counts functions. A function is a named piece of a program that does one thing: `receipt` writes the line that a customer reads. The first sentence is the answer: of 4 functions, 3 are `exemplified` and 1 is `named`. The small table under it says what each word means, in the page's own words, where `tour` stands for a test:

| The grade | What to say to a person who decides |
|---|---|
| `exemplified` | a test ran this function, checked what it expected, and found all of it right |
| `observed` | a test ran this function, and no test that ran it found everything right |
| `named` | no test ran this function |

So: three of the four functions were checked by a test that found them right. One was never run by a test.

## Second question: what is not tested?

```file shop-python.report.md 20-30
```

The function that no test ran has a name: `receipt`, at line 12 of the program's file. A person who decides does not need to read line 12. That person asks the team one thing: what does `receipt` do? It writes what the customer pays.

The long sentence at the top uses two of the team's words. A function is `owed` a test when nothing in the program prevents a test from checking it fully: the work is to write the test. A function is `capped` when a part of what it calls cannot be followed by reading the program (chapter 20), so that some higher grades cannot be claimed for it whatever the tests do. Here, one function is owed a test and none is capped.

The sixth section of the page gives the same function from another side: where one more check would add most.

```file shop-python.report.md 48-54
```

When a program has hundreds of functions below `exemplified`, this section lists five, those that the most other functions call. It is where the team's next hour of testing goes first.

## Third question: did the tests find anything wrong?

```file shop-python.report.md 36-42
```

Three tests, with the state of each. Two are `kept`: every claim true. One is `diverged`: three of its claims are true and one is false. The page does not hide it under a total. The false claim is the one of chapters 48 to 51: the program stops with an error when it is asked for the largest price of an empty list.

The third section answers a question that follows from this one.

```file shop-python.report.md 32-34
```

A function can be run only by a test that found something wrong; its evidence is then weaker than a count of tests suggests. Here that is the case of no function: each function that the third test ran was also run by a test that kept every claim.

## Fourth question: what does the next change put at risk?

```file shop-python.report.md 44-46
```

The team is about to change `total`. The page says that the change reaches three functions: `total` itself, and the two that call it, `average` and `receipt`. `by calls the compiler bound` is a phrase written for programs in Haro; for this program it means: by calls that the team's tool read in the program (chapter 49). The page then names the tests to run again.

Read with the second question, this is the line that matters most on the page. The change reaches `receipt`, and `receipt` is the function that no test ran.

## What the page does not claim

```file shop-python.report.md 56-64
```

Every report of Testoor ends with these seven lines, the same in each. They say what a reader must not take from the page. A function that a test ran is not proved correct: the checks held on the inputs that the test used. A function that no test ran is not wrong: nobody looked. The page gives no percentage, and holds only for the state of the program that its head names.

## What the person decides

A person who decides can now say, without having read a line of code:

- three of the shop's four functions are checked by a test that found them right;
- the fourth, which writes what the customer pays, is checked by no test;
- one check fails today: the largest price of an empty list;
- the change proposed to `total` reaches the function that is not tested.

And that person can ask for two things before saying yes: a test of `receipt`, and a decision on the empty list. Chapter 50 shows how a team writes the first as a rule that its server keeps: a floor that refuses a change to the code that handles money until a claim about it is kept.

## What I chose not to do

I refused to print a percentage. A percentage invites one question, whether it is high enough, and hides the question that a person who decides should ask: which function is not tested?

I refused to end the page on its figures. Its last section says what the figures do not show, in every report, so that no reader takes a count of examples for a proof.

I refused to let Testoor write where the figures come from. The lines at the head are the team's: Testoor did not see which state of the program was run, and does not say that it did.

## The tests behind this chapter

Testoor keeps earlier reports with the text that a person once checked as right, and must write that text again, letter for letter, each time its program is built from its code (chapter 33): among them a report with two functions owed a test, and one with a function owed a test and four capped. The 207 tests of Testoor's core, the main part of its program, passed on 20 December 2026, at commit bfb469ef6 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

One number is read in a second, and can be compared from month to month on a chart. This page takes five minutes, and a person must read it with someone of the team the first time, for words such as `owed` and `capped`. For a board that follows forty programs, a number for each is what fits on a slide; this page is for the day when one of the forty must be accepted or refused.

## What is built, what is designed

`testoor report`, used above, is built: one page in seven sections, from the record of a run, the record of the graph and the records of the changes named, with the team's title and its lines of origin.

The page is written for a team first: its sentences use the team's words. A shorter reading of the same figures, for a person who decides, on what is shown and what is not, is designed. Until it is built, the list of the section "What the person decides" above is that reading, written by hand.

What is built next is the report's sentences for a program in another language than Haro, which will name the tool of that language where they name Haro's compiler today.

## Try it yourself

Write the test of `receipt` that chapter 50 writes, add it to a copy of `shop-python/both.json`, and make the page again. Before you open it, write down the first sentence of its first section, and what its second and sixth sections will hold. Then read the page.

Then a question for you: the page of this chapter says that three functions of four are `exemplified`. A colleague reports it to a customer as "75 per cent tested". Which of the seven last lines of the page does that sentence go against, and what would you say in its place?

This is the last chapter of the book's last part. The conclusion gathers the seven principles that the book has followed.
