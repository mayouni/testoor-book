---
id: four-mistakes-found-by-listening
part: 8
number: 36
title: Four mistakes found by listening
subject: four mistakes in Softanza's sound that a person heard and no test found
says: "In the part of Softanza that plays sound, four mistakes in what a listener heard, among them speech that played at twice its speed, were found by a person who listened, while that part's tests passed."
stage:
  built: "the sound plane's repairs: the circular buffer of samples carries its own rate, held by a test that times a buffer against its own duration; a spoken sentence ends after a tail of silence; a pool spends each voice for its own length, held by a test of its arithmetic; the demonstration plays one buffer, its text printed by the buffer's clock (Softanza's voice plan, and the library's commits of 14 August 2026); in this book, a tone written twice, its counted claims kept and its heard claims unperceived, and a claim owed to a listener recorded (testoor walk, testoor perceive); every run of this chapter"
  designed: "for the instruments and modes of a musical tradition, a musician of that tradition as the listener whose verdict the claims wait for (Softanza's music plan)"
  next: "a verdict kept with the SHA-256 of the sound file heard, so that a file written again after a repair asks its listener again (Testoor's protocol, version 3, section 6.13)"
status: draft
---

This chapter is about four mistakes that only a person heard. On the morning of 14 August 2026, the author of Softanza, the platform of this book's programs, listened to the demonstration of its sound plane, the part of Softanza that plays sound, and reported four things wrong; the tests of that part passed while all four were there. Those tests were counters: numbers that say how much of the sound was delivered, and when. I show the four, why no counter saw them, and the first of them written again in a small file of this book, where each claim that Testoor, this book's testing framework, counts holds, a claim being a result that a test says the program must give, and only your ears settle the rest.

## What is usually done

Programs that play sound are tested with counters: frames of sound lost, buffers late, levels too loud. A sample is one measure of the sound wave, taken thousands of times a second; a channel is one path of the sound, such as left or right; a frame is one sample of each channel; and a buffer is a block of frames handed to the sound card. Then a person listens before a release. The counters run with every change, and the listening happens when a person has time to listen.

## The principle of this chapter

**In the part of Softanza that plays sound, four mistakes in what a listener heard, among them speech that played at twice its speed, were found by a person who listened, while that part's tests passed.**

::: figure ch36-listening
The counters of the sound plane found nothing wrong with delivery, while a person who listened heard four mistakes.
:::

## Before the first command

The commands below are typed in Haro's folder `spike`, with this book's examples in it, as chapter 9 prepares it; Haro is Softanza's programming language. This chapter uses the book's example `sound`, which holds `tone.haro`, a file that writes a tone as a sound file. A command goes after the sign `>`, typed without the sign, in a command window opened in that folder; below each run, the page gives its day and the commit of Haro's files that it used, a commit being one saved state of them.

## Four reports on one morning

That morning, the sound plane's demonstration spoke sentences, with short sounds that marked events between them. The author listened, reported what follows, and each mistake was repaired before noon. Each row gives the report, the cause found, and what the tests had said. The sources are Softanza's voice plan, `base/sound/SOFTANZA_VOICE_PLAN.md` in Softanza's library, and the library's commits of that morning, 7c105f3ea, 2103daf47 and 7f8a925a1.

| The report | The cause | What the tests said |
|---|---|---|
| "The voice generated is so quick I could not recognise what it says." | the circular buffer, the memory through which samples pass to the sound card, carried no rate, and the card played speech made at 22050 samples a second at 44100: twice as fast | every frame delivered; 526 claims passed |
| a short sound landed on the end of the sentence before it | the demonstration left no pause after a sentence; and the sentence ended on its last syllable, and the sound card was closed when its last frame was read, which is before it is heard, so the end of that syllable was lost | the test of that part, 24 claims, passed before and after |
| "The very first vocal message starts by the last words in the sentence and then starts again." | a pool is a set of sounds kept ready to play at the same time, each called a voice of the pool; so that none would sound when the sound card opened, the pool first ran each one silently, for a fixed three seconds, and threw that sound away. A spoken sentence of five seconds was left at its last two seconds: the card began with them, and the whole sentence played again when it was asked for | no counter could see a sound that played without being asked |
| the text of the demonstration did not line up with its sounds | a pool plays into a circular buffer that is already full, so a sound is heard about three quarters of a second after it is asked for: right for a game, which keeps the buffer full so that its sound never breaks, wrong for a demonstration whose text must match its sounds | working as designed |

