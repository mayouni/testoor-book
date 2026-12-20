---
id: functions-as-dots-calls-as-lines
part: 4
number: 18
title: Functions as dots, calls as lines
subject: the graph of a program
says: "Haro reads a program without running it and lists each function and each call that it makes; Testoor writes down each function as a dot and each call as a line from one dot to another."
stage:
  built: "Haro lists each function of a program and each call that it makes, without running it (haro graph); Testoor writes them down as the dots and lines of its record of the graph, and says whether the record holds every call (testoor graph); every run of this chapter"
  designed: "a line for each call that a program makes when it creates an object (Haro's design of the code graph lists it, and Testoor's record has a kind of line for it); in Haro, a graph for each level of a program: a language declared in Haro and each sentence written in it give their own dots and lines (the plan for Testoor on Haro, phase 7)"
  next: "a picture of the graph drawn by Testoor itself, each dot coloured by what the tests that ran it found, as testoor map colours the files of a program"
status: draft
---

This chapter is about the graph of a program: a drawing of its functions as dots and of its calls as lines. I show how Haro, the programming language of Softanza, lists the functions and the calls of a program without running it, and how Testoor, this book's testing framework, writes them down as a graph, which the next three chapters use. A function is a named piece of a program's code, the text that a computer follows, and it does one part of the work and gives a result. One function calls another when it asks it for its result: in this chapter's program, `Receipt()` asks `Total()` for the total of a list of prices, and that request is a call. Softanza is the platform with which this book's programs are built, a set of ready-made code and tools; Testoor is its program that runs tests and judges their results.

## What is usually done

Programmers see the calls of a program in their editor, the program in which they write code. Visual Studio Code, an editor made by Microsoft, shows, for one function at a time, the functions that call it and the functions that it calls. Teams that write the documentation of a program, the text that explains it to its readers, sometimes draw the calls in pictures: Doxygen, a program that writes the documentation of code, can draw, for each function, the functions that it calls and those that call it, with Graphviz, a program that draws graphs.

Testing tools work on the tests, small programs that check the results of another. pytest, a testing tool for programs written in the programming language Python, and JUnit, one for programs written in the language Java, run the tests and say whether each check was right. A tool that measures coverage, such as coverage.py for Python or JaCoCo for Java, notes the lines of the program that the tests ran. None of these four reads which function calls which.

## The principle of this chapter

**Haro reads a program without running it and lists each function and each call that it makes; Testoor writes down each function as a dot and each call as a line from one dot to another.**

::: figure ch18-graph
Haro lists the functions and calls of a program; Testoor writes them as dots and lines, the graph.
:::

## Before the first command

Run the commands of this chapter in the working folder of chapter 9: Haro's folder `spike`, with this book's examples copied into it, among them the folder `shop`. Haro and Testoor must be installed, as chapter 9 shows. Open a command window in the working folder, the window in which you give the computer instructions one line at a time, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's repository that it used. A repository is a folder that keeps a program's files with the history of every change, and a commit is one saved state of those files.

## A program of four functions

The folder `shop` holds a program of four functions on a list of prices. `Total()` and `Largest()` are the two functions of the program that the book's introduction tests: the total of the prices, and the largest of them. The parentheses after a name mark a function, and hold the values that a call gives it. `Average()` and `Receipt()` are new, and each asks the first two for part of its work.

```file shop/prices.haro
```

`#` begins a note that the computer ignores. `func` begins a function, and the last `end` of the function closes it; `return` ends the function and gives its result. `vPrices` is the list of prices: the first letter of a name says what it holds, `v` a list, `n` a number. `=` gives a name a value: `nT = 0` starts the total at 0. `for nI = 1 to nLen` repeats the lines up to its own `end` once for each position `nI`, from 1 to the number of prices, and `vPrices[nI]` is the price at that position. `if` asks a question, such as `vPrices[nI] > nMax`, whether a price is greater than the largest found so far, and its own `end` closes the lines that run when it is.

Read the two new functions. `Average()` gives the average of the prices: `Total(vPrices)` asks `Total()` for their total, `Len(vPrices)` gives their number, and `/` divides the one by the other. `Receipt()` gives a line of text for a receipt: it asks `Total()` for the total and `Largest()` for the largest price, writes each number as a text with `String()`, and joins the texts with `+`, which adds two numbers and joins two texts. `Len()` and `String()` are functions of Haro itself, and not functions of this program.

So `Average()` calls `Total()`, and `Receipt()` calls `Total()` and `Largest()`. Will Haro find these three calls?

## What Haro reads

`haro graph` asks Haro to read a program without running it, and to list its functions and its calls.

```run err
> haro graph shop/prices.haro
FILE|shop/prices.haro
FUNC|Total|3
FUNC|Largest|12
FUNC|Average|23
FUNC|Receipt|27
CALL|Average|Total|static
CALL|Receipt|Largest|static
CALL|Receipt|Total|static
graph: 1 file(s), 0 class(es), 0 method(s), 4 function(s); 3 static and 0 dynamic call edge(s); 0 function(s) the compiler could not finish
```

Each line of the list holds its parts separated by the sign `|`. Read it line by line.

| The line | What it says |
|---|---|
| `FILE|shop/prices.haro` | the file that Haro read |
| `FUNC|Total|3` | a function, `Total`, which begins on line 3 of the file; the next three lines give the other three functions |
| `CALL|Average|Total|static` | a call: `Average` calls `Total`; `static` says that Haro knows the one function that the call reaches, here because the code writes the call with that function's name, so Haro sees it without running the program |
| `CALL|Receipt|Largest|static` and `CALL|Receipt|Total|static` | the two calls of `Receipt` |
| `graph: 1 file(s), … 4 function(s); 3 static …` | the counts: one file, four functions, and three calls written by name. Classes, methods and dynamic calls belong to programs written with objects, which the last section of this chapter shows; this program has none |
| `0 function(s) the compiler could not finish` | the compiler is the part of Haro that reads a program and turns it into instructions for the computer; it read each function to its end |

