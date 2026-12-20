#!/usr/bin/env python3
"""The book's explanatory diagrams: one or more for each page, drawn as SVG from the data below.

A chapter places one with a block of three parts, after its principle and before its first command (the AYOUNI Writing
Framework, "Figures": a diagram of the logic before the code):

    ::: figure NAME
    The caption: what the figure shows, in a sentence or two.
    :::

`tools/build_reader.py` (`filled`) turns the block into the figure; the reader (`tools/build_book.py`) and the PDF
(`tools/print_book.py`) set it with the classes below, whose colours are variables, so the figure follows the light and
the dark theme. Nothing in a figure is typed from a run: a number in a figure is one that its chapter states.

A figure is boxes on a grid and arrows between them. A box has a tone:
    ""   a thing of the program or of the world     "t"  Testoor           "h"  Haro
    "g"  kept, true, accepted                        "b"  refused, false     "p"  a person, or what is designed
    "head"  a column's title, with no frame
"""
import html
import re

W = 640            # the drawing's width, in its own units; scaled to the column: about 0.6 in print, 1.1 on a screen
PAD = 14           # around the drawing
GX, GY = 30, 34    # the gaps between columns and between rows: room for an arrow
BOX_PAD = 10
T_SIZE, T_LINE, T_CHAR = 13.5, 18.0, 7.3      # a box's title
S_SIZE, S_LINE, S_CHAR = 12.0, 16.0, 6.35     # a box's lines

# The variables the figures use, light and dark; the readers add them to their own sets.
VARS_LIGHT = {
    "--fig-paper": "#f7f4ec", "--fig-fill": "#ffffff", "--fig-line": "#cfc8b4", "--fig-ink": "#17140f", "--fig-soft": "#6b6358",
    "--fig-accent": "#d9600f", "--fig-accent-bg": "#fdf1e7", "--fig-blue": "#1f5fa8", "--fig-blue-bg": "#ecf2fa",
    "--fig-good": "#2f6b3a", "--fig-good-bg": "#eaf4ec", "--fig-bad": "#b83838", "--fig-bad-bg": "#f9e9e7",
}
VARS_DARK = {
    "--fig-paper": "#1a1814", "--fig-fill": "#211f19", "--fig-line": "#4a443a", "--fig-ink": "#ece6da", "--fig-soft": "#a99f90",
    "--fig-accent": "#f08a4a", "--fig-accent-bg": "#3a2a1e", "--fig-blue": "#7fb2ec", "--fig-blue-bg": "#1d2a3a",
    "--fig-good": "#7fc28a", "--fig-good-bg": "#1e2e21", "--fig-bad": "#e88a85", "--fig-bad-bg": "#3a2120",
}

CSS = """
figure.book-figure.fig-svg{margin:28px 0 30px;}
figure.fig-svg svg{display:block;width:100%;height:auto;box-sizing:border-box;padding:6px;background:var(--fig-paper);border:1px solid var(--fig-line);border-radius:12px;}
.fig .fb{fill:var(--fig-fill);stroke:var(--fig-line);stroke-width:1.2;}
.fig .fb.t{fill:var(--fig-accent-bg);stroke:var(--fig-accent);stroke-width:1.6;}
.fig .fb.h{fill:var(--fig-blue-bg);stroke:var(--fig-blue);stroke-width:1.6;}
.fig .fb.g{fill:var(--fig-good-bg);stroke:var(--fig-good);stroke-width:1.6;}
.fig .fb.b{fill:var(--fig-bad-bg);stroke:var(--fig-bad);stroke-width:1.6;}
.fig .fb.p{fill:var(--fig-fill);stroke:var(--fig-soft);stroke-width:1.3;stroke-dasharray:5 4;}
.fig .ft{fill:var(--fig-ink);font-family:Inter,Arial,sans-serif;font-weight:600;}
.fig .fs{fill:var(--fig-soft);font-family:Inter,Arial,sans-serif;}
.fig .fh{fill:var(--fig-soft);font-family:Inter,Arial,sans-serif;font-weight:700;letter-spacing:1.2px;}
.fig .ft.t,.fig .fh.t{fill:var(--fig-accent);} .fig .ft.h,.fig .fh.h{fill:var(--fig-blue);}
.fig .ft.g,.fig .fh.g{fill:var(--fig-good);} .fig .ft.b,.fig .fh.b{fill:var(--fig-bad);}
.fig .fa{fill:none;stroke:var(--fig-soft);stroke-width:1.5;}
.fig .fa.g{stroke:var(--fig-good);} .fig .fa.b{stroke:var(--fig-bad);} .fig .fa.p{stroke-dasharray:5 4;}
.fig .fm{fill:var(--fig-soft);} .fig .fm.g{fill:var(--fig-good);} .fig .fm.b{fill:var(--fig-bad);}
.fig .fl{fill:var(--fig-soft);font-family:Inter,Arial,sans-serif;font-style:italic;}
.fig .fl.g{fill:var(--fig-good);} .fig .fl.b{fill:var(--fig-bad);}
"""


def esc(s):
    return html.escape(s, quote=False)


def wrap(text, width, char):
    """The lines of a text in a width, broken between words."""
    most = max(8, int(width / char))
    out, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > most:
            out.append(cur); cur = word
        else:
            cur = f"{cur} {word}" if cur else word
    if cur:
        out.append(cur)
    return out


class Fig:
    def __init__(self, cols, boxes, arrows=(), alt="", note=""):
        self.cols, self.boxes, self.arrows, self.alt, self.note = cols, boxes, list(arrows), alt, note


def B(key, col, row, span, title, lines=(), tone=""):
    return dict(key=key, col=col, row=row, span=span, title=title, lines=list(lines), tone=tone)


def A(a, b, label="", tone=""):
    return (a, b, label, tone)