The repairs: the circular buffer carries its own rate; a pause follows each sentence, and a sentence ends on a fifth of a second of silence instead of a twentieth; the pool runs each voice for its own length; and the demonstration plays one buffer, printing each line when the sound's own clock reaches it. Measured on the first: 10.604 seconds of speech played in 5.59 seconds before the repair, about half, and in 11.26 seconds after it, its full length, each figure holding the time that the sound card takes to start. The fourth was no mistake of the library: the design was working, and the demonstration was wrong to use it.

## What the counters measure

The counters of the sound plane measured delivery: frames lost, buffers late, sound cards refused. Each of the four was a delivery that succeeded and was wrong. No frame was lost when speech played at twice its speed; a voice that nobody asked for is no frame lost; a sound late by design is no buffer late. The counters were right about what they measured, and what they measured was not what a person hears.

## The first mistake, in a small file

Read the file of the folder `sound`.

```file sound/tone.haro
```

`ToneSamples()` gives the samples of a tone, two bytes each: here the A of a tuning fork, which vibrates 440 times a second. It computes each sample with `Sin()`, the sine; a number written with `f`, such as `2.0f`, is a float, a number held as a binary fraction, the kind that `Sin()` works with, where `2.0` without the `f` is, in Haro, an exact decimal. `WriteWav()` writes the samples in a sound file of the WAV kind, after a header of 44 bytes that names the rate at which a player must play them; `Le16()` and `Le32()` write a number as two or four bytes, the smallest first, as WAV files store numbers, and `FOpen()`, `FWrite()` and `FClose()` open, write and close the file. As in the sound plane, the samples do not carry their rate: only the header does.

Save a test that writes the same second of tone twice, once with a header that names its own rate, 22050 samples a second, and once with a header that names 44100. `Read()` reads a file back whole, so `Len(Read(...))` is its size on disk, in bytes; `Then()` takes the claim's text, the result, and the result expected (chapter 9).

```save sound/tone_narrated.haro
load "tone.haro"
load "../first-test/narrated.haro"

tSamples = ToneSamples(22050, 440, 22050)
WriteWav("tone_right.wav", 22050, tSamples)
WriteWav("tone_wrong.wav", 44100, tSamples)

Scenario("One second of a tone, written twice")
Then("the tone holds 22050 samples, two bytes each", Len(tSamples), 44100)
Then("tone_right.wav holds the header and every sample", Len(Read("tone_right.wav")), 44144)
Then("tone_wrong.wav holds the header and every sample", Len(Read("tone_wrong.wav")), 44144)
ThenPerceived("tone_right.wav sounds for one second, at the pitch of a tuning fork's A", "sound.tone-right")
ThenPerceived("tone_wrong.wav sounds for one second, at the pitch of a tuning fork's A", "sound.tone-wrong")
```

Testoor judges the first three claims by comparing numbers: the samples, and each file's size on disk, 44 bytes of header and 44100 of samples. The last two are claims that a person settles, which `ThenPerceived()` makes (chapter 35). Run it with `testoor walk`, which runs every test of a folder; its report names the states of chapter 35. Testoor runs a test in its own folder, so the two files are written in `sound`.

```run
> testoor walk sound --prose
UNPERCEIVED sound/tone_narrated.haro  1 stops: 3 kept, 2 unperceived  (… s)
    unperceived  One second of a tone, written twice  (… s)
        unperceived  tone_right.wav sounds for one second, at the pitch of a tuning fork's A
        unperceived  tone_wrong.wav sounds for one second, at the pitch of a tuning fork's A
…
  claims: 3 kept, 0 diverged, 0 unreached, 0 unjudged, 2 unperceived
…
exit 0
```

