---
id: a-check-that-needs-no-expected-result
part: 7
number: 32
title: A check that needs no expected result
subject: three ways of one operation checked against each other, with no expected result written
says: "To sort a list is to put its items in order, and Softanza's library gives three ways to sort one: change the list itself, get a new list and keep the old one, or sort it as one step in a chain of steps written on one line; the three must give the same order, so Testoor can check them on hundreds of lists that it makes, and no person writes one expected result; the same check covers every operation written in these three ways whose methods take no parameter and whose results do not change by chance."
stage:
  built: "testoor excursions finds, in a program's graph, each operation written in three ways and writes a test of the three relations between them; with --input, the test takes its input from testoor property, which runs it on the lists of a domain and shrinks a list on which a relation fails; on Softanza's library, the test of its own triples runs on the inputs that Testoor holds for each class, and a refinement point's options are walked with the same tours (Testoor's protocol, version 3, sections 6.12 and 6.15); every run of this chapter"
  designed: "for Testoor on Haro, a claim that says how closely its two results must agree: exactly, exactly but for a named loss, or within a stated tolerance (the plan for Testoor on Haro, phase 5)"
  next: "the test of the library's own triples run by testoor property on inputs that Testoor makes, as this chapter runs the test of a class of the book (Testoor's protocol, version 3, section 6.12)"
status: draft
---

This chapter is about a check whose expected result nobody writes. A test usually says what a program must give: the total of 4, 10 and 6 is 20. Each such result is a claim, and Testoor, this book's testing framework, calls one run of a test a tour. Here the program is checked against itself: when one operation is written in three ways, the three must agree, and that agreement can be checked on any input, with no expected result written by a person. Softanza, the platform of this book's programs, writes many of its operations in three ways. I show the three ways in a class of this book's examples; how Testoor writes the check from the program's graph, its record of the program's functions and of which calls which (chapter 18); and how it runs the check on two hundred lists that it makes.

## What is usually done

Programmers know two kinds of check without a written result. A metamorphic test runs the program on two related inputs and checks a relation between the results: a list and the same list reversed must have the same total. A differential test gives one input to two programs, or to two ways of one program, and checks that they agree: compilers are tested this way, one program compiled by two compilers and what the two print compared. This chapter's check is of the second kind. Such checks are usually written by hand, one for each operation that a person thinks of.

## The principle of this chapter

**To sort a list is to put its items in order, and Softanza's library gives three ways to sort one: change the list itself, get a new list and keep the old one, or sort it as one step in a chain of steps written on one line; the three must give the same order, so Testoor can check them on hundreds of lists that it makes, and no person writes one expected result; the same check covers every operation written in these three ways whose methods take no parameter and whose results do not change by chance.**

::: figure ch32-agree
Three ways to sort the same list must give the same order, so Testoor checks them on lists it makes, with no expected result written.
:::

## Before the first command

The commands run in the working folder of chapter 9, Haro's folder `spike` with this book's examples; Haro is Softanza's programming language. They use three folders of the book's examples: `sorter`, a class of prices written as Softanza's library writes its classes; `testoor`, which holds Testoor's input file (chapter 28); and `first-test`, which holds the functions that write a test. Open a command window in the working folder and type each command after the sign `>`, without the sign. Under each run, the page gives its day and the commit it used, a commit being one saved state of Haro's files; `exit:` gives the exit code, the number that a command gives back when it ends, when it is not 0.

## Three ways of one operation

A class describes a kind of thing that a program makes: here a list of prices, `PriceList`, made with `new PriceList(...)`. Its methods, its functions, are written after `def`, and `vPrices`, the list that it holds, is kept between two calls. Read the class.

```file sorter/price_list.haro
```

`Sort()` changes the list that the object holds, in place. `Sorted()` gives a new list in order and leaves the object's list as it was. `SortQ()` changes the list, as `Sort()` does, and gives back the object itself, `this`, so that another call can follow on the same line: `oP.SortQ().Content()`. `Content()` gives the list that the object holds. The class writes its second operation, the reverse order, in the same three ways: `Reverse()`, `Reversed()` and `ReverseQ()`. Both operations use the two functions of `sorter/order.haro`.

```file sorter/order.haro
```

`InOrder()` gives a copy of a list in order, and `Backwards()` a copy from its last item to its first. In Haro, `vOut = vItems` makes a copy: the two names hold two lists, and changing one leaves the other as it was. `vOut + vItems[nI]` adds an item at the end of `vOut`; `while` repeats its lines as long as its condition holds, and `step -1` counts down. Three claims hold for every list, and none names a result:

| The claim | What it compares |
|---|---|
| `Sort`, which changes the object's own list, holds what `Sorted` gives | the list after `Sort()`, beside the list that `Sorted()` gives |
| `Sorted` leaves its object as it was | the list after `Sorted()`, beside the list of an object just made from the same input |
| `SortQ` gives the object that `Sort` leaves | the list of what `SortQ()` gives, beside the list after `Sort()` |

## The check, written from the graph

Write the graph of the class's file first. In what Testoor prints, `…` stands for what the page leaves out; `complete` says that the graph holds every call of the program (chapter 18).

