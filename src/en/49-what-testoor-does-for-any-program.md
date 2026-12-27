---
id: what-testoor-does-for-any-program
part: 11
number: 49
title: What Testoor does for any program, and what it does more with Haro
subject: what Testoor does for a program in any language, and what it adds for a program written in Haro
says: "For a program in any language, Testoor starts the tests, judges the claims and writes the record (Parts II and III); with two small files that the team writes, one that prints the program's functions and calls and one by which each test names the functions that it runs, Testoor also draws the graph, checks it against a run, chooses the tests to run after a change and gives each function a grade (Part IV and chapter 27); such a team installs the Testoor program alone. For a program written in Haro, Haro gives the graph, Testoor finds by itself what each test runs, and Testoor does what the other parts show: it lists the functions that can make two runs differ and gives a test its clock and its interruptions (Part V), tries a claim on many inputs that it chooses itself (Part VI), puts mistakes in on purpose (Part VII), runs the cases of the languages made in Haro (Part IX), and keeps or refuses a refinement at the gate (Part X)."
stage:
  built: "testoor graph --lines reads a program's functions and calls from lines that a tool of its language prints; the lines name the language, and say whether the tool looked for the calls that it cannot follow: without that statement the graph is recorded as not complete, and a choice of tests made from it takes every test; for a program in another language Testoor compares names as they are spelled, and takes every word of a test's text as a name that the test may call; testoor run reads the lines by which a test names the functions that it runs, and gives each function a grade; testoor recall and testoor impact work on these records (Testoor's protocol, version 2, section 3, and version 3, sections 6.7, 6.10 and 6.23); every run of this chapter"
  designed: "for a test in another language started from a manifest, the command that runs it again, printed by testoor explain; a report whose sentences name the tool of the language where they name Haro's compiler today; a reader that finds the claims of a Python test before the test runs (Testoor's protocol, version 3, section 6.23)"
  next: "the proofs of Haro's checker kept by Testoor as grade 5, for a program written in Haro (chapter 30)"
status: draft
---

This chapter puts two lists next to each other: what Testoor does for a program in any language, and what it adds for a program written in Haro. Testoor is the testing framework of this book. Softanza is the platform that it was made for, and Haro is Softanza's programming language. Testoor calls one run of a test a tour. A claim is a result that a test says must come. A record is what Testoor writes about a run or about a program, as a text for a person or as a file.

A graph, in this book, is a drawing of a program in which each function is a dot and each call from one function to another is a line (chapter 18). Testoor keeps it as a record that lists the dots and the lines.

Chapter 48 tested a program written in Python, a programming language that Softanza did not make, with the Testoor program alone: Testoor started the test and judged its claims. Parts IV to X showed much more than that, on programs written in Haro. This chapter shows how much of it a team that writes Python can have, with two small files of its own. One is a tool that prints the program's functions and calls. The other makes each test say which functions it runs. Then the chapter lists what needs Haro.

## What is usually done

A testing tool is written for one language, and knows it well. A tool that serves several languages usually does the least for all of them: it starts the tests and counts those that passed. What a tool knows of the program itself, which function calls which, and which test runs which function, is kept inside the tools of each language, each with its own words and its own file formats.

## The principle of this chapter

**For a program in any language, Testoor starts the tests, judges the claims and writes the record (Parts II and III); with two small files that the team writes, one that prints the program's functions and calls and one by which each test names the functions that it runs, Testoor also draws the graph, checks it against a run, chooses the tests to run after a change and gives each function a grade (Part IV and chapter 27); such a team installs the Testoor program alone. For a program written in Haro, Haro gives the graph, Testoor finds by itself what each test runs, and Testoor does what the other parts show: it lists the functions that can make two runs differ and gives a test its clock and its interruptions (Part V), tries a claim on many inputs that it chooses itself (Part VI), puts mistakes in on purpose (Part VII), runs the cases of the languages made in Haro (Part IX), and keeps or refuses a refinement at the gate (Part X).**

The first of the two sentences is the subject of this chapter's runs. The second names what the other parts of the book show; the section "The two lists" says each of its words in plain terms.

::: figure ch49-two-files
With two small files of its own, a team that writes Python gets the graph, the grades, the choice of tests after a change and the check of the graph against a run.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, the place where Haro's files are kept, with this book's examples copied into it. Among them is the folder `shop-python`. The chapter needs Testoor, which chapter 9 builds, and Python 3. It uses nothing of Haro: any other folder that holds `shop-python` can be used in the same way.

Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out. Alone on a line, `…` stands for lines left out.