def draw(fig, fid):
    """The figure as SVG: boxes placed on the grid, each row as tall as its tallest box, then the arrows."""
    cw = (W - 2 * PAD - (fig.cols - 1) * GX) / fig.cols
    for b in fig.boxes:
        b["w"] = b["span"] * cw + (b["span"] - 1) * GX
        inner = b["w"] - 2 * BOX_PAD
        if b["tone"] == "head":
            b["tl"] = wrap(b["title"].upper(), inner, 8.2)
            b["sl"] = []
        else:
            b["tl"] = wrap(b["title"], inner, T_CHAR) if b["title"] else []
            keep = any(re.match(r"^\d+:", l) for l in b["lines"])
            texts = b["lines"] if keep else ([" ".join(b["lines"])] if b["lines"] else [])
            b["sl"] = [l for line in texts for l in wrap(line, inner, S_CHAR)]
        b["h"] = 2 * BOX_PAD + len(b["tl"]) * T_LINE + len(b["sl"]) * S_LINE + (4 if b["tl"] and b["sl"] else 0)
        if b["tone"] == "head":
            b["h"] = len(b["tl"]) * 16 + 4
    rows = max(b["row"] for b in fig.boxes) + 1
    row_h = [max([b["h"] for b in fig.boxes if b["row"] == r] or [0]) for r in range(rows)]
    row_y, y = [], PAD
    for r in range(rows):
        row_y.append(y)
        y += row_h[r] + (GY if row_h[r] else 0)
    height = y - GY + PAD
    if fig.note:
        note_lines = wrap(fig.note, W - 2 * PAD, S_CHAR)
        height += 8 + len(note_lines) * S_LINE
    by = {}
    out = [f'<svg class="fig" viewBox="0 0 {W} {height:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(fig.alt)}">',
           f'<defs>' + "".join(f'<marker id="m{t}-{fid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                               f'<path class="fm {t}" d="M0,0 L10,5 L0,10 z"/></marker>' for t in ("", "g", "b")) + "</defs>"]
    for b in fig.boxes:
        x = PAD + b["col"] * (cw + GX)
        h = row_h[b["row"]] if b["tone"] != "head" else b["h"]
        b.update(x=x, y=row_y[b["row"]], hh=h)
        by[b["key"]] = b
        if b["tone"] != "head":
            out.append(f'<rect class="fb {b["tone"]}" x="{x:.1f}" y="{b["y"]:.1f}" width="{b["w"]:.1f}" height="{h:.1f}" rx="7"/>')
        ty = b["y"] + BOX_PAD + 13
        cls = b["tone"] if b["tone"] in ("t", "h", "g", "b") else ""
        if b["tone"] == "head":
            for line in b["tl"]:
                out.append(f'<text class="fh {cls}" x="{x + 2:.1f}" y="{ty - 8:.1f}" font-size="12">{esc(line)}</text>'); ty += 16
            continue
        for line in b["tl"]:
            out.append(f'<text class="ft {cls}" x="{x + BOX_PAD:.1f}" y="{ty:.1f}" font-size="{T_SIZE}">{esc(line)}</text>'); ty += T_LINE
        if b["tl"] and b["sl"]:
            ty += 4
        for line in b["sl"]:
            out.append(f'<text class="fs" x="{x + BOX_PAD:.1f}" y="{ty - 1:.1f}" font-size="{S_SIZE}">{esc(line)}</text>'); ty += S_LINE
    for a, b_, label, tone in fig.arrows:
        s, d = by[a], by[b_]
        if s["row"] == d["row"]:
            x1, x2 = sorted((s["x"] + s["w"] / 2, d["x"] + d["w"] / 2))
            for o in fig.boxes:
                if o is not s and o is not d and o["row"] == s["row"] and o["tone"] != "head" and x1 < o["x"] + o["w"] / 2 < x2:
                    raise SystemExit(f"figure {fid}: the arrow {a} -> {b_} crosses the box {o['key']}")
        if label and s["row"] == d["row"] and len(label) > 3:
            raise SystemExit(f"figure {fid}: the arrow {a} -> {b_} joins two boxes of one row and has no room for its label {label!r}")
        pts = route(s, d)
        path = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        out.append(f'<path class="fa {tone}" d="{path}" marker-end="url(#m{tone if tone in ("g", "b") else ""}-{fid})"/>')
        if label:
            (x1, y1), (x2, y2) = longest(pts)
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if abs(y1 - y2) < 1:
                out.append(f'<text class="fl {tone}" x="{mx:.1f}" y="{my - 6:.1f}" font-size="11.5" text-anchor="middle">{esc(label)}</text>')
            elif mx + 6 + len(label) * 6.0 > W - PAD:
                out.append(f'<text class="fl {tone}" x="{mx - 6:.1f}" y="{my + 4:.1f}" font-size="11.5" text-anchor="end">{esc(label)}</text>')
            else:
                out.append(f'<text class="fl {tone}" x="{mx + 6:.1f}" y="{my + 4:.1f}" font-size="11.5">{esc(label)}</text>')
    if fig.note:
        ty = height - PAD - (len(note_lines) - 1) * S_LINE
        for line in note_lines:
            out.append(f'<text class="fl" x="{PAD}" y="{ty:.1f}" font-size="{S_SIZE}">{esc(line)}</text>'); ty += S_LINE
    out.append("</svg>")
    return "".join(out)


def route(s, d):
    """The points of an arrow from box s to box d: across a row, or down or up between rows, turning once if it must."""
    if s["row"] == d["row"]:
        y = min(s["y"] + s["hh"], d["y"] + d["hh"]) / 2 + max(s["y"], d["y"]) / 2
        y = (max(s["y"], d["y"]) + min(s["y"] + s["hh"], d["y"] + d["hh"])) / 2
        if s["x"] < d["x"]:
            return [(s["x"] + s["w"], y), (d["x"] - 2, y)]
        return [(s["x"], y), (d["x"] + d["w"] + 2, y)]
    down = d["row"] > s["row"]
    lo, hi = max(s["x"], d["x"]), min(s["x"] + s["w"], d["x"] + d["w"])
    y1 = s["y"] + s["hh"] if down else s["y"]
    y2 = d["y"] - 2 if down else d["y"] + d["hh"] + 2
    if hi - lo > 24:
        x = (lo + hi) / 2
        return [(x, y1), (x, y2)]
    sx, dx = s["x"] + s["w"] / 2, d["x"] + d["w"] / 2
    mid = (d["y"] - GY / 2) if down else (d["y"] + d["hh"] + GY / 2)
    return [(sx, y1), (sx, mid), (dx, mid), (dx, y2)]


def longest(pts):
    best = max(range(len(pts) - 1), key=lambda i: abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]))
    return pts[best], pts[best + 1]


# =================================================================================== the figures, page by page
FIGS = {}


def fig(name, cols, boxes, arrows=(), alt="", note=""):
    FIGS[name] = Fig(cols, boxes, arrows, alt, note)


