"""The short book's diagrams, drawn by the reference's tools/figures.py."""
from figures import A, B, fig

fig("s00-claims", 4, [
    B("a", 0, 0, 1, "True", ["their total is 20"], "g"),
    B("b", 1, 0, 1, "True", ["their largest is 10"], "g"),
    B("c", 2, 0, 1, "True", ["its total is 0"], "g"),
    B("d", 3, 0, 1, "Never reached", ["its largest is 0"], "b"),
], [A("a", "b"), A("b", "c"), A("c", "d")],
    alt="The four claims of the test, in order: three are true, and the program stopped before the fourth was checked.")

fig("s01-three-changes", 3, [
    B("h1", 0, 0, 1, "The agent changes", (), "head"), B("h2", 1, 0, 1, "The test says", (), "head"), B("h3", 2, 0, 1, "In truth", (), "head"),
    B("a", 0, 1, 1, "Largest", ["a shop with no sale"]), B("a2", 1, 1, 1, "4 claims true", (), "g"), B("a3", 2, 1, 1, "Right", (), "g"),
    B("b", 0, 2, 1, "Total", ["items counted one by one"]), B("b2", 1, 2, 1, "16, not 20", (), "b"), B("b3", 2, 2, 1, "Wrong", ["the first price is lost"], "b"),
    B("c", 0, 3, 1, "Receipt", ["clearer words"]), B("c2", 1, 3, 1, "4 claims true", ["none about the receipt"], "p"), B("c3", 2, 3, 1, "Wrong", ["the two numbers are exchanged"], "b"),
], [A("a", "a2"), A("b", "b2"), A("c", "c2")],
    alt="Three changes: the first is right and the test says so; the second is wrong and the test finds it; the third is wrong and the test, which makes no claim about the receipt, is silent.")

fig("s02-steps", 4, [
    B("a", 0, 0, 1, "Download", ["Haro, Testoor, and the examples"]),
    B("b", 1, 0, 1, "Write", ["a situation, and what must be true in it"], "p"),
    B("c", 2, 0, 1, "Run", ["testoor walk my-test"], "t"),
    B("d", 3, 0, 1, "Decide", ["if two results differ: is it the program, or the test?"], "p"),
], [A("a", "b"), A("b", "c"), A("c", "d")],
    alt="Four steps: download the programs and the examples, write a claim, run it with Testoor, and decide what a difference means.")

fig("s03-three-ways", 3, [
    B("a", 0, 0, 1, "A story", ["Scenario and Then"]), B("b", 1, 0, 1, "A list of checks", ["[OK] or [FAIL] on each line"]), B("c", 2, 0, 1, "Notes in the code", ["the result after #-->"]),
    B("t", 0, 1, 3, "Testoor reads each one as it is", ["and gives one answer: which claims are true, and which are not"], "t"),
], [A("a", "t"), A("b", "t"), A("c", "t")],
    alt="A story, a list of checks and notes in the code are three ways of writing a test; Testoor reads all three and gives one answer.")

fig("s00-parts", 2, [
    B("a", 0, 0, 1, "I. A first test", ["How do I write one, and run it?"], "t"), B("b", 1, 0, 1, "II. What happened, and where", ["What did the run show me?"]),
    B("c", 0, 1, 1, "III. How far to trust a test", ["Would it notice a mistake?"]), B("d", 1, 1, 1, "IV. In your own project", ["How do I use it on my program?"]),
    B("e", 0, 2, 2, "V. No change without its tests", ["How do I let agents change my program, and stay sure of it?"], "h"),
], [A("a", "b"), A("c", "d")],
    alt="The five parts: a first test; what happened, and where; how far to trust a test; in your own project; no change without its tests.")

# ---- Part II
fig("s04-five", 2, [
    B("a", 0, 0, 1, "kept", ["it is true: nothing to do"], "g"), B("b", 1, 0, 1, "diverged", ["the result is different: find who is wrong"], "b"),
    B("c", 0, 1, 1, "unreached", ["the program stopped before it: repair, run again"], "b"), B("d", 1, 1, 1, "unjudged", ["its line did not run: make it run"], "t"),
    B("e", 0, 2, 2, "unperceived", ["only a person can say: look, or listen"], "p"),
], alt="The five verdicts: kept, diverged, unreached, unjudged, unperceived, each with what to do.")

fig("s05-who", 3, [
    B("a", 0, 0, 3, "Two results differ. You work out the right one, by yourself.", [], "p"),
    B("b", 0, 1, 1, "The program's", ["correct the test"], "t"), B("c", 1, 1, 1, "The test's", ["correct the program"], "h"),
    B("d", 2, 1, 1, "The wish changed", ["change the test, and say why"], ""),
], [A("a", "b"), A("a", "c"), A("a", "d")],
    alt="Two results differ; you work out the right one. If it is the program's, correct the test; if it is the test's, correct the program; if the wish changed, change the test and say why.")

fig("s06-graph", 3, [
    B("r", 0, 0, 1, "Receipt", ["writes one line"]), B("t", 1, 0, 1, "Total", ["the sum of the prices"]), B("v", 2, 0, 1, "Average", ["total by count"]),
    B("l", 0, 1, 1, "Largest", ["the largest price"]),
], [A("r", "l"), A("r", "t"), A("v", "t")],
    alt="Four functions: Receipt calls Largest and Total, and Average calls Total.")

fig("s07-tours", 4, [
    B("ta", 0, 0, 1, "test of Average", (), "t"), B("tt", 1, 0, 1, "test of Total", (), "t"), B("tl", 2, 0, 1, "test of Largest", (), "t"),
    B("v", 0, 1, 1, "Average", ["visited"], "g"), B("t", 1, 1, 1, "Total", ["visited twice"], "g"), B("l", 2, 1, 1, "Largest", ["visited"], "g"), B("r", 3, 1, 1, "Receipt", ["no visitor"], "b"),
], [A("ta", "v"), A("v", "t"), A("tt", "t"), A("tl", "l")],
    alt="The test of Average runs Average and Total, the test of Total runs Total, the test of Largest runs Largest; no test runs Receipt.")

fig("s08-impact", 4, [
    B("t", 1, 0, 1, "Total", ["changed"], "b"),
    B("v", 0, 1, 1, "Average", ["calls Total"]), B("r", 2, 1, 1, "Receipt", ["calls Total"]),
    B("tv", 0, 2, 1, "its test", ["run"], "t"), B("tt", 1, 2, 1, "test of Total", ["run"], "t"), B("tr", 2, 2, 1, "its test", ["run"], "t"), B("tl", 3, 2, 1, "test of Largest", ["can wait"], "g"),
], [A("t", "v"), A("t", "r"), A("t", "tt"), A("v", "tv"), A("r", "tr")],
    alt="Total changed: Average and Receipt depend on it, so the tests of Average, Total and Receipt run, and the test of Largest can wait.")
