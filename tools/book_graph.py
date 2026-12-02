"""Draw a graph record that Testoor wrote as dots and lines, for a `graph` block of a page.

    ```graph PATH [RUN]
    ```

PATH is a graph record (`testoor graph`, `testoor probe --out`) in the chapter's working copy; RUN, when given, is the
record of a walk judged against it (`testoor walk ... --graph PATH --ladder --json`), whose ladder fills each dot that a
tour ran. The drawing is the book's, made from the records at build time: nothing in it is typed. Each figure carries the
same facts in words, for a reader of the text pages.

Layout: callers above the functions they call. A function no function of the graph calls stands on the first row; every
other stands one row below the lowest of its callers. Within a row, a dot stands under the middle of its callers.
"""
import html

WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]


def count(n, one, many):
    w = WORDS[n] if n < len(WORDS) else str(n)
    return f"{w} {one if n == 1 else many}"


def series(names):
    names = list(names)
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


def levels(nodes, edges):
    ids = [n["id"] for n in nodes]
    callers = {i: [] for i in ids}
    for e in edges:
        if e["from"] in callers and e["to"] in callers and e["from"] != e["to"]:
            callers[e["to"]].append(e["from"])
    lv = {i: 0 for i in ids}
    for _ in range(len(ids)):          # longest path from a function nobody calls; a cycle stops at the bound
        changed = False
        for i in ids:
            want = max((lv[c] + 1 for c in callers[i]), default=0)
            if want > lv[i] and want < len(ids):
                lv[i], changed = want, True
        if not changed:
            break
    return lv, callers


def draw(graph, run=None, uid="g"):
    nodes = [n for n in graph.get("nodes", []) if n.get("kind") != "top"]
    ids = {n["id"] for n in nodes}
    edges = [e for e in graph.get("edges", []) if e["from"] in ids and e["to"] in ids]
    lv, callers = levels(nodes, edges)
    rows = {}
    for n in nodes:
        rows.setdefault(lv[n["id"]], []).append(n["id"])
    gap_x, gap_y, top, side, r = 150, 128, 34, 30, 9
    width = side * 2 + gap_x * max(1, max(len(v) for v in rows.values()) if rows else 1)
    x = {}
    for k in sorted(rows):
        row = rows[k]
        if k > 0:                      # under the middle of its callers, then the graph's order
            pos = {i: sum(x[c] for c in callers[i] if c in x) / max(1, len([c for c in callers[i] if c in x])) for i in row}
            row.sort(key=lambda i: pos[i])
        span = gap_x * len(row)
        left = (width - span) / 2 + gap_x / 2
        for j, i in enumerate(row):
            x[i] = left + j * gap_x
    y = {i: top + lv[i] * gap_y for i in x}
    height = top + gap_y * (max(lv.values()) if lv else 0) + 50
    grade = {}
    if run:
        for n in (run.get("ladder") or {}).get("nodes", []):
            grade[n["id"]] = n.get("grade", "")
    name = {n["id"]: n.get("name", n["id"]) for n in nodes}

    out = [f'<svg viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" style="max-width:100%;height:auto" '
           f'role="img" aria-label="{html.escape(words(graph, run))}" xmlns="http://www.w3.org/2000/svg">',
           f'<defs><marker id="{uid}-arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" '
           f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--soft)"/></marker></defs>']
    for e in edges:
        x1, y1, x2, y2 = x[e["from"]], y[e["from"]], x[e["to"]], y[e["to"]]
        if y2 > y1:
            # a line down leaves from under the caller's name, with a clear gap: the name's lowest letters end about
            # r + 24 below the dot's centre, so a line that starts at r + 34 never touches them
            y1 += r + 34
        dx, dy = x2 - x1, y2 - y1
        d = max(1.0, (dx * dx + dy * dy) ** 0.5)
        lead = 0 if y2 > y[e["from"]] else r + 3
        sx, sy = x1 + dx / d * lead, y1 + dy / d * lead
        ex, ey = x2 - dx / d * (r + 4), y2 - dy / d * (r + 4)
        out.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" style="stroke:var(--soft)" '
                   f'stroke-width="1.6" marker-end="url(#{uid}-arrow)"/>')
    for n in nodes:
        i = n["id"]
        g = grade.get(i, "named" if run else "")
        if g == "exemplified":
            fill = "var(--accent)"
        elif g == "observed":
            fill = "var(--soft)"
        elif g == "named":
            fill = "var(--bg)"
        else:
            fill = "var(--ink)"
        stroke = "var(--accent)" if run else "var(--ink)"
        dash = ""
        if n.get("open"):
            # a call the reading cannot see: a dashed ring, and a dashed line that leads to no dot
            dash = ' stroke-dasharray="3 2"'
            if not run:
                fill = "var(--bg)"
            # leaving the dot to the right, above the height of its name, so it passes clear of the name
            out.append(f'<line x1="{x[i] + r + 3:.1f}" y1="{y[i]:.1f}" x2="{x[i] + 52:.1f}" y2="{y[i]:.1f}" '
                       f'style="stroke:var(--soft)" stroke-width="1.6" stroke-dasharray="4 3"/>')
            out.append(f'<text x="{x[i] + 57:.1f}" y="{y[i] + 6:.1f}" '
                       f'style="fill:var(--soft);font:600 17px system-ui,sans-serif">?</text>')
        out.append(f'<circle cx="{x[i]:.1f}" cy="{y[i]:.1f}" r="{r}" style="fill:{fill};stroke:{stroke}" stroke-width="2"{dash}/>')
        # the name under its dot, on a band of the figure's ground, so a line that passes under it does not cut it
        out.append(f'<text x="{x[i]:.1f}" y="{y[i] + r + 19:.1f}" text-anchor="middle" paint-order="stroke" '
                   f'style="fill:var(--ink);stroke:var(--card);stroke-width:6px;stroke-linejoin:round;'
                   f'font:15px system-ui,sans-serif">{html.escape(name[i])}</text>')
    out.append("</svg>")
    return "".join(out)