## The shop, written in Python

The program is the shop of chapter 18, written again in Python: four functions on a list of prices.

```file shop-python/shop.py
```

`def` begins a function in Python. `average` calls `total`, and `receipt` calls `total` and `largest`. Those three calls are what a graph of this program must show.

## First file: the graph's lines

For a program written in Haro, Haro itself tells Testoor the functions and the calls (chapter 18). For a Python program, somebody else must. Python reads its own programs well: a part of Python named `ast` gives a program's text as a tree of its parts. The file below uses it. It is 90 lines long, and it belongs to the team, not to Testoor.

```file shop-python/graph_lines.py
```

You do not need to read every line. The tool prints one fact on each line, with the sign `|` between the parts of a fact. Run it on the shop. The sign `>` near the end of the command is typed: it sends what the tool prints into the file whose name follows.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```file shop-python.lines.txt
```

| The line | What it says |
|---|---|
| `LANG|python` | the language of the program |
| `LOOKED|late` | a statement by the tool, which the next section explains |
| `FILE|shop-python/shop.py` | the file that the lines below belong to |
| `FUNC|total|3` | a function, `total`, which begins at line 3 of the file |
| `CALL|average|total|static` | a call: `average` calls `total`. `static` means that the tool found the call by reading the program, without running it |

Give the lines to Testoor. `testoor graph --lines` reads such a file and writes Testoor's record of the graph; `--out` names the file to write.

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which the record calls nodes, and three calls, which it calls edges. The rest of the line is read in the next section. Here is the graph that the record holds; it is the graph of the Haro shop of chapter 21, with Python's names.

::: plate The graph of the shop written in Python
```graph shop-python.graph.json
```
:::

## Who says the graph is complete

The word `complete` matters. A graph is complete when it holds every call of the program. Testoor uses the graph to leave tests out after a change (chapter 21). A graph that says `complete` and misses a call would make Testoor leave out a test that the change concerns.

Some calls cannot be followed by reading a program. One kind is a call of a function whose name is made while the program runs, which Testoor's records call a call `by a name built at run time`: in Python, `globals()[name](prices)` calls the function whose name the text `name` holds. In Python, a call of a function kept in a value is another kind: after `f = largest`, the call `f(prices)` does not show which function it calls.

For a program in Haro, Haro names the calls that it cannot follow (chapter 20), and Testoor looks for them a second time in the program's files. Testoor does not know Python's forms. So the tool of the language must say that it looked. `LOOKED|late` is that statement; `late` is Testoor's word for a call whose function is known only late, when the program runs. The statement says two things. In every file that it lists, the tool looked for the places where it cannot follow the program to a function of the file. And for each function that holds `n` such places, it printed a line `CALL|function|*|late|n`.

This tool takes the careful side. A call of a function of Python itself, such as `sum`, leaves the program and is not counted. Anything else that it cannot follow, it counts. What it cannot read at all, it refuses: a line of code outside a function, and two forms of Python written at the top of a file, a class and a function with a decorator.

Testoor's line repeats whose statement `complete` is: `the tool that wrote the lines says that it looked`, and `(python)` is the language that the lines name. The statement is as good as the tool. Python gives a program many ways to reach a function, and a later section shows how a run checks the statement.

Here is a program with a place that the tool cannot follow. Save it.

```save shop-python/asked.py
def total(prices):
    return sum(prices)

def largest(prices):
    return max(prices)

def ask(name, prices):
    return globals()[name](prices)
```

`ask("largest", [4, 10, 6])` calls `largest`; `ask("total", [4, 10, 6])` calls `total`. Before you run the tool, say which line it will print for `ask`.

```run
> python shop-python/graph_lines.py shop-python/asked.py > asked-python.lines.txt
```

```file asked-python.lines.txt
```

`CALL|ask|*|late|2`: two places in `ask` where the tool cannot follow the program. One is `globals()`, which gives every name of the program. The other is the call of the function that it gives. The sign `*` is written in the place of the function called, which the tool does not know.

```run err
> testoor graph --lines asked-python.lines.txt --out asked-python.graph.json
testoor graph: 3 nodes, 0 edges, not complete: 1 node(s) dispatching by a name built at run time; the first: ask (shop-python/asked.py)
```

