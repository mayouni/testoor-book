---
id: your-program-drawn-as-a-graph
number: 6
title: Your program, drawn as a graph
says: "Each function is a dot and each call is a line, and the drawing shows what depends on what."
status: draft
---

A program is written in lines, from the top of a file to its end, but it does not work in that order. One function asks another for help, which asks a third one. We are going to draw who asks whom, first with a pencil, then with Testoor. The drawing is called a graph, and it serves you in the two chapters that follow: to see what your tests visit, and to choose which ones to run.

## The shop grows

The folder `market` holds the shop with `Largest` repaired and one new function, `Average`. The average price is the total divided by the number of prices.

```file market/shop.haro 28-30
```

`Average` does not add the prices itself: it asks `Total` to do it. We say that `Average` **calls** `Total`. A call is one function using another by its name. `Receipt`, which you know, makes two calls: one to `Total`, one to `Largest`.

Take your pencil. `Len` and `String` belong to Haro and not to the shop, so leave them out. Draw four dots, write the names of the four functions beside them, and for each call draw an arrow from the function that asks to the one that answers.

::: figure s06-graph
The graph of the shop. An arrow goes from a function to each function that it calls.
:::

This is a **graph**: dots, and lines between them. It has nothing to do with the curves of a newspaper. A map of the metro is a graph, with its stations and its lines.

## Let Testoor read it

For four functions a pencil is enough. For four hundred, you ask Testoor.

```run err
> testoor graph market/shop.haro --out shop.graph.json
testoor graph: 4 nodes, 3 edges, complete
```

A **node** is a dot, and an **edge** is a line: these are the words that people who work with graphs use. Four functions, three calls. Did you find the same on your paper?

`--out shop.graph.json` says in which file to write the graph. You do not need to open that file: other commands of Testoor will read it.

The last word is the most valuable. **`complete`** means that Testoor saw every call that one function of your program can make to another. In chapter 8 you will meet a program for which it cannot say that, and you will see that it tells you so.

Testoor drew the shop by reading it. Haro, which must understand a program before it runs it, already knows each call, and Testoor asks Haro. For a program in Python or in Rust, the graph is drawn in another way, and it looks the same: chapter 13 shows it.

## Three questions to the drawing

**What does `Receipt` need?** Follow its arrows forward: `Total` and `Largest`. If one of the two is wrong, the receipt is wrong.

**Who depends on `Total`?** Follow the arrows backward: `Average` and `Receipt`. A change in `Total` can spoil both, even if nobody touched their lines. In chapter 1, the agent changed only `Total`, and every receipt became wrong with it.

**What does a change in `Average` spoil?** No arrow arrives at `Average`. Nobody depends on it, so the effect of the change stops there.

The second question is the one that surprises people in a large program. Someone changes a small function that looks harmless, and something breaks far away, in a screen that nobody thought of. The arrow was there all the time, waiting to be drawn.

> Read the arrows forward to know what a function needs. Read them backward to know what a change can spoil.

## What to remember

- In the graph of a program, each function is a dot, and each call is an arrow to the function called.
- Forward, the arrows show what a function needs. Backward, they show what depends on it.
- `complete` means that Testoor saw every call.

## Try it yourself

A customer pays with a bank note, and the shop must give back the change. Add this function at the end of `market/shop.haro`:

```text
func Change(vPrices, nPaid)
    return nPaid - Total(vPrices)
end
```

Before you run anything, add it to your drawing, and say how many nodes and how many edges Testoor will find. Then run `testoor graph market/shop.haro --out shop.graph.json` again.

It must say 5 nodes and 4 edges. If you had 5 edges, look for the arrow that you drew from `Change` to a function that it does not name. Then remove the function again, so that the next chapter finds the shop as I show it.

You have the map of the program. Next, we follow each test on that map.