Three calls, as the code of the program says. `Len()` and `String()` are not in the list: they are Haro's own functions, and the list holds the functions of the program.

## Testoor's record of the graph

`testoor graph` asks Haro for the same list, and writes Testoor's record of the graph: a file that holds each function as a dot and each call as a line. The record names a dot a node, and a line an edge. `--out` is an option, a word that begins with `--` and changes what a command does: it names the file to write. Testoor writes that file, and says on the screen what it holds.

```run err
> testoor graph shop/prices.haro --out shop.graph.json
testoor graph: 4 nodes, 3 edges, complete
```

Four nodes, the four functions; three edges, the three calls; and `complete`: the record holds every call of this program, since Haro saw each one in the code. Chapter 20 shows a program whose record is not complete.

The file `shop.graph.json` is written for a program to read, in JSON, a format of text for data (chapter 16). This book draws it as a picture.

::: plate The graph of the program in the folder `shop`
```graph shop.graph.json
```
:::

Read the picture from the top. `Average` and `Receipt` stand on the first row: no function of the program calls them. A line goes down from `Average` to `Total`, and two lines go from `Receipt`, one to `Total` and one to `Largest`; each line has an arrow at the function called. `Total` and `Largest` call no function of the program.

## What the picture answers

The picture answers two questions that a person who tests the program asks. The first: what does a test of one function run? A test of `Receipt()` runs three functions, `Receipt`, `Total` and `Largest`, since `Receipt` calls the other two; a test of `Largest()` runs `Largest` alone. The second: which tests can give another result after a change? A change to `Total()` can change the result of `Average()` and of `Receipt()`, the two functions that call it, so it concerns every test of one of the three.

Chapter 19 shows which functions the tests of this program ran, and chapter 21 which tests a change concerns.

## The choices of the design

Testoor does not find the calls of a program by searching its text for names followed by parentheses. Testoor takes the graph from Haro's compiler, which reads the program as the computer reads it when it runs it: it knows which name is a function of the program, which is a function of Haro, and which is only a word between quotation marks, a text and not a call.

A call by a name that the program builds while it runs does not pass without a word. A function can take a word, such as `"Total"`, and call the function of that name: Haro cannot see from the code which function that is. The record then says that it is not complete, and why (chapter 20).

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Testoor keeps earlier runs with the output that a person once checked as right, and each time its program is built again from its code, it must print that output again exactly. Among them are three graphs made from what Haro listed: one of functions and methods with their calls, and two in which a function calls another by a name built while the program runs. Such a function is left open: the graph cannot follow its calls (chapter 20). A test of Testoor's core, the main part of its program, checks that a record with an open function is not complete and names the cause. All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

An editor shows the calls of a function while you write it, with no command to type. And a picture drawn by Doxygen is ready for a person who reads the documentation of a program. Testoor's record is made for a program to read: the person who wants to see it draws it, as this book does. And Haro's list holds no call that a program makes when it creates an object with `new`, or when it applies an operator such as `+` to an object, so the record of a program written with objects can say `complete` without those calls; an editor that follows calls shows the call that creates an object.

## What is built, what is designed

Haro lists each function of a program and each call that it makes, without running it, with `haro graph`. Testoor writes them down as the dots and lines of its record of the graph, with `testoor graph`, and says whether a call by a name built while the program runs leaves the record not complete. The runs of this chapter show it.

Designed means that a document describes a thing before its code is written. Two things are designed. The first is a line for each call that a program makes when it creates an object: Haro's design of its code graph lists it, and Testoor's record of a graph has a kind of line for it. The second is in Haro: a graph for each level at which a program is written. A language declared in Haro (chapter 4) gives a graph of the kinds of things it holds, and each text written in that language gives one of its own; the plan for Testoor on Haro, a document of Softanza's library on what Testoor takes from Haro, gives it as its seventh step.

A picture of the graph drawn by Testoor itself, each dot coloured by what the tests that ran it found, is the next thing to build: Testoor colours, today, the files of a program in that way (`testoor map`).

## Try it yourself

Add to `shop/prices.haro` a fifth function, `Summary()`, which calls `Receipt()` and `Average()` and joins their two results in one text. Before you run anything, draw the graph by hand: how many dots, how many lines, and which function stands on the first row? Then run `haro graph shop/prices.haro` and `testoor graph shop/prices.haro --out shop.graph.json`, and compare.

Then a case that is unfinished: the line for a call that creates an object, designed and still to be built, as the section above says. A program can also be written with objects. An object holds values together with its own functions, called methods. A class describes a kind of object: it is written with `class`, and its methods with `def`. A call of a method that Haro can join to a method only by its name, since several kinds of object can hold a method of that name, is the dynamic call of Haro's counts. `new Basket([4, 10, 6])` makes an object of the class `Basket`, and runs its method `init`, which ends with `return this`, the object made. Write a class `Basket` whose `init` calls `Total()`, and a function `Make()` that makes a `Basket` with `new`. Run `haro graph` on the file. Which line of the drawing, from which function to which, do you expect, and which `CALL` lines does Haro print?

The next chapter gives the tests of this program to Testoor, and asks which functions of the graph each test ran.
