---
id: what-testoor-does-for-any-program
part: 11
number: 49
title: What Testoor does for any program, and what it does more with Haro
subject: what Testoor does for a program in any language, and what it adds for a program written in Haro
says: "For a program in any language, Testoor starts the tests, judges the claims and writes the record (Parts II and III); when a tool written for that language prints the program's functions and calls, and each test prints the name of each function that it runs, Testoor also draws the graph, checks it against a run, chooses the tests to run after a change and gives each function a grade (Part IV and chapter 27), and a team that does not write in Haro installs the Testoor program alone; for a program written in Haro, Haro gives the graph and Testoor finds what each test runs, and Testoor does all that the other parts show: it lists the functions that can make two runs differ and gives a test its clock and its interruptions (Part V), tries many inputs and every input inside a limit (Part VI), puts mistakes in on purpose (Part VII), runs the cases of the languages made in Haro (Part IX), and keeps or refuses a refinement at the gate (Part X)."
stage:
  built: "testoor graph --lines reads a program's functions and calls from lines that a tool of its language prints; the lines name the language, and say whether the tool looked for calls of a function whose name is made while the program runs: without that statement the graph is recorded as not complete, and a choice of tests made from it takes every test; testoor run reads the lines by which a test names the functions that it runs, and gives each function a grade; testoor recall and testoor impact work on these records for any language (Testoor's protocol, version 2, section 3, and version 3, sections 6.7, 6.10 and 6.23); every run of this chapter"
  designed: "for a test in another language started from a manifest, the command that runs it again, printed by testoor explain; a report whose words name the tool of the language where they name Haro's compiler today (Testoor's protocol, version 3, section 6.23)"
  next: "the proofs of Haro's checker kept by Testoor as grade 5, for a program written in Haro (chapter 30)"
status: draft
---

This chapter sets side by side what Testoor does for a program in any language and what it adds for a program written in Haro. Testoor is the testing framework of this book. Softanza is the platform that it was made for, and Haro is Softanza's programming language. Testoor calls one run of a test a tour, and a result that a test says must come a claim. A graph, in this book, is a drawing of a program in which each function is a dot and each call from one function to another is a line (chapter 18).

Chapter 48 tested a Python program with the Testoor program alone: Testoor started the test and judged its claims. Parts IV to X showed much more than that, on programs written in Haro. This chapter shows how much of it a team that writes Python can have, with two small files of its own, and then lists what stays with Haro.

## What is usually done

A testing tool is written for one language, and knows it well. A tool that serves several languages usually does the least for all of them: it starts the tests and counts those that passed. What a tool knows of the program itself, which function calls which, and which test runs which function, stays inside the tools of each language, each with its own words and its own file formats.

## The principle of this chapter

**For a program in any language, Testoor starts the tests, judges the claims and writes the record (Parts II and III); when a tool written for that language prints the program's functions and calls, and each test prints the name of each function that it runs, Testoor also draws the graph, checks it against a run, chooses the tests to run after a change and gives each function a grade (Part IV and chapter 27), and a team that does not write in Haro installs the Testoor program alone; for a program written in Haro, Haro gives the graph and Testoor finds what each test runs, and Testoor does all that the other parts show: it lists the functions that can make two runs differ and gives a test its clock and its interruptions (Part V), tries many inputs and every input inside a limit (Part VI), puts mistakes in on purpose (Part VII), runs the cases of the languages made in Haro (Part IX), and keeps or refuses a refinement at the gate (Part X).**

## Before the first command

This chapter needs Testoor, which chapter 9 builds, and Python 3; it needs nothing of Haro. Its files are in the folder `shop-python` of this book's examples, in the working folder of the book that chapter 9 makes. Type each command in a command window opened in that working folder, without the sign `>` that the page puts before it. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out, and, alone on a line, for lines left out.

## The shop, written in Python

The program is the shop of chapter 18, written again in Python: four functions on a list of prices.

```file shop-python/shop.py
```

`average` calls `total`, and `receipt` calls `total` and `largest`. Those three calls are what a graph of this program must show.

## A tool of the language prints the graph

For a program written in Haro, Haro itself tells Testoor the functions and the calls (chapter 18). For a Python program, somebody else must. Python reads its own programs well: a part of Python named `ast` gives a program's text as a tree of its parts. The file below uses it. It is 47 lines long, and it belongs to the team, not to Testoor.

```file shop-python/graph_lines.py
```

You do not need to read every line. The tool prints one fact on each line, with the sign `|` between the parts of a fact. Run it on the shop. The sign `>` near the end of the command sends what the tool prints into the file named after it.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```file shop-python.lines.txt
```

| The line | What it says |
|---|---|
| `LANG|python` | the language of the program |
| `LOOKED|late` | a statement by the tool, explained in the next section |
| `FILE|shop-python/shop.py` | the file that the lines below belong to |
| `FUNC|total|3` | a function, `total`, which begins at line 3 of the file |
| `CALL|average|total|static` | a call: `average` calls `total`. `static` means that the tool found the call by reading the program, without running it |

