---
id: further-uses
number: 21
title: Further uses
says: "Four short visits: a sound that only an ear can judge, a small language with its own tests, three versions of one function, and a guide whose commands are tests, as in this book."
status: draft
---

A claim, a run, a verdict, a record: you know how it works on a shop. In this last chapter we take the same four things to places where people seldom write tests. Each visit is short and has its own example. Choose the ones that you like, in any order. The full book, which is free to read online, goes further into each one.

::: figure s21-visits
Four visits, and who gives the verdict in each one.
:::

## A sound

The shop wants a bell that rings when a customer comes in. An agent wrote a small program that makes the sound, two notes that go down. Let it write the file.

```run
> cd bell
```

```run
> haro make_bell.haro
26460 measures written in bell.wav
```

A sound file is a long list of numbers. Each one is a **measure** of the sound at one moment, and 22,050 of them make one second. Here is the test.

```file bell/bell_narrated.haro
```

The first claim counts the measures. `Len(Read("bell.wav"))` is the size of the file in **bytes**, the small units in which a computer stores things. The file begins with 44 bytes that speak to the player, and then each measure takes 2. The second claim uses `ThenPerceived`, which you met in chapter 4: it is for a person.

```run
> cd ..
```

```run
> testoor walk bell --prose
UNPERCEIVED bell/bell_narrated.haro  1 stops: 1 kept, 1 unperceived  …
…
        unperceived  the two notes are calm, like the bell of a door
…
exit 0
```

The numbers are right. So open the file `bell.wav` and listen to it. Go on, it is short.

It is *too* short! The two notes go by too quickly, and they are too high. It sounds like a child's toy, not like the bell of a door. Tell Testoor, with your name and your own words. Type it on one line.

```run err
> testoor perceive bell/heard.json bell-is-calm --verdict no --by "Reader" --said "too fast, and too high" --sense hearing --artefact bell/bell.wav --act "play it once"
testoor perceive: bell-is-calm is no, by Reader in bell/heard.json
```

`perceive` writes the verdict in the file `heard.json`: which claim, yes or no, who, and what they said. `--sense`, `--artefact` and `--act` say what was judged, and how: the sound file, by playing it once. Testoor refuses a yes or a no that has no name and no words. Now give this file to the run.

```run
> testoor walk bell --perceptions bell/heard.json --prose
DIVERGED    bell/bell_narrated.haro  1 stops: 1 kept, 1 diverged  …
…
        diverged  the two notes are calm, like the bell of a door
…
exit 1
```

Your ear has become evidence, and the run says no.

What was wrong? The program writes 22,050 measures for each second, and in the first 44 bytes it tells the player to play 44,100 of them. The sound is played at twice its speed. Not one measure is lost, so a test that counts them sees nothing. This happened in Softanza itself: speech was played at twice its speed while all the tests passed, and a person who listened found it.

To repair the bell, open `make_bell.haro`, find `44100`, and write `22050`. Go into the folder `bell`, make the file again, and come back with `cd ..`. Listen. Then type the `perceive` command again, with `--verdict yes` and your new words, which take the place of the old ones. Testoor does not listen for you: until you do this, the file still says no.

> A machine can count what was delivered. Only a person can say how it sounds.

It is the same for a colour, a page, or a sentence. *In the full book: chapters 35 and 36.*

## A small language

In Part V, the shop wrote its rules in a small language, and a court judged them. But who judges the court? If it accepted everything, your gate would be open, and you would not know.

A language is tested with examples written in it: some that must be accepted, and some that must be refused. They are in one file.

```file gate/court/rules_cases.json
```

Each **case** gives the court something to judge, and says what it must answer. `first` is a part of the first line of the answer, and `refused` says that the answer must be a no. The third case gives it a rule that the shop does not have, a gift.

```file gate/court/gift.rules
```

```run
> cd gate/court
```

```run err
> testoor cases rules_cases.json --language rules
[testoor plan 8]
…
[testoor stop R2 an AI model that changes the discount is refused]
[testoor ok the first line holds 'trust: posture :llm below the required floor']
[testoor ok the sentence is refused]
[testoor stop R3 a kind of rule that the shop does not have is refused]
[testoor ok the first line holds 'Unknown kind 'GIFT'']
[testoor ok the sentence is refused]
```