```run err
> testoor graph sorter/price_list.haro --out sorter.graph.json
testoor graph: 10 nodes, 6 edges, complete
```

`testoor excursions` reads the graph and finds each operation written in three ways, which it calls a triple: three methods of one class, a name such as `Sort`, its past form, `Sorted` (or `Trimmed`, `Copied`), and the name ending in `Q`. Testoor calls the check of a triple an excursion, and writes the excursions as a test, which Testoor then runs as a tour. The test goes into the file named after `--tour`:

- `--root sorter` names the folder that the graph's file names start from;
- each `--load` names a file that the test loads, its path read from the test's own folder, `sorter`: the class, the functions that write a test, and the input file;
- `--input xs` says that the test takes its list from the input that `testoor property` gives each run, under the name `xs`;
- `--show TestoorShown` names the function, from the input file, that writes a list as text, so that two lists are compared as two texts, item by item.

```run err
> testoor excursions sorter.graph.json --root sorter --load price_list.haro --load ../first-test/narrated.haro --load ../testoor/testoor_input.haro --input xs --show TestoorShown --tour sorter/three_ways.haro --out sorter.excursions.json
testoor excursions: 2 triple(s) in 1 class(es); 2 walked, 6 claim(s); not walked: 0 take parameters, 0 of chance, 0 with no domain, 0 unread; the tour written to sorter/three_ways.haro
```

| The part | What it says |
|---|---|
| `2 triple(s) in 1 class(es)` | sorting and reversing, each written in three ways, in `PriceList` |
| `2 walked, 6 claim(s)` | both triples are walked, that is, checked in the test, three claims each |
| `0 take parameters` | a triple whose methods take a value, such as `Trim(cChar)`, is left out: the test gives them none |
| `0 of chance` | a triple whose name holds `random` or `shuffle` is left out: its result changes from one call to the next |
| `0 with no domain` | on Softanza's library, a class's own domain is the few inputs that Testoor holds for it; here `--input` gives every class its input |
| `0 unread` | Testoor read the first line of every method |

Read the start of the test, and the part that checks reversing. Its claims say `answers` where this page says `gives`.

```file sorter/three_ways.haro 1-30
```

`xTestoorInput = TestoorInput("xs")` reads the list that Testoor gives the run. `try` runs the lines up to `catch`, and when one of them stops with an error, the lines after `catch e` run instead, with the error's text in `e`. The text of that last claim is joined only while the test runs, `"raise " + "nothing"`, so Testoor counts the claim only when an error happens, and the six claims do not include it.

## Two hundred lists

`testoor property` runs the test once for each list that it takes from a domain, the kind of input written after `--domain` (chapter 28): here, lists of 0 to 10 whole numbers from -20 to 20, two hundred of them, made from a seed, a starting number, 5 when `--seed` names none, so the same command makes the same lists again.

```run err
> testoor property sorter/three_ways.haro --domain "xs list 0..10 of int -20..20" --tries 200
{"testoor":"property",…"tried":2,…"held":false,"counterexample":{"xs":[0,-1]},"shrinks":5},"found":{"xs":[17,7,-6]},"grade":null,"runs":28}
testoor property: three_ways did not hold: counterexample {"xs":[0,-1]}, the run's state diverged, after 5 shrink(s) from {"xs":[17,7,-6]}, the input 2 of those tried (…)
exit: 1
```

A claim did not hold, `held` being the record's word for a claim that was true, on the second list, `[17, 7, -6]`. Testoor shrank that list, in five steps, to `[0, -1]`: 2 runs on the lists made from the seed, and 26 on simpler lists, 28 in all. `the run's state diverged` says that a claim's result was different, and the run went on to its end. No person wrote what `[17, 7, -6]` reversed must be: the three ways disagreed, and that was enough.

To see which claim, run the test on the one list `[0, -1]`. A manifest, the file that tells `testoor run` what to run (chapter 17), can give a tour an environment variable, a named value that a program passes to the programs it starts: here `TESTOOR_INPUT`, in which Testoor gives a test its input. In it, `file` names the test from the working folder, `cwd` the folder the tour runs in, `argv` the command that starts it, `by` who starts the run, `topic` what it is about, and `readable` says that Testoor can read the test's file. Save it beside the test.

```save sorter/one_list.json
{"run":{"by":"a person","root":"sorter","topic":"one list"},
 "tours":[{"file":"sorter/three_ways.haro","cwd":"sorter","argv":["haro","three_ways.haro"],"env":{"TESTOOR_INPUT":"{\"xs\":[0,-1]}"},"readable":1}]}
```

```run
> testoor run sorter/one_list.json --prose
DIVERGED    sorter/three_ways.haro  1 stops: 5 kept, 1 diverged  seed …  (… s)
    diverged  (the tour)  (… s)
        diverged  PriceList.Reversed leaves its object as it was