Give the lines to Testoor. `testoor graph --lines` reads such a file and writes Testoor's record of the graph; `--out` names the file to write.

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which the record calls nodes, and three calls, which it calls edges: the same graph as the Haro shop of chapter 21.

## Who answers for the graph

The word `complete` matters. A graph is complete when it holds every call of the program. Testoor uses the graph to leave tests out after a change (chapter 21), so a graph that says `complete` and misses a call would make Testoor leave out a test that the change concerns.

One kind of call escapes a reading of the program: a call of a function whose name is made while the program runs, which Testoor's records call a call `by a name built at run time`. In Python, `getattr(obj, name)()` is such a call. For a program in Haro, Testoor reads the program's files itself for Haro's forms of such a call (chapter 20). It does not know Python's forms, and it reads no Python file. So the tool of the language must answer. `LOOKED|late` is its answer: the tool looked for such calls in every file that it lists, and printed a line `CALL|function|*|late|n` for each function that holds one. The tool above counts as such every call that it cannot follow to a function of the file, and it refuses a file that holds anything other than functions. Testoor's line says whose statement `complete` is: the tool's.

What does Testoor record when the tool does not say that it looked? Save the same lines without that statement.

```save shop-python.unsaid.txt
LANG|python
FILE|shop-python/shop.py
FUNC|total|3
FUNC|largest|6
FUNC|average|9
FUNC|receipt|12
CALL|average|total|static
CALL|receipt|total|static
CALL|receipt|largest|static
```

```run err
> testoor graph --lines shop-python.unsaid.txt --out shop-python.unsaid.json
testoor graph: 4 nodes, 3 edges, not complete: calls by a name built at run time not looked for: the tool that wrote the lines does not say that it looked
```

The same functions and the same calls, and a record that is not complete. Nobody looked, so Testoor does not say that the graph holds every call.

## Each test names what it runs

A graph says what a test can run. To know what a test did run, Testoor needs the test to say it: one line `[testoor node NAME]` for each function of the program that the test runs. In Haro, Testoor gets these names by putting a probe in a copy of the program (chapter 19). In Python, the language has a hook for it: `sys.setprofile` asks Python to call a function of yours each time the program enters a function. The file below holds the three functions that print Testoor's lines, as in chapter 48, and this watcher.

```file shop-python/testoor_lines.py
```

A test brings this file in, and is otherwise the test of chapter 48.

```file shop-python/average_test.py
```

The folder holds a second test written in this way, of `largest`, and a manifest that lists both. Run them with the graph. `--graph` gives the run the record of the graph, `--ladder` asks for a grade for each function (chapter 27), and `--prose` asks for the record as text for a person.

```run
> testoor run shop-python/manifest.json --graph shop-python.graph.json --ladder --prose
KEPT        shop-python/average_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/largest_test.py  1 stops: 1 kept  (… s)
owned 2 tours, run 2 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 3 reached (three figures, never summed)
  ladder: 3 exemplified, 0 observed, 1 named, of 4 owned
…
exit 0
```

Both tours are `KEPT`: each ran to its end with its claim true. The line `graph` counts the four functions of the graph, `owned`, and the three that the tests ran, `reached`. The line `ladder` gives the grades: three functions are `exemplified`, which means that a test that kept its claims ran them; one is `named`, which means that no test ran it. That one is `receipt`.

## The graph, checked against the run

The tool said that the graph is complete. A run can contradict it. Write the record of the run into a file, in JSON, a format of text for data, with `--json`.

```run
> testoor run shop-python/manifest.json --graph shop-python.graph.json --ladder --json > shop-python.run.json
```

`testoor recall` compares the two records: the functions that each test ran, and the functions that the graph says the test can reach from the names in its text (chapter 20).

```run err
> testoor recall shop-python.run.json --graph shop-python.graph.json --out shop-python.recall.json
testoor recall: 2 tour(s) ran 3 function(s) of the graph's 4, 3 (tour, function) pair(s); the tours' names reach 3 of the pairs and 0 lie beyond them, over 0 function(s) the run entered at 0; the graph is complete
```

`0 lie beyond them`: no test ran a function that the graph does not reach from what the test names. On this run, the graph and the run agree. A tool that missed a call would be found here, at the first test that ran through the call.

## Which tests after a change

Now the question of chapter 21, on a Python program: the team changes `largest`. Which tests does the change concern? `--changed` names the function, `--tours` the folder of the tests, and `--suffix` the end of a test's file name. The folder holds three files whose names end so: the two tests above, and `shop_test.py`, older tests of the same program written for another testing tool, which chapter 51 reads.

```run err
> testoor impact shop-python.graph.json --changed largest --tours shop-python --suffix _test.py
{"testoor":"logbook","kind":"impact",…"changed":["largest"],…"complete":true,…"names":["largest","receipt"],"selected":["largest_test.py","shop_test.py"],"skipped":["average_test.py"],"reach":["largest","receipt"],…}
testoor impact: selected 2 of 3 tours; the change reaches 2 node(s) by calls the compiler bound, …
```