The graph is not complete, and Testoor says why and where: one function calls by a name built at run time, which the line words as `dispatching`, and that function is `ask`. Chapter 21 prints the same kind of line for a Haro program whose function `Ask()` does what `ask` does here.

And when the tool does not say that it looked? Save the lines of the shop without that statement.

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

The same functions and the same calls as the shop's, and a record that is not complete. Nobody says that they looked, so Testoor does not say that the graph holds every call.

## Second file: what each test runs

A graph says what a test can run. To know what a test did run, Testoor needs the test to say it: one line `[testoor node NAME]` for each function of the program that the test runs. For a program in Haro, Testoor gets these names by itself: it makes a copy of the program in which each function writes its name when it runs (chapter 19). Python has its own way. `sys.setprofile` asks Python to call a function of yours each time the program enters a function. The file below holds three functions that print Testoor's lines, and a watcher that uses `sys.setprofile`.

```file shop-python/testoor_lines.py
```

`plan` prints the number of claims that the test will make. `stop` opens a step, a part of a test; `stop` is Testoor's printed word for a step. `check` prints a claim with its words, as true (`ok`) or not (`fail`). The watcher, `_watch`, prints the name of each function of `shop.py` the first time that a test runs it.

A test loads this file with `import`, Python's word for loading the code of another file.

```file shop-python/average_test.py
```

The folder holds a second test written in this way, `largest_test.py`, which makes one claim about `largest`. It also holds a manifest that lists the two. A manifest is a list of tests written in JSON, a format of text for data: for each test, its file, the command that starts it and the folder to start it in (chapter 48).

Run the two tests with the graph. `--graph` gives the run the record of the graph. `--ladder` asks for a grade for each function; Testoor prints the grades on a line named `ladder`. `--prose` asks for the record as text for a person.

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

| The line | What it says |
|---|---|
| `KEPT … 1 stops: 1 kept  (… s)` | the tour ran to its end with its claims true: one step, one claim true, which Testoor prints as `kept`, and the time in seconds |
| `owned 2 tours, run 2` | two tests in the manifest, two tests started. Testoor writes that the two numbers are never added: one counts what is listed, the other what was started |
| `claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged` | the claims by verdict, a verdict being what Testoor decides about a claim: true; with a result different from the one expected; not reached because the run ended first; not judged |
| `graph: 4 owned, 0 mentioned, 3 reached` | the graph has four functions, and the tests ran three of them. `mentioned` counts functions whose name is in a test's text and that no test runs |
| `ladder: 3 exemplified, 0 observed, 1 named, of 4 owned` | the grades of the four functions of the graph |
| `exit 0` | the exit code, the number that the command gives back when it ends. Testoor prints it as the last line of this text: 0, since every tour ran to its end and no claim is false |

A grade says how strong the evidence for a function is (chapter 27). This run gives three of them, from the lowest to the highest.

| The grade | What it says |
|---|---|
| `named` | the function has a name on the graph, and no test told Testoor that it ran it |
| `observed` | a test ran the function |
| `exemplified` | a test ran the function, and that test ran well: it kept at least one claim, none of its claims was false or not reached, it ran to its end, and its verdict was the same each time if the run started it more than once |

The claims of that test do not need to be about the function: the grade says that the function was part of a test that ran well. Three functions are `exemplified`: `average` and `total`, which the first test runs, and `largest`, which the second runs. The function that is `named` is `receipt`.

## The graph, checked against the run

The tool said that the graph is complete. A run can contradict it. Write the record of the run into a file, in JSON, with `--json`.

```run
> testoor run shop-python/manifest.json --graph shop-python.graph.json --ladder --json > shop-python.run.json
```

`testoor recall` compares the two records. From the run, it takes the functions that each test ran. From the graph, it takes the functions that each test can reach: those whose names are in the test's text, and the functions that they call (chapter 20).

```run err
> testoor recall shop-python.run.json --graph shop-python.graph.json --out shop-python.recall.json
testoor recall: 2 tour(s) ran 3 function(s) of the graph's 4, 3 (tour, function) pair(s); the tours' names reach 3 of the pairs and 0 lie beyond them, …; the graph is complete
```

