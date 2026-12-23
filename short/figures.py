"""The short book's diagrams, drawn by the reference's tools/figures.py."""
from figures import A, B, fig

fig("s00-claims", 4, [
    B("a", 0, 0, 1, "True", ["their total is 20"], "g"),
    B("b", 1, 0, 1, "True", ["their largest is 10"], "g"),
    B("c", 2, 0, 1, "True", ["its total is 0"], "g"),
    B("d", 3, 0, 1, "Never checked", ["its largest is 0"], "b"),
], [A("a", "b"), A("b", "c"), A("c", "d")],
    alt="The four claims of the test, in order: three are true, and the program stopped on the fourth, which was never checked.")

fig("s01-three-changes", 3, [
    B("h1", 0, 0, 1, "The agent changes", (), "head"), B("h2", 1, 0, 1, "The test says", (), "head"), B("h3", 2, 0, 1, "In truth", (), "head"),
    B("a", 0, 1, 1, "Largest", ["a shop with no sale"]), B("a2", 1, 1, 1, "4 claims true", (), "g"), B("a3", 2, 1, 1, "Right", (), "g"),
    B("b", 0, 2, 1, "Total", ["items counted one by one"]), B("b2", 1, 2, 1, "16, and 20 was expected", (), "b"), B("b3", 2, 2, 1, "Wrong", ["the first price is lost"], "b"),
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
