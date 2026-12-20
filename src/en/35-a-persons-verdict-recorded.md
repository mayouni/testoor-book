---
id: a-persons-verdict-recorded
part: 8
number: 35
title: A person's verdict, recorded
subject: a claim that only a person can settle, and the record of who settled it
says: "For a sound, a colour or a written sentence, the evidence is a person's name, the date and their words, and Testoor writes them in the record beside the claim."
stage:
  built: "ThenPerceived makes a claim that a person settles; testoor walk --perceptions reads a registry of perceptions, keeps a claim that a person said yes to and diverges one they said no to, with who said it, the date and their words in the record beside the claim, and leaves a claim no person has settled unperceived, a state that fails no run; testoor perceive records a verdict, adds a claim with the file to perceive, and refuses a yes or a no without a name and words; testoor perceptions reports each claim still unperceived after its date (Testoor's protocol, version 3, section 6.13); every run of this chapter"
  designed: "the record of a proof that names the person who read what the proof is about, its specification (the plan of Testoor's grades, its fifth step)"
  next: "a verdict kept with the SHA-256 of the file that the person perceived, so that a verdict on a file changed since is asked for again (Testoor's protocol, version 3, section 6.13)"
status: draft
---

This chapter is about a claim that only a person can settle. Testoor, this book's testing framework, calls one run of a test a tour, and a claim is a result that a test says the program must give. Some results reach a person through a sense: whether a voice sounds human, whether two colours can be told apart, whether a sentence reads well. No number in a record says whether they are right. I show how a test makes such a claim, how Testoor keeps it open until a person has heard or seen the result, and how it writes that person, the date and their words beside the claim.

## What is usually done

Teams check what a person hears or sees in a review: someone listens to the sound or looks at the screen before a release, and says that it is right, in a conversation, a message or a ticket. The tests run apart, and their report says nothing of it. A test that cannot judge the result is often written to check only that something was produced, a file of the right size or a picture of the right width, and it passes whether the result is right or not.

## The principle of this chapter

**For a sound, a colour or a written sentence, the evidence is a person's name, the date and their words, and Testoor writes them in the record beside the claim.**

::: figure ch35-perceived
A claim that only a person can judge waits until a person says yes or no; the record keeps their name, the date and their words.
:::

## Before the first command

As in every chapter since the ninth, the commands run in Haro's folder `spike`, with this book's examples laid over it; Haro is the programming language of Softanza, the platform that this book's programs come from. This chapter uses the book's example `voices`: a test of three claims about the voices of Softanza's sound plane, the part of Softanza that plays sound, and the registry of what a person said of them, taken from Softanza's library, the collection of ready-made code that holds Testoor's own code. Commands are typed in a command window opened in that folder, after the sign `>`, without the sign. Each run carries, below it, its day and the commit of Haro's files that it used, a commit being one saved state of them. The exit code is the number that a command gives back when it ends, and 0 means all went well: Testoor prints `exit 0` itself, and for a command that prints no such line, the page adds `exit:` and the code, when it is not 0.

## A claim that a person settles

`first-test/narrated.haro` holds the functions that a test is written with; `ThenPerceived()` is the one for such a claim.

```file first-test/narrated.haro 27-29
```

It takes the claim's text and a name for it, and prints the claim's line with a mark, `[testoor perceive NAME]`, in place of a verdict: the run does not judge the claim. Read the test of the voices. SAPI is Microsoft's speech interface, through which Windows gives programs a voice; the sound plane can retune that voice onto a musical note, and it makes a voice of its own, a formant voice, from a model of the vocal folds and of the resonances of the throat, called formants.

```file voices/voices_narrated.haro
```

Run it with `testoor walk`, which runs every test of a folder. `--prose` asks for Testoor's report of the run, as text for a person. In what Testoor prints, `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

```run
> testoor walk voices --prose
UNPERCEIVED voices/voices_narrated.haro  1 stops: 0 kept, 3 unperceived  (… s)
    unperceived  the voices of the sound plane, as they were heard  (… s)
        unperceived  SAPI's own voice sounds close to a human voice
        unperceived  SAPI's voice retuned onto the note is singing
        unperceived  the formant voice is singing
…
  claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged, 3 unperceived
…
exit 0
```