# ---- Introduction
fig("intro-path", 4, [
    B("t", 0, 0, 1, "A test", ["a small program that runs another one", "and says, at each step, the result it must give"]),
    B("r", 1, 0, 1, "Testoor runs it", ["as a tour: step by step,", "each claim judged on its own"], "t"),
    B("c", 2, 0, 1, "The record", ["one verdict for each claim,", "what ran and what did not,", "a number at the end"], "t"),
    B("d", 3, 0, 1, "A person or a gate", ["reads the record", "and decides"], "p"),
], [A("t", "r"), A("r", "c"), A("c", "d")],
   alt="A test, run by Testoor as a tour, gives a record, from which a person or a gate decides.")

# ---- Part I
fig("ch01-gate", 4, [
    B("a", 0, 0, 1, "AI agents", ["can propose a thousand changes in an hour"]),
    B("g", 1, 0, 1, "A check made by a program", ["checks each change against its rules, and runs its tests"], "p"),
    B("k", 2, 0, 2, "Kept", ["the change passed the check, and enters the program"], "g"),
    B("p", 2, 1, 2, "A person reads", ["only what the check refused,", "or could not judge"], "p"),
], [A("a", "g"), A("g", "k", "", "g"), A("g", "p", "refused or not judged", "b")],
   alt="AI agents propose many changes; a check made by a program keeps those that pass, and a person reads only what it refused or could not judge.")

fig("ch02-refinement", 4, [
    B("v", 0, 0, 1, "A value open to change", ["the ceiling of an account,", "with the lowest trust", "that may change it"]),
    B("r", 1, 0, 1, "A refinement", ["the value, its old and new", "amounts, who proposes it,", "and why"]),
    B("g", 2, 0, 1, "The gate", ["checks it against the rules", "written for that value"], "h"),
    B("k", 3, 0, 1, "Kept", ["written to a new file,", "with its undo written", "in the same step"], "g"),
    B("x", 3, 1, 1, "Refused", ["the gate says which", "rule it breaks"], "b"),
], [A("v", "r"), A("r", "g"), A("g", "k", "", "g"), A("g", "x", "", "b")],
   alt="A value marked open to change; a refinement names it, its new amount, who proposes it and why; the gate keeps it, with its undo, or refuses it.")

fig("ch03-stages", 5, [
    B("s1", 0, 0, 1, "1. structural", ["the ledger is a correct sentence"], "h"),
    B("s2", 1, 0, 1, "2. constraint", ["the value exists, its old amount matches, the new one has the right kind"], "h"),
    B("s3", 2, 0, 1, "3. derivation", ["the changed ledger is still valid"], "h"),
    B("s4", 3, 0, 1, "4. governance", ["the author and the reason are named"], "h"),
    B("s5", 4, 0, 1, "5. trust", ["the proposal's level of trust reaches the value's floor"], "h"),
    B("x", 2, 1, 3, "Refused at the stage that failed", ["with four parts: what was refused, why, what to do next, where the rule is written"], "b"),
], [A("s1", "s2"), A("s2", "s3"), A("s3", "s4"), A("s4", "s5"), A("s5", "x", "an AI agent below the floor", "b")],
   alt="Haro checks a refinement in five stages, structural, constraint, derivation, governance and trust; a proposal that fails one is refused there, with its reason.")

fig("ch04-court", 3, [
    B("d", 0, 0, 1, "A declaration", ["the kinds of things a ledger holds, what each records, the rules between them"], "h"),
    B("c", 1, 0, 1, "The court", ["a program that Haro makes from the declaration"], "h"),
    B("s", 2, 0, 1, "A sentence", ["one bank's ledger, written in the new language"]),
    B("k", 0, 1, 1, "Accepted", ["the sentence keeps every rule"], "g"),
    B("x", 2, 1, 1, "Refused", ["with the name of the rule that it breaks"], "b"),
], [A("d", "c"), A("s", "c"), A("c", "k", "", "g"), A("c", "x", "", "b")],
   alt="Haro makes a court from a declaration; the court checks a sentence and accepts it, or refuses it with the name of the rule that it breaks.")

fig("ch05-rules-tests", 2, [
    B("rh", 0, 0, 1, "What the rules check", [], "head"),
    B("th", 1, 0, 1, "What the tests check", [], "head"),
    B("r", 0, 1, 1, "The value", ["its kind, its amount, who may change it:", "the rules read the change, and run nothing"], "h"),
    B("t", 1, 1, 1, "The program", ["the tests run the program on the changed value", "and say whether its results are still right"], "t"),
    B("x", 0, 2, 2, "A change can keep every rule and still break the program", ["so the gate needs both: the rules' verdict, and the record of the tests"], "p"),
], [A("r", "x"), A("t", "x")],
   alt="The rules check the value without running anything; the tests run the program. A change can keep every rule and still break the program, so the gate needs both.")

fig("ch06-four-needs", 4, [
    B("l", 0, 0, 4, "Softanza's library, 5 October 2026", ["5,267 test files in 153 folders, and five programs to run them"]),
    B("n1", 0, 1, 1, "Tests read as they are", [], "t"),
    B("n2", 1, 1, 1, "One program to run them, trusted by a person and an agent", [], "t"),
    B("n3", 2, 1, 1, "The list of the code that no test ran", [], "t"),
    B("n4", 3, 1, 1, "A failing test that fails again the same way", [], "t"),
    B("g", 0, 2, 4, "The same four things are what a gate needs", [], "h"),
], [A("l", "n1"), A("l", "n2"), A("l", "n3"), A("l", "n4"), A("n1", "g"), A("n2", "g"), A("n3", "g"), A("n4", "g")],
   alt="The library's tests asked for four things, which are also the four things that a gate needs.")

fig("ch07-habits", 2, [
    B("hh", 0, 0, 1, "A common habit", [], "head"),
    B("th", 1, 0, 1, "What Testoor does in its place", [], "head"),
    B("h1", 0, 1, 1, "Rewrite the tests that exist", []), B("t1", 1, 1, 1, "Reads them as they are written", [], "t"),
    B("h2", 0, 2, 1, "Bring one more way of writing them", []), B("t2", 1, 2, 1, "Brings no way of its own", [], "t"),
    B("h3", 0, 3, 1, "Test against a false copy of a platform", []), B("t3", 1, 3, 1, "Runs the platform's own tests on what is made from it", [], "t"),
    B("h4", 0, 4, 1, "Give one percentage of what ran", []), B("t4", 1, 4, 1, "Names the functions that ran, and those that did not", [], "t"),
    B("h5", 0, 5, 1, "Run every test after every change", []), B("t5", 1, 5, 1, "Runs the tests whose paths the change touches", [], "t"),
    B("h6", 0, 6, 1, "Call verified what only a person can judge", []), B("t6", 1, 6, 1, "Waits for a person's verdict, and records it", [], "t"),
], [A(f"h{i}", f"t{i}") for i in range(1, 7)],
   alt="Six common habits of testing, each beside what Testoor does in its place.")

