---
id: your-first-test-in-haro
number: 2
title: Your first test, in Haro
says: "You download Haro and Testoor, write a test of four lines, run it, then make it wrong on purpose and read what Testoor says."
status: draft
---

How do you say to a computer: "this must be true, check it"? In this chapter you do it with four lines. I help you install two programs, then you write a test, you run it, and you make it wrong on purpose to see what Testoor says. Take half an hour, most of it for the downloads.

If your programs are in Python, you may go to chapter 14 instead, where Testoor runs the pytest tests that you already have. Come back here when you want to see Haro at work.

## Four steps to install

**1. Get Haro.** Open `https://github.com/mayouni/haro/releases` and download the file for your system, Windows or Linux. Unpack it in a folder of your choice, for example `C:\tools\haro`. Look inside: the unpacked file often holds one more folder. The folder that you will need is the one where you see the program itself, `haro.exe` on Windows and `haro` on Linux.

**2. Get Testoor.** Open `https://github.com/mayouni/testoor/releases` and do the same. The names of the files tell you which one is yours:

| Your computer | The file ends with |
|---|---|
| Windows | `x86_64-windows.zip` |
| Linux | `x86_64-linux.tar.gz` |
| A Mac with an Apple processor | `aarch64-macos.tar.gz` |

Haro is made for Windows and Linux. On a Mac, use Testoor with Python or Rust, as Part IV shows.

**3. Tell your system where they are.** When you type `testoor`, your system looks for that program in a list of folders, called the **path**. Add your two folders to it.

- On Windows, press the Start key, type "environment variables", and open "Edit the system environment variables". Choose "Environment Variables", then `Path`, then "Edit", and add each folder on a line of its own.
- On Linux, add this line at the end of the file `.bashrc` in your home folder, with your own folders in place of the two names: `export PATH=$PATH:/home/you/haro:/home/you/testoor`

Close the command window and open a new one. Then ask Testoor for its version:

```run
> testoor version
testoor 3.7.1 …
```

And check Haro, by typing its name alone. It answers with a few lines on how to use it:

```run err
> haro
usage: haro <file.haro>            run it
…
```

If your system answers that it does not know one of the two names, the folder in the path is not the one that holds that program. Correct it, and open a new window again.

**4. Get the examples of this book.** Open `https://github.com/mayouni/testoor-book`, press the button "Code", then "Download ZIP", and unpack the file. In a command window, go to its folder `short/examples` with the command `cd`, which means "change directory". If you unpacked the file in `C:\tools`, for example, you type:

```text
cd C:\tools\testoor-book-main\short\examples
```

All the commands of this book are typed in that folder.

::: figure s02-steps
From the download to a first result: you write the claim, Testoor runs it, and you decide what a difference means.
:::

## Write four lines

Beside the folder `shop`, make a folder named `my-test`. In it, save these four lines in a file named `my_narrated.haro`. You can write it with Notepad: when you save, choose "All files" as the type, or Notepad adds `.txt` to the name.

```save my-test/my_narrated.haro
load "../shop/shop.haro"
load "../shop/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 15)
```

The end of the file's name matters: in a folder, Testoor runs the files whose names end with `_narrated.haro`. Softanza calls such a test *narrated*, because it tells what happens, as a story does.

Here is what each part says.

| You write | It means |
|---|---|
| `load "../shop/shop.haro"` | bring in the shop; `..` means "the folder above this one" |
| `load "../shop/narrated.haro"` | bring in `Scenario` and `Then` |
| `Scenario("Two prices")` | a new situation, and its name |
| `[5, 10]` | a list of two prices |
| `Total([5, 10])` | run the function `Total` on that list |
| `"their total is 15"` | the claim, in your words; Testoor prints it back to you |
| `15`, at the end | the result that you expect |

Write the text of a claim for the person who will read it when something is wrong. "Their total is 15" tells that person what should have happened. "Test 1" does not.

## Run it

```run
> testoor walk my-test --prose
KEPT        my-test/my_narrated.haro  1 stops: 1 kept  …
owned 1 tours, run 1 …
  claims: 1 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

Your first test is kept! It ran to its end, and its one claim is true.

This time the page shows two more lines. `owned 1 tours, run 1` says that the folder holds one test, and that one test ran. Remember that a tour is a test as Testoor runs it. The two numbers stand side by side on purpose: if a folder held ten tests and only nine ran, you would want to know it. The line under them counts your claims by what happened to each one. Chapter 4 explains all of these words.

The first run may take several seconds, because Haro prepares its work. The next ones are much faster.

## Now make it wrong

You have seen what Testoor says when a claim is true. Now see what it says when a claim is false, today, while you know exactly what is wrong. Change the last number to 16, save the file, and run it again.

```save my-test/my_narrated.haro
load "../shop/shop.haro"
load "../shop/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 16)
```

```run
> testoor walk my-test --prose --values
DIVERGED    my-test/my_narrated.haro  1 stops: 0 kept, 1 diverged  …
    diverged  Two prices  …
        diverged  their total is 15
            expected: 16
            got:      15
…
exit 1
```

Read the two results first. The test expected 16. The program gave 15. The claim is "their total is 15", in the scenario "Two prices", and Testoor names both, so that you know where to look.

Who is wrong here? The program is right: 5 and 10 make 15. It is the *test* that is wrong, and you know it, because you have just changed it.

Testoor does not know it. It sees two numbers that differ, and it says so. It never says "your program is wrong", because the mistake can be on either side. You decide which side to correct, and chapter 5 shows you how to find out.

Put 15 back, and save.

## Your claim from chapter 1

Take your paper. If your claim says the same thing as this one, your line was exact: a comma or a word that differs is enough to make a claim false.

```save my-test/my_narrated.haro
load "../shop/shop.haro"
load "../shop/narrated.haro"
Scenario("Two prices")
Then("their total is 15", Total([5, 10]), 15)

Scenario("The receipt of three prices")
Then("it gives the total, then the largest", Receipt([4, 10, 6]), "total 20, largest 10")
```

```run
> testoor walk my-test --prose
KEPT        my-test/my_narrated.haro  2 stops: 2 kept  …
…
exit 0
```

`2 stops: 2 kept`: two scenarios, and two true claims. The receipt now has a claim of its own: if an agent exchanges its two numbers, your test will say so.

This claim checks the words of the receipt too. The day you choose other words, the claim will diverge, and that is right: you will then write the new line in the test, and read it carefully as you do so.

## What to remember

- A claim has three parts: a text for people, the result that the program gives, and the result that you expect.
- See each new test fail once, on purpose, so that you know what it says when something is wrong.
- When two results differ, the mistake is in the program or in the test: you decide which.

## Try it yourself

Change the first line of your test so that it brings in the third change of the agent, `../change-3/shop.haro`, and run it again with `--prose --values`.

Before you run it, write down what you expect to read: how many claims are kept, how many diverge, and which two results Testoor prints. Then compare. You should find one claim kept, the total, and one diverged, the receipt. Read its two results: the words have changed, and that was asked for, but the two numbers are exchanged, and that was not. If both are kept, your file still brings in the old shop: look at its first line, and check that you saved it. When you have finished, put `../shop/shop.haro` back.