The change reaches `largest` and its caller `receipt`. Testoor selects the two files of tests whose text names one of them, `largest_test.py` and `shop_test.py`, and leaves `average_test.py` out. The words `by calls the compiler bound` were written for Haro, whose compiler, the program that reads a Haro program before it runs, finds the calls; here they mean the calls that the tool printed as `static`.

Ask the same question of the graph whose tool did not say that it looked.

```run err
> testoor impact shop-python.unsaid.json --changed largest --tours shop-python --suffix _test.py
{"testoor":"logbook","kind":"impact",…"complete":false,…"selected":["average_test.py","largest_test.py","shop_test.py"],"skipped":[],…}
testoor impact: selected 3 of 3 tours; …; the record is not complete, so every tour is selected: calls by a name built at run time not looked for: the tool that wrote the lines does not say that it looked
```

Every test is selected. A graph that does not say that it holds every call cannot say which tests a change does not concern, in Python as in Haro.

## The two lists

Here is what the runs above and those of chapters 48, 50 and 52 show for a program in any language, and what the other parts of the book show for a program written in Haro.

| What Testoor does | For a program in any language | More, for a program written in Haro |
|---|---|---|
| Starts the tests and judges the claims (Parts II and III) | from a manifest; the test prints three kinds of line | Testoor finds the tests of a folder, reads each test before it runs, and names a claim not reached by its words (chapter 8) |
| Draws the graph (chapter 18) | from the lines of a tool that the team has for its language | from Haro itself; the team writes no tool |
| Knows what each test ran (chapter 19) | from lines that the test prints, by a watcher of its language | from a probe that Testoor puts in a copy of the program; no test changes |
| Checks the graph against a run, and chooses the tests after a change (chapters 20 and 21) | when the tool says that it looked for the calls that it cannot name | Testoor reads the files itself for such calls |
| Gives each function a grade, and requires a grade (chapter 27 and chapter 50) | three grades: no test ran it, a test ran it, a test that kept its claims ran it | two grades more: true for many inputs, and true for every input inside a limit (chapters 28 and 29) |
| Makes a run repeatable (Part V) | a number drawn for each run and recorded, given to the test; a deadline | Testoor lists the functions that can make two runs differ, and gives the test its clock and its interruptions |
| Puts mistakes in on purpose (Part VII) | | yes |
| Runs the cases of a language made in Haro, and keeps or refuses a refinement at the gate (Parts IX and X) | | yes |
| Writes the report (chapter 52) | yes | yes |

The first column needs the Testoor program and nothing else of Softanza. Its last rows are empty for one reason: each of them needs a reading of the program that knows the language, to change a line of it or to check a sentence of it, and Testoor reads Haro.

## What I chose not to do

I refused to let Testoor read a Python file with Haro's rules. An earlier state of Testoor did, when a person gave it the folder of the program to read: it found none of Haro's forms in the Python file, and recorded the graph as complete. I found it while I wrote this chapter, on this chapter's own example, and changed Testoor: a file that is not Haro's is never read by Haro's rules, and a graph in another language is complete only on the statement of its tool.

I refused to write Testoor's own reading of Python. The people who make a language read it best. Testoor takes the lines of their tool and says, in its record, whose statement the word `complete` is.

I refused to count a graph as complete by default. Lines that do not say `LOOKED|late` give a graph that is not complete, and every test is selected: slower, and never wrong.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, were written with the change above. One gives the core the three answers that a tool can give: it names its language and says nothing more, it looked and found no call by a made name, it looked and found one. The other gives it a Python file that calls a function by a made name, with the folder to read, and checks that the record is not complete. The core's 207 tests passed on 20 December 2026, at commit bfb469ef6 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

A tool made for Python alone knows what this chapter's 47 lines do not: classes and their functions, functions inside functions, calls through values. The tool of this chapter refuses a file that holds a class. A team with a large Python program needs a larger tool, and may find one already written for another purpose, since many tools read Python's calls. Testoor's side of the work stays the same few kinds of line.

## What is built, what is designed

Everything that this chapter runs is built: the graph from a tool's lines, with the language and the tool's statement recorded; the grade of each function from the lines that a test prints; the check of the graph against a run; the choice of tests after a change.

Two things are designed for a program in another language. For a test that failed, `testoor explain` prints the command that runs it again (chapter 47); for a test started from a manifest, that command will name the manifest. And the report and the lines for a person will name the tool of the language where they name Haro's compiler today.

For a program written in Haro, what is built next is the highest grade: the proofs of Haro's checker, kept by Testoor as grade 5 (chapter 30).

## Try it yourself

Add a function to a copy of `shop-python/shop.py` that calls another by a made name: `def pick(name, prices): return globals()[name](prices)`. Before you run the tool on the copy, write down the line that you expect the tool to add, and what `testoor graph` will say of the graph. Then run both.

Then a question for you: a test of `pick("largest", [4, 10, 6])` names `pick` in its text, and runs `largest`. What will `testoor recall` say of that test, and why is it useful to a team whose graph is not complete?

The next chapter follows a team from its first day with Testoor to the day when its server refuses a change.