# ---- Part II
fig("ch08-tour", 4, [
    B("t", 0, 0, 1, "A test, read as a tour", ["its steps, and at each step the results that must come"]),
    B("s1", 1, 0, 1, "Step 1", ["claim: true"], "g"),
    B("s2", 2, 0, 1, "Step 2", ["claim: true", "claim: a different result"], "b"),
    B("s3", 3, 0, 1, "Step 3", ["claim: true, still checked"], "g"),
    B("n", 1, 1, 3, "Each claim is judged on its own", ["a claim that differs does not hide what the others found"], "t"),
], [A("t", "s1"), A("s1", "s2"), A("s2", "s3"), A("s2", "n")],
   alt="Testoor reads a test as a tour of steps, with claims at each step, and judges each claim on its own.")

fig("ch09-words", 4, [
    B("sc", 0, 0, 1, "Scenario", ["opens a step", "and gives it a title"]),
    B("gi", 1, 0, 1, "Given", ["what the step starts from"]),
    B("wh", 2, 0, 1, "When", ["what is done"]),
    B("th", 3, 0, 1, "Then", ["a claim: its words, the result the program gave, the result expected"]),
    B("r", 0, 1, 4, "testoor walk", ["runs every test of a folder, judges each Then, and prints the record line by line"], "t"),
], [A("sc", "gi"), A("gi", "wh"), A("wh", "th"), A("th", "r")],
   alt="The four functions that write a test, Scenario, Given, When and Then; testoor walk runs the test and judges each claim.")

fig("ch10-three-ways", 3, [
    B("a", 0, 0, 1, "A scenario", ["steps, each with its claims:", "reads as a story"]),
    B("b", 1, 0, 1, "A list of claims", ["one claim on each line:", "short to write"]),
    B("c", 2, 0, 1, "Results in the code", ["the expected result under the line:", "reads as an example"]),
    B("t", 0, 1, 3, "Testoor reads all three as tours, in one run, with one record", ["and brings no way of its own"], "t"),
], [A("a", "t"), A("b", "t"), A("c", "t")],
   alt="Three ways of writing a test, each read by Testoor as a tour, in one run with one record.")

fig("ch11-note", 3, [
    B("c", 0, 0, 1, "A line of code", ["? Total([4, 10, 6])", "which prints its result"]),
    B("n", 1, 0, 1, "A note under it", ["#--> 20", "which the computer ignores"]),
    B("t", 2, 0, 1, "Read as a claim", ["Testoor runs the line and finds 20 in what it printed"], "t"),
], [A("c", "n"), A("n", "t")],
   alt="An expected result written as a note under a line of code is read by Testoor as a claim.")

fig("ch12-version", 4, [
    B("l", 0, 0, 1, "The library's own tests", ["what the library claims"]),
    B("c", 1, 0, 1, "Copies", ["only the lines that load the library are changed"], "t"),
    B("v", 2, 0, 1, "Run on the version", ["an older release, or a team's changed copy"], "t"),
    B("r", 3, 0, 1, "The list", ["each claim true for the library and different for the version"], "t"),
], [A("l", "c"), A("c", "v"), A("v", "r")],
   alt="The library's own tests are copied, their load lines changed, and run on a version; Testoor lists each claim that the version no longer keeps.")

# ---- Part III
fig("ch13-verdicts", 3, [
    B("q1", 0, 0, 1, "Did the run reach the claim?", []),
    B("u", 1, 0, 1, "not reached", ["unreached: the run stopped before it"]),
    B("q2", 0, 1, 1, "Did the run print the claim's verdict?", []),
    B("q3", 1, 1, 1, "Did it print a person's mark?", []),
    B("w", 2, 1, 1, "waiting for a person", ["unperceived, until a person says yes or no"], "p"),
    B("q4", 0, 2, 1, "Is the result the one expected?", []),
    B("x", 1, 2, 1, "diverged", ["a different result: the program or the test is wrong"], "b"),
    B("j", 2, 2, 1, "could not be judged", ["unjudged: the run skipped it"]),
    B("k", 0, 3, 1, "kept", ["the claim is true"], "g"),
], [A("q1", "u", "no"), A("q1", "q2", "yes"), A("q2", "q3", "no"), A("q3", "w", "yes"), A("q3", "j", "no"),
    A("q2", "q4", "yes"), A("q4", "k", "yes", "g"), A("q4", "x", "no", "b")],
   alt="Five verdicts on a claim: not reached, could not be judged, waiting for a person, kept, or diverged.")

fig("ch14-two-results", 2, [
    B("e", 0, 0, 1, "The result expected", ["what the test says must come"]),
    B("g", 1, 0, 1, "The result given", ["what the program gave"]),
    B("d", 0, 1, 2, "Side by side, and you decide", ["which is wrong: the program, or the test"], "p"),
], [A("e", "d"), A("g", "d")],
   alt="When a claim is false, Testoor shows the two results side by side, and a person decides which of the two is wrong.")

fig("ch15-passing", 2, [
    B("y", 0, 0, 1, "What a passing tour tells you", [], "head"),
    B("n", 1, 0, 1, "What it does not tell you", [], "head"),
    B("a", 0, 1, 1, "Every claim was true", ["on the day it ran, on the inputs it gave, in the parts it ran"], "g"),
    B("b", 1, 1, 1, "Nothing about the rest", ["the parts of the program it did not run, the inputs it did not give"], "p"),
], [], alt="A passing tour says that its claims were true on the inputs it gave and the parts it ran, and nothing about the rest.")

fig("ch16-record", 4, [
    B("rec", 0, 0, 4, "One record of each run, in two forms", ["a text for a person, and a file in JSON for a program or an AI agent"], "t"),
    B("n", 0, 1, 1, "Two numbers", ["the tours owned, the tours run: never added"], "t"),
    B("l", 1, 1, 1, "A list", ["each tour that did not run, with the reason"], "t"),
    B("e", 2, 1, 2, "One number at the end", ["0: none false, every tour finished", "1: otherwise", "2: Testoor could not run"], "t"),
], [A("rec", "n"), A("rec", "l"), A("rec", "e")],
   alt="Each run writes one record in two forms, gives two numbers and the list of what did not run, and ends with 0, 1 or 2.")