A pair is one test with one function that it ran. There are three: the first test with `average`, the first test with `total`, the second test with `largest`. `the tours' names reach 3 of the pairs`: for each pair, the graph leads from the names in the test's text to the function. `0 lie beyond them`: no test ran a function that the graph does not lead to. On this run, the graph and the run agree.

Suppose that the tool missed a call. A test that runs through that call, to a function that its own text does not name, gives a pair that the graph does not lead to: the line counts it, and the record names the function. A team that runs every test with `testoor recall` at regular times checks its tool's statement each time.

## Which tests after a change

Now the question of chapter 21, on a Python program: the team changes `largest`. Which tests does the change concern? `--changed` names the function, `--tours` the folder of the tests, and `--suffix` the end of a test's file name. The folder holds three files whose names end in `_test.py`: the two tests above, and `shop_test.py`, older tests of the same program written for another testing tool, which chapter 51 reads. Testoor writes its record of the choice in JSON, and after it a line for a person.

```run err
> testoor impact shop-python.graph.json --changed largest --tours shop-python --suffix _test.py
{"testoor":"logbook","kind":"impact",…"changed":["largest"],…"complete":true,…"names":["largest","receipt"],"selected":["largest_test.py","shop_test.py"],"skipped":["average_test.py"],"reach":["largest","receipt"],…}
testoor impact: selected 2 of 3 tours; the change reaches 2 node(s) by calls the compiler bound, …
```

| The part | What it says |
|---|---|
| `"testoor":"logbook","kind":"impact"` | what the record is: a record of Testoor, which it calls a logbook, about what a change reaches, which it calls its impact |
| `"complete":true` | the graph holds every call, so Testoor can choose from it |
| `"reach":["largest","receipt"]` | the reach of the change: the function changed, and every function that calls it, directly or through others |
| `"names":[…]` | the names that Testoor looks for in each test's text: here, the names of the reach as they are spelled |
| `"selected":[…]` | the files of tests whose text holds one of those names |
| `"skipped":["average_test.py"]` | the test that the change does not concern |

The words `by calls the compiler bound` name Haro's compiler, the program that reads a Haro program before it runs and finds its calls. For this program they mean the calls that the team's tool printed as `static`.

How does Testoor read a test written in Python? For a test in Haro, it reads the code as Haro does. It leaves out the comments, the notes for a person that a program does not run, and the texts between quotation marks. It does not know where a comment begins in Python. So for a program in another language it takes every word of the test's text as a name that the test may call. It compares names as they are spelled, capital letters included. A test whose comment holds the word `largest` is selected for a change to `largest`: one test too many, and no test left out.

Ask the same question of the graph whose tool did not say that it looked.

```run err
> testoor impact shop-python.unsaid.json --changed largest --tours shop-python --suffix _test.py
{"testoor":"logbook","kind":"impact",…"complete":false,…"selected":["average_test.py","largest_test.py","shop_test.py"],"skipped":[],…}
testoor impact: selected 3 of 3 tours; …; the record is not complete, so every tour is selected: calls by a name built at run time not looked for: the tool that wrote the lines does not say that it looked
```

Every test is selected. A graph that is not complete gives no reason to leave a test out, in Python as in Haro.

## The two lists

The left column below names what Testoor does. The middle column says what a program in any language gets, as the runs above and those of chapters 48, 50, 51 and 52 show. The right column says what a program written in Haro gets more, as the other parts of the book show.

| What Testoor does | A program in any language | More, for a program written in Haro |
|---|---|---|
| Starts the tests, judges the claims, writes the record (Parts II and III) | the tests are listed in a manifest; each prints its steps, its claims and the number of claims that it plans; each has a deadline | Testoor finds the tests of a folder and reads each test before it runs; when a run does not reach a claim, Testoor names the claim by its words (chapter 8) |
| Draws the graph (chapter 18) | from the lines of a tool that the team has for its language | from Haro itself; the team writes no tool |
| Knows what each test ran (chapter 19) | from a line that the test prints for each function, by a watcher of its language | Testoor finds it by itself, on a copy of the program; no test changes |
| Checks the graph against a run, and chooses the tests after a change (chapters 20 and 21) | both, when the tool says that it looked for the calls that it cannot follow; every word of a test counts as a name | Haro names those calls; Testoor reads a test's code as Haro does |
| Gives each function a grade (chapter 27) | the three grades above; two higher ones, `generalised` and `exhausted`, for a claim that a test tries on many inputs, when the test chooses the inputs itself and prints how many it tried | Testoor chooses the inputs itself, many of them or every one inside a limit (chapters 28 and 29) |
| Requires a grade before a change is accepted | a floor, the least evidence that a run must give, which the team writes in a manifest (chapter 50) | a floor that Testoor chooses from who proposes the change (chapter 44) |
| Makes a run repeatable (Part V) | a number chosen at random for each run, recorded, and given to the test for its random choices | Testoor lists the functions that can make two runs differ, and gives the test a clock that the test sets and the interruptions that it asks for |
| Puts mistakes in the program on purpose, to see whether the tests find them (Part VII) | not for another language: needs Haro | built |
| Runs the cases of a language made in Haro, and keeps or refuses a refinement at the gate (Parts IX and X) | not for another language: needs Haro | built |
| Writes the report (chapter 52) | the page of chapter 52 | the same page |