def words(graph, run=None):
    nodes = [n for n in graph.get("nodes", []) if n.get("kind") != "top"]
    ids = {n["id"] for n in nodes}
    edges = [e for e in graph.get("edges", []) if e["from"] in ids and e["to"] in ids]
    name = {n["id"]: n.get("name", n["id"]) for n in nodes}
    s = (f"{count(len(nodes), 'dot', 'dots').capitalize()}, one for each function: "
         f"{series(name[n['id']] for n in nodes)}. ")
    if edges:
        s += (f"{count(len(edges), 'line', 'lines').capitalize()}, one for each call, from the function that calls to the "
              f"function called: {series(name[e['from']] + ' to ' + name[e['to']] for e in edges)}.")
    else:
        s += "No line: no function calls another."
    opened = [name[n["id"]] for n in nodes if n.get("open")]
    if opened:
        s += (f" A dashed dot calls a function by a name built while the program runs, so the reading of the code "
              f"cannot draw that line; a dashed line from it leads to a question mark: {series(opened)}.")
    if run:
        grade = {n["id"]: n.get("grade", "") for n in (run.get("ladder") or {}).get("nodes", [])}
        full = [name[n["id"]] for n in nodes if grade.get(n["id"]) == "exemplified"]
        seen = [name[n["id"]] for n in nodes if grade.get(n["id"]) == "observed"]
        none = [name[n["id"]] for n in nodes if n["id"] not in grade]
        if full:
            s += f" A filled dot was run by a tour that kept its claims: {series(full)}."
        if seen:
            s += f" A grey dot was run only by a tour that did not keep its claims: {series(seen)}."
        if none:
            s += f" An empty dot was run by no tour: {series(none)}."
    return s