fig("ch17-same", 4, [
    B("p", 0, 0, 1, "A person at a keyboard", []),
    B("g", 0, 1, 1, "A program that checks every change", []),
    B("a", 0, 2, 1, "An AI agent", []),
    B("t", 1, 1, 1, "One small program", ["gives the verdicts, whatever the language of the program tested"], "t"),
    B("r", 2, 1, 2, "One record", ["each reads what the others were told"], "t"),
], [A("p", "t"), A("g", "t"), A("a", "t"), A("t", "r")],
   alt="A person, a program and an AI agent start the same small program and read the same record.")

# ---- Part IV
fig("ch18-graph", 3, [
    B("h", 0, 0, 1, "Haro reads the program", ["without running it, and lists each function and each call"], "h"),
    B("t", 1, 0, 1, "Testoor writes it down", ["each function a dot, each call a line from one dot to another"], "t"),
    B("g", 2, 0, 1, "The graph", ["complete when it holds every call of the program"]),
], [A("h", "t"), A("t", "g")],
   alt="Haro lists the functions and calls of a program; Testoor writes them as dots and lines, the graph.")

fig("ch19-paths", 4, [
    B("tour", 0, 0, 1, "A tour", ["its steps call functions"], "t"),
    B("f1", 1, 0, 1, "Average()", ["ran"], "g"),
    B("f2", 2, 0, 1, "Total()", ["ran: called by Average()"], "g"),
    B("f3", 1, 1, 1, "Receipt()", ["no tour ran it: named in the report"]),
    B("r", 3, 0, 1, "The list", ["the functions on the paths, and each function that no tour ran"], "t"),
], [A("tour", "f1"), A("f1", "f2"), A("f2", "r")],
   alt="A tour's calls make a path on the graph; Testoor lists the functions on the paths and names each function that no tour ran.")

fig("ch20-recall", 2, [
    B("ask", 0, 0, 2, "Ask(\"Largest\", ...)", ["builds the name of the function to call while it runs"]),
    B("g", 0, 1, 1, "The graph", ["cannot see that call: Ask() is open"], "h"),
    B("run", 1, 1, 1, "The run", ["a probe notes each function called: Ask() and Largest()"], "t"),
    B("c", 0, 2, 2, "Compared", ["Largest() was entered by a call that the graph did not show"], "t"),
], [A("ask", "g"), A("ask", "run"), A("g", "c"), A("run", "c")],
   alt="The graph misses a call by a name built at run time; Testoor compares the graph with a run and names the function entered by the unseen call.")

fig("ch21-impact", 4, [
    B("c", 0, 0, 1, "A change to Largest()", []),
    B("r", 1, 0, 1, "Its reach", ["Largest() and every function that calls it: Receipt()"], "t"),
    B("s", 2, 0, 1, "Tours to run again", ["the tour of Largest(), the tour of Receipt()"], "g"),
    B("k", 3, 0, 1, "Left out", ["the tour of Average(): the change does not concern it"]),
    B("n", 1, 1, 3, "When the graph is not complete, every tour is selected", ["a call the graph cannot follow could reach the change"], "t"),
], [A("c", "r"), A("r", "s")],
   alt="A change reaches a function and its callers; the tours whose paths pass there are run again, the others left out, unless the graph is not complete.")

# ---- Part V
fig("ch22-varies", 4, [
    B("m", 0, 0, 1, "Haro's checker marks", ["each function whose own lines read the time, choose at random, read a file or what a person types, start a program, or load code"], "h"),
    B("f", 1, 0, 1, "Testoor follows the calls", ["a function that calls a marked one can vary too"], "t"),
    B("l", 2, 0, 2, "The list", ["every function that can make two runs differ, by what, and through which calls"], "t"),
], [A("m", "f"), A("f", "l")],
   alt="Haro's checker marks the functions that read outside sources; Testoor follows the calls and lists every function that can make two runs differ.")

fig("ch23-clock", 3, [
    B("p", 0, 0, 1, "The program asks ClockNow()", ["the time"]),
    B("t", 1, 0, 1, "The test supplies it", ["held still, or moved forward by steps that the test makes"], "t"),
    B("s", 2, 0, 1, "The same time at every run", [], "g"),
], [A("p", "t"), A("t", "s")],
   alt="The test supplies the time that the program reads, held still or moved by steps, so every run reads the same time.")

fig("ch24-seed", 3, [
    B("s", 0, 0, 1, "A seed", ["the starting number that the test gives"], "t"),
    B("c", 1, 0, 1, "Each random choice", ["is computed from it"]),
    B("r", 2, 0, 1, "The same choices, the same run", ["on the same system"], "g"),
], [A("s", "c"), A("c", "r")],
   alt="Random choices from a test's seed are the same at every run on one system.")

fig("ch25-interruption", 4, [
    B("s1", 0, 0, 1, "Step 1", []), B("s2", 1, 0, 1, "Step 2", []),
    B("s3", 2, 0, 1, "Step 3", ["the second program stops here, as the test wrote before the run"]),
    B("s4", 3, 0, 1, "Steps 4 and 5", ["the run goes on; then the test checks what it did"]),
    B("c", 0, 1, 4, "Testoor's clock tells the program at that step, in every run", ["a test can also make the clock jump forward"], "t"),
], [A("s1", "s2"), A("s2", "s3"), A("s3", "s4")],
   alt="A test writes before the run that a second program stops at the third step; Testoor's clock tells the program so at that step in every run.")

fig("ch26-unset", 2, [
    B("a", 0, 0, 1, "A test of two dice that sets nothing", ["it reaches a random throw and the clock"], ""),
    B("b", 1, 0, 1, "The same test with a seed and a stepped clock", [], ""),
    B("la", 0, 1, 1, "Listed twice", ["it passed, with no seed and no clock: chance not set, time not set"]),
    B("lb", 1, 1, 1, "Not listed", ["what it depends on is set"], "g"),
], [A("a", "la", "", "b"), A("b", "lb", "", "g")],
   alt="A tour that reaches the time and chance without setting them is listed; the same tour with a seed and a stepped clock is not.")

# ---- Part VI
fig("ch27-ladder", 1, [
    B("g5", 0, 0, 1, "5  proved", ["for all inputs, by a checker: designed"], "p"),
    B("g4", 0, 1, 1, "4  exhausted", ["true for every input inside a limit"], "t"),
    B("g3", 0, 2, 1, "3  generalised", ["true for many inputs"], "t"),
    B("g2", 0, 3, 1, "2  exemplified", ["a tour whose claims were true ran it"], "g"),
    B("g1", 0, 4, 1, "1  observed", ["a tour ran it"]),
    B("g0", 0, 5, 1, "0  named", ["Testoor has listed the function"]),
], [A("g0", "g1"), A("g1", "g2"), A("g2", "g3"), A("g3", "g4"), A("g4", "g5")],
   alt="Six grades of evidence, from 0, a function only listed, to 5, a claim proved for all inputs.")