Every counted claim held, on both files: each file on disk holds its header and every sample. A counted claim that read each file's header could find this one mistake; the claims here count bytes, as the sound plane's counters did. The two heard claims are unperceived, a state that waits for a person and fails no run (chapter 35). By arithmetic alone, a player that reads 44100 samples a second from the second file plays its 22050 samples in half a second, and plays each vibration of the tone in half the time, an octave higher. Whether that is what you hear is yours to say: open `tone_right.wav` and `tone_wrong.wav`, in the folder `sound`, in a sound player, and listen.

Record what is owed to a listener in a registry of perceptions, the file of chapter 35. `--verdict unperceived` records a claim that waits for a listener; `--sense` names the sense, `--artefact` the file to hear, `--act` the one thing asked, and `--due` the day by which it is owed.

```run err
> testoor perceive sound/perceptions.json sound.tone-wrong --verdict unperceived --sense hearing --artefact sound/tone_wrong.wav --act "play it and say whether it sounds for one second, at the pitch of a tuning fork's A" --due 2026-12-31
testoor perceive: sound.tone-wrong is unperceived in sound/perceptions.json
```

The registry did not exist, and `testoor perceive` began it. Its one entry now waits for a person, as the formant voice of chapter 35 does.

## The choices of the design

A counter written after the mistake does not take the listener's place. The sound plane holds its repaired rate with a test that times a buffer of 22050 samples a second against its own duration, and that test now sees the first mistake; a claim of a sense stays open until a person has listened.

The page writes no verdict for you. The page gives the arithmetic and records what is owed to a listener; whether `tone_wrong.wav` sounds for one second is yours to say, in your words.

## The tests behind this chapter

Two of the sound plane's repairs came with a test that can see them: a test times a buffer of 22050 samples a second against its own duration; and a test without a sound card checks that a five-second voice is silent after five seconds, its loudest sample 0, where after three seconds its loudest sample was still 0.500, half of full loudness. The demonstration was confirmed by the author listening (Softanza's voice plan). Testoor's own tests check the registry and the unperceived state, among its stored cases (chapter 33). Testoor's core, the main part of its program, passed its 195 tests on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

A person who listens before a release hears everything at once, the speed, the cut syllable and the text running ahead of its sound, where a claim names one thing to hear. And a listener in the room can say at once what is wrong and try a repair, where a registry keeps only a verdict and a sentence.

## What is built, what is designed

Built: the sound plane's repairs, two of them held by a test that can see them; and, in this book, a tone written twice, its counted claims kept and its heard claims unperceived, and a claim owed to a listener, recorded by `testoor perceive`.

Softanza's music plan, `base/sound/SOFTANZA_MUSIC_PLAN.md` in its library, names, for each musical tradition, a musician of that tradition as the listener whose verdict its sound waits for, on its instruments and on its modes, its scales and the rules of its melodies. That listener is designed: the plan describes the role before any code asks for a verdict.

Next to build: a verdict kept with the SHA-256 of the sound file heard, a number computed from every byte of it, so that a file written again after a repair asks its listener again (Testoor's protocol, version 3, section 6.13).

## Try it yourself

Listen to `tone_right.wav` and `tone_wrong.wav`. Record your verdict on `sound.tone-wrong` with `testoor perceive sound/perceptions.json sound.tone-wrong`, `--verdict yes` or `no`, your name after `--by` and your words after `--said`; add `sound.tone-right` the same way, with its `--artefact sound/tone_right.wav` and an `--act`. Then walk the folder again with `--perceptions sound/perceptions.json`. What does the account say now, and what does the record keep beside each claim?

Then a question for you: write the one counted claim that would have found the first mistake without a listener, as the sound plane's test that times a buffer does. Which of the other three could a counted claim find?

The next part tests a language made in Haro with the cases written for it.