You know these lines from chapter 13: they are the ones that a test prints for Testoor. Eight claims, all true.

Look at the cases R2 and R3 again. They are tests that succeed when the program says *no*. Write some for each thing that must say no: a form, a password, a gate.

> Test what must be refused with as much care as what must be accepted.

*In the full book: chapters 37 to 40.*

```run
> cd ../..
```

## Three versions of one function

You ask an agent for another way to write `Largest`. It gives you two. The first puts the prices in order and takes the last one. The second reads the list once, and keeps a price each time that the price goes up.

```file versions/shop.haro 13-28
```

`Sort` puts a list in order. Which version will you take? Ask the test, with the prices of this book.

```run
> testoor walk versions --prose
KEPT        versions/largest_narrated.haro  1 stops: 3 kept  …
…
exit 0
```

The old function, version A and version B: they all say 10. But you have read chapter 11, and one example is not enough for you. You also have the old function, which the shop has used for a long time. You know its one mistake, the empty list, so here each list has at least one price. The rule is then easy to write.

```file versions/same_a_property.haro 5-8
```

*Version A gives the same largest price*, for every list that has a price. There is one file like this for each version. Let Testoor choose the lists.

```run err
> testoor property versions/same_a_property.haro --domain "prices list 1..5 of int 1..20" --tries 200
testoor property: same_a_property held on 200 inputs, seed 5: grade 3, generalised …
```

```run err
> testoor property versions/same_b_property.haro --domain "prices list 1..5 of int 1..20" --tries 200
testoor property: same_b_property did not hold: counterexample {"prices":[3,1,2]}, the run's state diverged, …
```

Version A agrees with the old function on 200 lists. Version B breaks on 3, 1, 2. The price goes up from 1 to 2, so it keeps 2 and forgets the 3 that it saw before. With 4, 10 and 6, luck was on its side.

You only asked that the new answer be the old one. It is a good way to replace a piece of a program that everybody is afraid to touch: keep the old one beside the new one for some time, and compare them.

Be careful with one thing. This comparison says that nothing has changed, and not that the old function is right: its mistakes would pass into the new one. To know what is right, you still need claims that come from what you want, as in chapter 20.

> When you replace a function, the old one can tell you what has changed.

*In the full book, chapter 45 compares several ways of writing a rule, in the gate.*

## A guide, and this book

The shop has a guide for new colleagues. It is a page that says what to type, and what you will see.

```file guide/guide.txt
```

It was right on the day when it was written. Is it right today? Who would tell you? The colleague, on the first morning, after an hour of doubt.

But look at the page with your new eyes. It says: type this, and you will read that. It is a claim! A small program can read the guide, run each command, and print the lines that Testoor reads. It is in the same folder, `check_guide.py`, and it ends with these lines.

```file guide/check_guide.py 15-23
```

It is written in Python, so you need Python to run it. The file `tours.json` tells Testoor how to start it, as in chapter 13.

```run
> testoor run guide/tours.json --prose --values
DIVERGED    guide.txt  2 stops: 1 kept, 1 diverged  …
    diverged  haro at_home.haro  …
        diverged  it prints what the guide shows
            expected: to pay at home: 22
            got:      to pay at home: 23
…
exit 1
```

The first command still tells the truth. The second does not: the delivery costs 3 today, and it cost 2 when somebody wrote the guide. The program changed, and the page stayed behind.

The book that you are reading is made in this way. Each time that I make its pages, a program types the commands that are printed after the sign `>`, more than a hundred, and compares what they print with what the page shows. If one line is different, no book is made. When you read under a command that Testoor answers `KEPT`, it is not my memory. It is a run. *In the full book: chapter 34.*

> A page that says "type this, and you will see that" is a test. It only waits for somebody to run it.

## What to remember

- A claim that only a person can judge has its place in the record, with a name and words.
- Test what must be refused, and not only what must be accepted.
- An old function can show what changed in a new one, and a guide can be a test.

## Try it yourself

Correct the guide, and run the last command again until you read `KEPT`. Then take a page of your own work, the one that explains how to install or start your program. Read it as Testoor would: how many claims does it make? Type its commands, one after the other, exactly as they are written, and count the claims that are true.

If all of them are true, you are a rare author. If one is not, correct it today, before a colleague loses a morning on it.

One thing remains: to look back at the whole road, and to keep from it what fits on one page.