fig("ch28-shrink", 4, [
    B("c", 0, 0, 1, "A claim for every list", ["of up to ten numbers"]),
    B("m", 1, 0, 1, "Testoor makes the lists", ["and tries the claim on each"], "t"),
    B("f", 2, 0, 1, "A list on which it is false", ["[-14], the eleventh"], "b"),
    B("s", 3, 0, 1, "Made smaller, step by step", ["to [-1]: the mistake, and nothing else"], "t"),
], [A("c", "m"), A("m", "f"), A("f", "s")],
   alt="Testoor tries a claim on lists that it makes; when it is false on one, it shrinks that list step by step to a small one.")

fig("ch29-every", 4, [
    B("e", 0, 0, 1, "1 empty list", []), B("o", 1, 0, 1, "2 lists of one item", []),
    B("t", 2, 0, 1, "4 lists of two", []), B("h", 3, 0, 1, "8 lists of three", []),
    B("a", 0, 1, 4, "15 lists in all, each item one of two values: Testoor tries every one", ["a claim true on each is true for every input inside that limit"], "t"),
], [A("e", "a"), A("o", "a"), A("t", "a"), A("h", "a")],
   alt="With two values for each item, there are fifteen lists of up to three items, and Testoor tries all fifteen.")

fig("ch30-proof", 3, [
    B("c", 0, 0, 1, "Haro's checker reads the code", ["without running it"], "h"),
    B("p", 1, 0, 1, "It proves a claim for all inputs", ["a line that adds a text to a number fails at every run"], "h"),
    B("g", 2, 0, 1, "Grade 5", ["for a proof that a function ends: designed"], "p"),
], [A("c", "p"), A("p", "g", "", "p")],
   alt="Haro's checker proves some claims for all inputs without running the program; grade 5 is the name that Testoor's record will give such a proof.")

# ---- Part VII
fig("ch31-mutant", 4, [
    B("c", 0, 0, 1, "A copy of the program", ["one result changed on purpose: a mistake put in"], "t"),
    B("r", 1, 0, 1, "The tours run again", [], "t"),
    B("k", 2, 0, 2, "A tour fails: the mistake is found", [], "g"),
    B("s", 2, 1, 2, "Every tour still passes: they would not have found it", [], "b"),
], [A("c", "r"), A("r", "k", "", "g"), A("r", "s", "", "b")],
   alt="Testoor puts a mistake into a copy of the program and runs the tours; a tour that still passes would not have found that mistake.")

fig("ch32-agree", 3, [
    B("l", 0, 0, 3, "A list that Testoor makes", [], "t"),
    B("a", 0, 1, 1, "Sort()", ["changes the list itself"]),
    B("b", 1, 1, 1, "Sorted()", ["gives a new list"]),
    B("c", 2, 1, 1, "SortQ()", ["sorts, in a chain of steps"]),
    B("s", 0, 2, 3, "The three must give the same order", ["no person writes an expected result"], "g"),
], [A("l", "a"), A("l", "b"), A("l", "c"), A("a", "s"), A("b", "s"), A("c", "s")],
   alt="Three ways to sort the same list must give the same order, so Testoor checks them on lists it makes, with no expected result written.")

fig("ch33-golden", 4, [
    B("s", 0, 0, 1, "Stored cases", ["tests whose right verdicts a person decided"]),
    B("j", 1, 0, 1, "Testoor judges them again", ["each time its own tests run"], "t"),
    B("c", 2, 0, 1, "New verdicts compared with the stored ones", [], "t"),
    B("x", 3, 0, 1, "A changed verdict is seen", ["at the next run of Testoor's tests"], "b"),
], [A("s", "j"), A("j", "c"), A("c", "x")],
   alt="Testoor judges stored cases again each time its own tests run, and a change that alters one verdict is seen.")

fig("ch34-book", 4, [
    B("c", 0, 0, 1, "Each chapter", ["its blocks, of five kinds, each a claim"]),
    B("t", 1, 0, 1, "One tour", ["each block's claim"], "t"),
    B("r", 2, 0, 1, "Testoor's record", ["each chapter's verdict and its claims"], "t"),
    B("p", 3, 0, 1, "Printed in chapter 34", ["with the date of the run"]),
], [A("c", "t"), A("t", "r"), A("r", "p")],
   alt="Each chapter of the book is a tour that Testoor runs; its record is printed in chapter 34.")

# ---- Part VIII
fig("ch35-perceived", 4, [
    B("c", 0, 0, 1, "A claim for a sense", ["a sound, a colour, a sentence"]),
    B("p", 1, 0, 1, "A person listens or looks", ["their name, the date, their words"], "p"),
    B("y", 2, 0, 2, "yes: kept", ["the record keeps who said it, and what"], "g"),
    B("n", 2, 1, 2, "no: diverged", ["the run ends with 1"], "b"),
    B("w", 0, 1, 2, "Until then: waiting for a person", ["a state, not a failure: the run ends with 0"], "p"),
], [A("c", "p"), A("p", "y", "", "g"), A("p", "n", "", "b")],
   alt="A claim that only a person can judge waits until a person says yes or no; the record keeps their name, the date and their words.")

fig("ch36-listening", 2, [
    B("ch", 0, 0, 1, "What the counters measured", [], "head"),
    B("ph", 1, 0, 1, "What a person heard", [], "head"),
    B("c", 0, 1, 1, "Delivery", ["frames lost, buffers late, sound cards refused: none"], "g"),
    B("p", 1, 1, 1, "Four mistakes", ["speech at twice its speed; a sentence cut at its end; a first message that began at its last words; text running ahead of its sound"], "b"),
], [], alt="The counters of the sound plane found nothing wrong with delivery, while a person who listened heard four mistakes.")

# ---- Part IX
fig("ch37-ledger", 4, [
    B("d", 0, 0, 1, "The ledger's declaration", ["an account: holder, currency, ceiling; a daily limit on one account; one limit per account"], "h"),
    B("c", 1, 0, 1, "The ledger's court", ["made by Haro from it"], "h"),
    B("a", 2, 0, 2, "A ledger of two accounts and one limit: accepted", [], "g"),
    B("x", 2, 1, 2, "Two limits on one account: refused", ["the rule it breaks is named"], "b"),
], [A("d", "c"), A("c", "a", "", "g"), A("c", "x", "", "b")],
   alt="The ledger's declaration gives the court, which accepts a ledger of two accounts and one limit and refuses two limits on one account.")