The line of counts names each state that a claim can take (chapter 13): `kept`, it held; `diverged`, its result was different; `unreached`, the run stopped before it; `unjudged`, Testoor could not judge it from what the run printed; and `unperceived`, the state of a claim that no person has settled, which waits for a person by design. `1 stops` counts the tour's steps: a step is the part of a test that one `Scenario` opens, and `stops` is Testoor's word for steps. A step or a tour whose claims are all kept or unperceived is unperceived too, and the run ends with the exit code 0. A test that only makes a sound, and says nothing of how it sounds, would pass; this one says, claim by claim, what is owed to a person.

## The registry

A person's verdicts are written in a registry of perceptions, a file with one entry for each claim. Its verdicts were given by the Principal, the title under which the author of Softanza makes its decisions. Its `"protocol":3` names the version of Testoor's protocol, the document that describes its records: an ordinary run's record follows version 2, which `testoor version` prints, and newer records, this registry among them, follow version 3.

```file voices/perceptions.json
```

| The part | What it says |
|---|---|
| `"id"` | the claim's name, as the test gives it |
| `"sense"`, `"artefact"`, `"act"` | the sense, the file to start from, and the one thing asked of the person |
| `"verdict"` | `yes`, `no` or `unperceived` |
| `"by"`, `"date"`, `"said"` | for a `yes` or a `no`: who heard or saw it, on what day, and their words |
| `"due"` | for an `unperceived` claim: the day by which a person is to settle it |

The sound files are written by a demonstration of Softanza's library; this chapter reads the verdicts given on them. Two entries have a verdict, `yes`, given on 27 September 2026. The Principal's words on the retuned voice, "somehow singing, open Sing()", say yes, and ask for `Sing()`, the library's method that makes a voice sing, to be made available: the library held it back until that verdict. The words are kept as they were said. The third entry, the formant voice, waits for a person, by 31 December 2026. `--perceptions` gives the walk the registry.

```run
> testoor walk voices --perceptions voices/perceptions.json --prose
UNPERCEIVED voices/voices_narrated.haro  1 stops: 2 kept, 1 unperceived  (… s)
    unperceived  the voices of the sound plane, as they were heard  (… s)
        unperceived  the formant voice is singing
…
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged, 1 unperceived
…
exit 0
```

Two claims are kept now, on a person's word, and the report names only the one still owed. A `no` in the registry would make its claim diverged, and the run would end with the exit code 1, as for any claim that failed (Testoor's protocol, version 3, section 6.13). The record of the run, which `--json` asks for as data (chapter 16), keeps the person's word beside each claim that they settled.

```run
> testoor walk voices --perceptions voices/perceptions.json --json
…"claim":"SAPI's own voice sounds close to a human voice","kind":"perceives",…"state":"kept","perceive":{"id":"sound.sapi-voice-human","by":"the Principal","date":"2026-09-27","said":"very close from real human voice"}…
```

`"kind":"perceives"` says that a person settles this claim, `"state":"kept"` that it held, and `"perceive"` holds who said so, when, and their words, as the registry gives them.

## Recording a verdict, and a claim

`testoor perceive` writes into a registry: `--verdict` is `yes`, `no` or `unperceived`, `--by` names the person and `--said` gives their words, each in quotation marks when it holds blanks. Try to record a `yes` for the formant voice without them.

```run err
> testoor perceive voices/perceptions.json sound.formant-voice-sings --verdict yes
testoor perceive: a yes or a no records who perceived it (--by) and what they said (--said)
exit: 2
```

Testoor refuses it, and the registry is as it was. A `yes` with no name and no words would turn a claim that no one heard into a claim kept. Testoor checks that a name and words are given, not who the person is: the registry keeps what a person said, and the name they gave. The date of a verdict is the clock's day, unless `--date` names one. A claim new to the registry is added with the file to perceive, `--artefact`; `--sense` names the sense, `--act` the one thing asked, and `--due` the day by which it is owed. Add one in a registry of your own, for a sentence that this page prints: the scenario's title, as the walk above prints it.

```run err
> testoor perceive voices/mine.json voices.title-reads-well --verdict unperceived --sense sight --artefact "the walk's account of voices/voices_narrated.haro" --act "read the scenario's title and say whether it reads well" --due 2026-12-31
testoor perceive: voices.title-reads-well is unperceived in voices/mine.json
```