…
exit 1
```

Five claims were kept, Testoor's word for claims that held, and one diverged: `Reversed` did not leave its object as it was. Read it.

```file sorter/price_list.haro 36-39
```

`Reversed()` calls `Reverse()`, which changes the object's own list, and then gives that list. It gives the right list, and also changes its object, so the claim cannot hold on a list that is different when read backwards; `[0, -1]` is such a list, and the shrink, which tries simpler lists, ended on it.

## The class corrected

The correction gives the reversed copy without touching the object's list: `return Backwards(vPrices)`. Save the class corrected, under another name.

```save sorter/price_list_fixed.haro
# PriceList, with Reversed() corrected: it gives the list in reverse order and leaves its object's list as it was.

load "order.haro"

class PriceList
    vPrices = []

    def init(vGiven)
        vPrices = vGiven
    end

    def Content
        return vPrices
    end

    def Sort
        vPrices = InOrder(vPrices)
    end

    def Sorted
        return InOrder(vPrices)
    end

    def SortQ
        Sort()
        return this
    end

    def Reverse
        vPrices = Backwards(vPrices)
    end

    def Reversed
        return Backwards(vPrices)
    end

    def ReverseQ
        Reverse()
        return this
    end
end
```

Write its graph and its test as before, and run the test on the same two hundred lists.

```run err
> testoor graph sorter/price_list_fixed.haro --out sorter-fixed.graph.json
testoor graph: 10 nodes, 6 edges, complete
```

```run err
> testoor excursions sorter-fixed.graph.json --root sorter --load price_list_fixed.haro --load ../first-test/narrated.haro --load ../testoor/testoor_input.haro --input xs --show TestoorShown --tour sorter/three_ways_fixed.haro --out sorter-fixed.excursions.json
testoor excursions: 2 triple(s) in 1 class(es); 2 walked, 6 claim(s); not walked: 0 take parameters, 0 of chance, 0 with no domain, 0 unread; the tour written to sorter/three_ways_fixed.haro
```

```run err
> testoor property sorter/three_ways_fixed.haro --domain "xs list 0..10 of int -20..20" --tries 200
{"testoor":"property",…"tried":200,"exhaustive":false,"held":true},"grade":"generalised","runs":200}
testoor property: three_ways_fixed held on 200 inputs, seed 5: grade 3, generalised (…)
```

Every run kept its claims, on all two hundred lists: grade 3, a claim true on many inputs (chapter 27), and not one expected result was written.

## The choices of the design

The check is not written by hand for each operation. Testoor writes it from the graph, for every operation that it finds in three ways whose methods take no parameter, so an operation added to the class tomorrow, with names of the same pattern, is checked once the graph and the test are written again.

Testoor does not walk a triple whose result changes from one call to the next. An operation whose name holds `random` or `shuffle` gives another result at each call, so its three ways cannot agree, and Testoor names it in its record as of chance instead of walking it.

## The tests behind this chapter

A test of Testoor's core, the main part of its program, checks "a tour walked once per input: every triple on the input testoor property gives, compared with the function named"; Testoor also keeps, with output a person checked as right, the excursions of a small program written for that purpose, five triples of which two are walked. All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. On the library itself, on 29 November 2026, Testoor found 139 operations written in three ways in 40 classes and walked 77 of them, those that take no parameter, are not of chance and have a domain: 1,515 claims. 65 of the 77 held every relation on every input; the test names the 12 others with their inputs, two of them refusals by design and ten for the library's authors to decide (Testoor's protocol, the document that describes its records, in its version 3, section 6.12).

## Where the usual way is better

A comparison written by hand can set any two results side by side that a person knows must agree, where Testoor finds only the three ways that their names tell it. And a check of agreement says nothing when the three ways share one mistake: if `InOrder()` put the prices from the largest to the smallest, `Sort()`, `Sorted()` and `SortQ()` would agree on the wrong order, and every claim of this chapter would hold. A claim with a written expected result, that `[3, 1, 2]` in order is `[1, 2, 3]`, finds that.

## What is built, what is designed

The runs above used `testoor excursions`, which finds each operation written in three ways in a program's graph and writes the test of their three relations; with `--input`, the test takes its list from `testoor property`, which runs it on the lists of a domain and shrinks a list on which a relation fails. On Softanza's library, the test of its own triples runs on the inputs that Testoor holds for each class. The library also walks the same tours over the options of a refinement point, a place where Softanza's refinable code offers several ways to do one thing, and Testoor names each option whose claims differ (Testoor's protocol, version 3, section 6.15).

A design is a document that describes a thing before its code is written. For Testoor on Haro, a claim that says how closely its two results must agree is designed: exactly, exactly but for a named loss, or within a stated tolerance; the plan for Testoor on Haro describes it as its fifth step.

The test of the library's own triples, run by `testoor property` on inputs that Testoor makes, as this chapter runs the test of a class of the book, is the step after this one.

## Try it yourself

Add to the corrected class a third operation in three ways, `Double()`, `Doubled()` and `DoubleQ()`, each price multiplied by 2, write the graph and the test again, and run it on the same domain. How many triples and claims does Testoor find now, without a line of the test written by you?

Then a question for you: the three ways of sorting would agree if `InOrder()` put the prices from the largest to the smallest. Write the one claim, with an expected result, that would find that mistake, and say how closely it must compare, as the plan's fifth step describes.

The next chapter shows how Testoor's own verdicts are checked.