fig("ch38-cases", 4, [
    B("f", 0, 0, 1, "A file of cases", ["beside each language that Haro makes"], "h"),
    B("c", 1, 0, 1, "Each case", ["a sentence, with the verdict its court must give"], "h"),
    B("s", 2, 0, 1, "Read as a step", ["each thing the case states is a claim"], "t"),
    B("r", 3, 0, 1, "Haro's ten files", ["134 cases, 349 claims, all true"], "g"),
], [A("f", "c"), A("c", "s"), A("s", "r")],
   alt="Each case of a language's file is read by Testoor as a step, and each thing it states as a claim, without changing the file.")

fig("ch39-name", 3, [
    B("c", 0, 0, 1, "A case expects a refusal", ["by the name of the rule"], "h"),
    B("m", 1, 0, 1, "The court's machine form", ["gives the name of the rule that refused"], "h"),
    B("y", 2, 0, 1, "The same name: true", [], "g"),
    B("n", 2, 1, 1, "Another name: a different result", ["even when the sentence is refused"], "b"),
], [A("c", "m"), A("m", "y", "", "g"), A("m", "n", "", "b")],
   alt="A refusal is right only when the right rule makes it; Testoor compares the rule's name from the court's machine form.")

fig("ch40-builds", 2, [
    B("c", 0, 0, 2, "One case", [], "h"),
    B("f", 0, 1, 1, "The fast build", [], "h"),
    B("s", 1, 1, 1, "The build that checks", ["each index and each number's size, as it runs"], "h"),
    B("t", 0, 2, 2, "One more claim: the same bytes", ["on Haro's 134 cases, every such claim held"], "g"),
], [A("c", "f"), A("c", "s"), A("f", "t"), A("s", "t")],
   alt="Each case runs on Haro's two builds, and one more claim says that the two printed the same bytes.")


# ---- Part X
fig("ch41-cases", 3, [
    B("a", 0, 0, 1, "Aicha, an AI agent, proposes", ["the ceiling from 5,000,000 to 9,000,000"]),
    B("x", 1, 0, 1, "Refused", ["at the trust stage: below the floor"], "b"),
    B("o", 0, 1, 1, "Someone the rule allows proposes the same", []),
    B("k", 1, 1, 1, "Accepted", [], "g"),
    B("u", 2, 1, 1, "Undone", ["the ledger exactly as it was"], "g"),
    B("t", 0, 2, 3, "Testoor runs these cases as tours", ["on a copy of the ledger, so the original stays as it was"], "t"),
], [A("a", "x", "", "b"), A("o", "k", "", "g"), A("k", "u")],
   alt="Haro's cases of refinement: an AI agent's raise refused at the trust stage, the same raise accepted from someone allowed and undone exactly; Testoor runs them on a copy.")

fig("ch42-cascade", 4, [
    B("v", 0, 0, 1, "The value changed", ["the ceiling"]),
    B("p", 1, 0, 1, "The functions that read it", ["listed by the program's authors"], "p"),
    B("c", 2, 0, 1, "The functions that call them", ["given by the graph"], "t"),
    B("t", 3, 0, 1, "The tours to run", ["the tests that name a function of the cascade"], "t"),
], [A("v", "p"), A("p", "c"), A("c", "t")],
   alt="A refinement's cascade: the functions that read the value, listed by the authors, and their callers from the graph; the tests that name them are the tours to run.")

fig("ch43-gate", 4, [
    B("r", 0, 0, 1, "A refinement", []),
    B("c", 1, 0, 1, "Haro's court accepts it", [], "h"),
    B("t", 2, 0, 1, "The tours run", ["on the program as the refinement would leave it"], "t"),
    B("k", 3, 0, 1, "Kept: every claim true", ["with the record of its run and its seed: it can be run again, and undone"], "g"),
    B("x", 3, 1, 1, "Refused: a claim false", ["the false claim named; the court's files removed"], "b"),
], [A("r", "c"), A("c", "t"), A("t", "k", "", "g"), A("t", "x", "", "b")],
   alt="The gate keeps a refinement when the tours that concern it pass, with its record and seed, and refuses it, naming the false claim, when one does not.")

fig("ch44-policy", 3, [
    B("w", 0, 0, 1, "Who proposes", ["llm, sandboxed, external, trusted: the level of trust"]),
    B("c", 0, 1, 1, "What a mistake would cost", ["the tier of the value, given by the team"]),
    B("e", 1, 0, 2, "The evidence required", ["for an AI agent on a costly value: every claim true; a claim not judged refuses it"], "t"),
    B("x", 1, 1, 2, "The policy's own court refuses an agent's proposal to weaken the rule that applies to it", [], "h"),
], [A("w", "e"), A("c", "e")],
   alt="The evidence required depends on who proposes a refinement and on what a mistake would cost; the policy's own court refuses an agent's attempt to weaken it.")

fig("ch45-options", 3, [
    B("o1", 0, 0, 1, "Option 1", ["amount <= daily"]),
    B("o2", 1, 0, 1, "Option 2", ["daily >= amount"]),
    B("o3", 2, 0, 1, "Option 3", ["amount < daily"]),
    B("t", 0, 1, 3, "The same tours, with one seed", [], "t"),
    B("r1", 0, 2, 1, "The reference", ["the first option that the court accepts"]),
    B("r2", 1, 2, 1, "Agrees with option 1", ["every claim has the same verdict"], "g"),
    B("r3", 2, 2, 1, "Differs from option 1", ["one claim gets another verdict"], "b"),
], [A("o1", "t"), A("o2", "t"), A("o3", "t"), A("t", "r1"), A("t", "r2", "", "g"), A("t", "r3", "", "b")],
   alt="Three ways of writing a limit's rule are run on the same tours; the gate names the option whose verdicts differ from the first.")

fig("ch46-removed", 3, [
    B("b", 0, 0, 1, "The record before the change", ["every claim, by its words"]),
    B("a", 0, 1, 1, "The record after it", []),
    B("c", 1, 0, 1, "Compared", ["claim by claim"], "t"),
    B("l", 2, 0, 1, "Each claim no longer there", ["listed for a person to judge"], "p"),
], [A("b", "c"), A("a", "c"), A("c", "l")],
   alt="Testoor compares the record before a change with the record after it, and lists each claim that is no longer there for a person to judge.")