The registry did not exist, and `testoor perceive` began it, with one claim owed to a reader by 31 December 2026.

```file voices/mine.json
```

## The claims still owed

`testoor perceptions` reads a registry, counts the verdicts, and checks each due date against the day that `--today` gives, or against the clock's day when it gives none. Read the registry of the voices on the day of this book's run, then on a day after the formant voice's due date.

```run err
> testoor perceptions voices/perceptions.json --today 2026-12-03
{"testoor":"perception",…"counts":{"yes":2,"no":0,"unperceived":1},"findings":[]}
testoor perceptions: 3 entr(ies) on 2026-12-03: 2 yes, 0 no, 1 unperceived; 0 finding(s)
```

```run err
> testoor perceptions voices/perceptions.json --today 2027-01-02
{"testoor":"perception",…"findings":[{"rule":"testoor-unperceived-past-due","subject":"sound.formant-voice-sings",…}]}
testoor perceptions: 3 entr(ies) on 2027-01-02: 2 yes, 0 no, 1 unperceived; 1 finding(s)
```

After its due date, the claim still owed is a finding, a warning in the same shape as the findings of chapter 31, `testoor-unperceived-past-due`, naming the claim. Testoor's protocol also writes a finding for a `yes` or a `no` that names no person or no words, if one reaches the registry by another way than `testoor perceive` (section 6.13).

## The choices of the design

A claim of a sense is not called verified because the file was produced. A sound of the right length can play at the wrong speed, and a test that counts its bytes passes on both; the claim stays `unperceived` until a person has listened.

A claim that waits for a person does not fail the run. `unperceived` is a state, and the run ends with the exit code 0: a sound that waits for a listener is no mistake of the program, and if a waiting claim failed the run, people would delete the claim to make the run pass.

## The tests behind this chapter

Testoor's own tests check what this chapter says of it. Among Testoor's stored cases (chapter 33) are two tours: one with a claim the run kept and three claims that a registry settles, yes, no and unperceived; and one made unperceived by its single unperceived claim. On 3 December 2026, at commit 756f13669 of Softanza's library, the 195 tests of Testoor's core, the main part of its program, all passed. The library's own registry, `base/perceptions.json`, holds the three verdicts of this chapter, and its test of the voices, walked with it on 29 November 2026, read 2 kept and 1 unperceived (Testoor's protocol, the document that describes its records, version 3, section 6.13).

## Where the usual way is better

A review in a conversation needs no file and no command, and a person says more in it than a line of words: why the voice sounds wrong, and what to try. Testoor keeps the verdict and the words that were given, and only for the claims that a test names.

## What is built, what is designed

All of the above runs on what is built: `ThenPerceived()` makes a claim that a person settles; `testoor walk --perceptions` keeps or diverges it by a registry, with who said it, the date and their words beside the claim, and leaves it unperceived otherwise; `testoor perceive` records a verdict, adds a claim with the file to perceive, and refuses a `yes` or a `no` without a name and words; and `testoor perceptions` reports each claim still unperceived after its date.

The plan of Testoor's grades of evidence (chapter 27), a document of Softanza's library written before their code, gives grade 5, a proof that a claim holds for every input (chapter 30), a field for the person who read what the proof is about, its specification: a proof of the wrong claim proves nothing a person needed. That field is designed, described in a document before its code is written.

Next to build: a verdict kept with the SHA-256 of the file that the person perceived, a number computed from every byte of it, so that a verdict on a file changed since is asked for again. Both verdicts above were given on 27 September 2026, on the files as they were that day.

## Try it yourself

Read the scenario's title, as the walk prints it, and settle the claim you added: record your verdict with `testoor perceive voices/mine.json voices.title-reads-well`, `--verdict yes` or `no`, your name after `--by` and your words after `--said`. Then add the claim to the test of the voices, `ThenPerceived("the scenario's title reads well", "voices.title-reads-well")`, and walk the folder with `--perceptions voices/mine.json`. A walk reads one registry, so the three voices are unperceived in that walk. Where do your name and your words appear?

The next chapter tells of four mistakes in Softanza's sound that a person found by listening, while every test passed.