Three words of the last rows belong to other parts of the book. Haro is a language in which other, smaller languages are made; a case is a small test of such a language (Part IX). A refinement is a change proposed to one value of a file that a program reads, and the gate is Testoor's check that keeps or refuses it (Part X).

The middle column needs the Testoor program and nothing else of Softanza. Two of its cells say `needs Haro`, for one reason: to put a mistake in a program, or to check a file written in a language, Testoor must read that language, and Testoor reads Haro.

## The choices of the design

Testoor does not read a Python file with Haro's rules. Haro's rules, read on Python's text, find the wrong things: two slashes begin a comment in Haro and divide a number in Python. A file that is not Haro's is never read by Haro's rules. A graph in another language is complete only on the statement of its tool, and a test in another language is read word by word.

Testoor has no reading of Python of its own. The people who make a language have tools that read it. Testoor takes the lines of such a tool and says, in its record, whose statement the word `complete` is.

A graph is not counted as complete when nothing says so. Lines that do not say `LOOKED|late` give a graph that is not complete, and every test is selected: the run takes longer, and no test is left out wrongly.

## The tests behind this chapter

Four tests of Testoor's core, the main part of its program, check what this chapter says. One gives the core the three statements that a tool can make: it names its language and says nothing more; it looked and found no place that it cannot follow; it looked and found one such place. One gives it a Python file with a call by a name built at run time, and the folder to read, and checks that the record is not complete. One checks that Python's `Total` and `total` are two functions. One reads the words of a Python test, among them a name after two slashes and a name with an accented letter. The core's 215 tests passed on 23 December 2026, on the code of Testoor 3.7.1, commit 664c800 of Testoor's repository, the place where its files are kept with their history; a commit is one saved state of those files.

## Where the usual way is better

A tool made for Python alone knows what this chapter's 90 lines do not: classes and their functions, decorators, calls through values. This chapter's tool refuses the first two, and counts the third as a place that it cannot follow. For a larger Python program, Testoor's repository gives a tool that reads all three, and several files at once: `testoor_graph`, in its folder `python`. What Testoor asks of either is the same few kinds of line.

## What is built, what is designed

Everything that this chapter runs is built. Testoor makes the graph from a tool's lines, and records the language and the tool's statement. It gives each function a grade from the lines that a test prints. It checks the graph against a run, and it chooses the tests after a change.

Three things are designed, which means that Testoor's documents describe them and that they are not built. For a test that failed, `testoor explain` prints the command that runs it again (chapter 47); for a test started from a manifest, that command will name the manifest. The report will name the tool of the language where it names Haro's compiler today. And a reader for Python will find a test's claims before the test runs, so that a claim not reached is named by its words, as chapter 8 shows for Haro.

For a program written in Haro, what is built next is the highest grade: the proofs of Haro's checker, kept by Testoor as grade 5 (chapter 30).

## Try it yourself

Ask Testoor which tests a change to `largest` concerns in the program `asked.py`: give `testoor impact` the graph `asked-python.graph.json`, with the same three options as above. Before you run it, write down how many of the three files of tests will be selected, and the reason that the line for a person will give. Then run it.

Then change `ask` in `shop-python/asked.py` so that the tool can follow its calls: for example, `if name == "largest": return largest(prices)`, then `return total(prices)`. Run the tool and `testoor graph` again. What changed in the tool's lines, and what does Testoor say of the graph now?

The next chapter follows a team from its first day with Testoor to the day when its server refuses a change.