fig("ch47-proposes", 2, [
    B("f", 0, 0, 1, "A claim was false", []),
    B("n", 1, 0, 1, "A function that no tour runs", []),
    B("s", 0, 1, 1, "The functions to suspect", ["those the test names and its run reached, the least called first"], "t"),
    B("d", 1, 1, 1, "A draft of six lines", ["it calls the function and prints the result"], "t"),
    B("p", 0, 2, 2, "Someone decides", ["what to correct, a person or an AI agent; a person writes the draft's claim"], "p"),
], [A("f", "s"), A("n", "d"), A("s", "p"), A("d", "p")],
   alt="Testoor lists the functions to suspect for a false claim and drafts a test for a function that no tour runs; someone decides what to correct, and a person writes the claim.")

# ---- Part XI
fig("ch48-python", 4, [
    B("t", 0, 0, 1, "A Python test", ["prints its plan, its steps and its claims"]),
    B("j", 1, 0, 1, "testoor run", ["judges the lines that the test prints"], "t"),
    B("k", 2, 0, 1, "3 claims true", [], "g"),
    B("u", 3, 0, 1, "1 not reached", ["the program halted on an empty list: Testoor gives 1"], "b"),
], [A("t", "j"), A("j", "k"), A("k", "u")],
   alt="A Python test prints Testoor's lines; Testoor judges them: three claims true, one not reached, and the number 1.")

fig("ch49-two-files", 4, [
    B("g", 0, 0, 1, "The team's tool", ["prints the functions and the calls, and says that it looked"]),
    B("w", 0, 1, 1, "The team's watcher", ["each test prints the name of each function it runs"]),
    B("gr", 1, 0, 1, "The graph", [], "t"),
    B("gd", 1, 1, 1, "The grades", [], "t"),
    B("i", 2, 0, 2, "Which tests to run after a change", [], "t"),
    B("r", 2, 1, 2, "The graph checked against a run", [], "t"),
], [A("g", "gr"), A("w", "gd"), A("gr", "i"), A("gd", "r"), A("gr", "r")],
   alt="With two small files of its own, a team that writes Python gets the graph, the grades, the choice of tests after a change and the check of the graph against a run.")

fig("ch50-team", 4, [
    B("d1", 0, 0, 1, "Day one", ["the tests the team has run as they are"]),
    B("w", 1, 0, 1, "The first weeks", ["one line in a test, then claims"]),
    B("f", 2, 0, 1, "A floor", ["the least that a run must give, written in a manifest"], "t"),
    B("m", 3, 0, 1, "A higher floor for money", ["a claim must be true"], "t"),
    B("c", 0, 1, 4, "At each change, on the team's server: git diff, the graph, what the change reaches, the run; 0 lets it in, 1 refuses it", [], "t"),
], [A("d1", "w"), A("w", "f"), A("f", "m")],
   alt="A team runs its tests as they are on day one, adds lines and claims in the first weeks, then requires a floor at each change, higher for the code that handles money.")

fig("ch51-beside", 2, [
    B("uh", 0, 0, 1, "A usual testing tool", [], "head"),
    B("th", 1, 0, 1, "What Testoor does for each part", [], "head"),
    B("r", 0, 1, 1, "A runner", ["finds the tests and starts them"]), B("rt", 1, 1, 1, "Starts the team's runner as one test", [], "t"),
    B("c", 0, 2, 1, "Comparisons", ["assertEqual, assert"]), B("ct", 1, 2, 1, "Reads each test's result: one claim, true or not", [], "t"),
    B("m", 0, 3, 1, "A measure of the lines that ran", []), B("mt", 1, 3, 1, "A grade for each function", [], "t"),
], [A("r", "rt"), A("c", "ct"), A("m", "mt")],
   alt="The three parts of a usual testing tool, each beside what Testoor does for it.")

fig("ch52-report", 2, [
    B("q1", 0, 0, 1, "How much of the program do tests run?", ["section 1: the functions counted by grade"]),
    B("q2", 1, 0, 1, "What is not tested?", ["sections 2 and 6: each function no test ran, and where a check adds most"]),
    B("q3", 0, 1, 1, "Is any claim false?", ["sections 3 and 4: the tests and their claims"]),
    B("q4", 1, 1, 1, "What does the change reach?", ["section 5: the functions and the tests to run again"]),
    B("n", 0, 2, 2, "Section 7: what the page does not claim", ["no proof, no percentage, nothing beyond its stamp"], "t"),
], [], alt="Four questions of a person who decides, each answered by sections of the report, and a last section on what the page does not claim.")

# ---- Conclusion
fig("concl-principles", 4, [
    B("p", 0, 0, 2, "Seven principles", ["read the tests; say what happened; see the graph; write down what changes; grade the evidence; test the tests; keep a person's verdict"], "t"),
    B("g", 2, 0, 1, "The gate", ["acts on the record"], "h"),
    B("d", 3, 0, 1, "A person decides", [], "p"),
    B("h", 0, 1, 2, "With Haro", ["the graph, the marks of what varies, the cases and the refinements: every part of the book"], "h"),
    B("a", 2, 1, 2, "With any language", ["the first five, with two small files of the team"], "t"),
], [A("p", "g"), A("g", "d"), A("p", "h"), A("p", "a")],
   alt="The principles give the gate its record, and a person decides; Haro applies them most fully, and any language the first five.")


def figure_html(name, label, caption, uid):
    """The figure as the readers set it."""
    if name not in FIGS:
        raise SystemExit(f"figures.py has no figure named {name!r}")
    f = FIGS[name]
    return (f'<figure class="book-figure fig-svg" id="figure-{uid}">{draw(f, uid)}'
            f'<figcaption><span class="plate-n">{html.escape(label)}</span> {caption}</figcaption></figure>')


if __name__ == "__main__":
    # a sheet of every figure, for a person to look at: build/figures.html
    import pathlib
    root = pathlib.Path(__file__).resolve().parent.parent
    vars_css = ":root{" + "".join(f"{k}:{v};" for k, v in VARS_LIGHT.items()) + "}"
    body = "".join(f"<h3>{n}</h3>" + figure_html(n, n, FIGS[n].alt, n.replace(".", "-")) for n in FIGS)
    (root / "build").mkdir(exist_ok=True)
    (root / "build" / "figures.html").write_text(f"<!doctype html><meta charset=utf-8><style>body{{max-width:820px;margin:20px auto;font-family:Georgia}}{vars_css}{CSS}</style>{body}",
                                                 encoding="utf-8")
    print(f"{len(FIGS)} figures in build/figures.html")
