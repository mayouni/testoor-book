#!/usr/bin/env python3
"""Build the Testoor book's reader on the AYOUNI house's reader shell.

    python tools/build_book.py        # after tools/book_run.py: en/index.html, from the sources and the record of the run

Writes:
  en/index.html   the reader, one self-contained file, as the house serves every book's reader
  index.html      opens the English reader

Lineage: the Aicha book's tools/build_book.py (aicha-book c3931ab), which adapted the Zayn book's, the Softanza book's and
the Refinement book's web/build.py. Kept as the Aicha book has them: the shell and its named edits (apply_shell), the colour
sets, the font faces, the book's CSS, the type scale and its check, inline / render_table, the chapter's fixed shape and its
check, the cover that turns over, the navigation, the page stages and their banner, the standing invitation and the colophon.

What this book has in place of the Aicha book's runs, files and tokens: every block of a chapter is filled by the Testoor
book's own reading of its last run (tools/build_reader.py, `filled`), so that what a page shows under a command is what the
command printed, as the record holds it; this builder sets those blocks in the house's cells. The Aicha book's "spine" and
its names gate have no part here.

The build FAILS (exit status 1) when a chapter's blocks changed since their last run, a run did not answer as printed, a
chapter lacks one of the fixed headings, a colour sits outside the variables, or the type scale is out of order. It still
writes the page first, so the failure can be seen.
"""
import html, json, os, re, subprocess, sys
from book_common import HARO_PIN, ROOT, blocks, load_json, now, sources, stamp, structure
from build_reader import filled
import figures

ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

# The fixed headings of a chapter, in order (the book's CLAUDE.md, "The shape of a chapter"). Sections that show and run
# the program sit between "The principle of this chapter" and "What I chose not to do", titled freely.
SHAPE = ["What is usually done", "The principle of this chapter", "The choices of the design", "The tests behind this chapter", "Where the usual way is better",
         "What is built, what is designed", "Try it yourself"]

# ============================================================================ UI words
UI = {
  "en": {
    "lang": "en", "name": "Testoor", "store": "testoor", "part": "Part", "chapter": "Chapter", "preface": "Introduction",
    "spine": "Spine", "spine_title": "One of the spine chapters: they carry the whole argument and can be read alone",
    "spine_group": "Which chapters to show", "opt_all": "Every chapter", "opt_spine": "The spine: {n} chapters",
    "draft": "Draft", "review": "In review", "published": "Published",
    "draft_title": "Written, its commands run and judged by Testoor, read by fresh readers; awaiting the author's review",
    "review_title": "The author is reviewing this page; his remarks are being applied",
    "published_title": "Approved by the author: this is the book's text",
    "missing": "Missing · the source is awaited",
    "proof": "Run on {d}, in Haro's spike folder at commit {sha}: {k} of {n} commands printed what this page shows.",
    "proof_none": "This page has no command to run.",
    "proof_data": "Printed at build on {d} from the files of Aicha at commit {sha}.",
    "proof_how": "Each command on this page was given by the build to Haro or to Testoor, in a fresh copy of the working folder: Haro's spike folder at the commit named above, with this book's examples copied into it. Every line printed under a command is a line that the program printed, in that order; \u2026 stands for a part that changes from one run to the next, or that the page leaves out.",
    "stale": "This page's commands changed after their last run; what they print appears with the next run.",
    "contents": "Contents", "says_group": "How much the contents show", "says_off": "Titles", "says_on": "With summaries", "not_drafted": "in writing", "words": "words",
    "decision": "Decisions on the record", "conclusion": "Conclusion",
    "stage": {"built": "built", "designed": "designed", "next": "next"},
    "stage_legend": "Built means that it runs today. Designed means that its plan is written and the work is to come. Next is what follows.",
    "plate": "Plate", "in_words": "In words:", "run_label": "Command", "file_label": "File", "save_label": "Save",
    "file_all": "the whole file", "file_some": "lines {a} to {b}", "file_one": "line {a}",
    "kept": "Answered as printed.", "differs": "The program answered otherwise: {why}", "not_run": "This run has no record.",
    "exit": "exit {n}",
    "prev": "← Previous", "next": "Next →",
    "theme": "Light or dark",
    "zoom_label": "View the cover large", "close_label": "Close",
    "flip_label": "Turn the cover over", "side_group": "Cover",
    "side_front": "Front", "side_back": "Back",
    "home_label": "AYOUNI Press: home", "home_url": "https://mayouni.github.io/ayouni/",
    # the open book (house OPEN-BOOK.md, lines 27 and 28): the invitation and the colophon line, word for word
    "invite": "If this book is useful to your organisation, I work with organisations on its subjects: paper copies in quantity, workshops and training, talks, consulting and the building of solutions. Write to ",
    "offer_link": "How these books are offered",
    "colophon": "Copyright © 2026 Mansour Ayouni. Free to read and share under CC BY-NC-ND 4.0; code under the MIT licence.",
    "offer_url": "https://mayouni.github.io/ayouni/offer/", "licence_url": "https://mayouni.github.io/ayouni/licence/",
    "pdf_public": "../book.pdf", "pdf_local": "../print/testoor-en.pdf",
    "appendix": "Appendix", "appendices": "Appendices", "figure": "Figure",
  },
}


def title_words(st):
    """The words of the title block that the shell and the cover carry, read from src/structure.yaml."""
    ui = UI["en"]
    ui["series"] = st["series"]
    ui["cover_alt"] = f'{st["title"]}, book cover'
    ui["back_alt"] = f'{st["title"]}, back cover'
    ui["description"] = f'{st["title"]}: {st["subtitle"]}. {st["tagline"]} By {st["author"]}. {st["series"]}.'


# ============================================================================ colours: every one a variable
# The Softanza book's two sets, kept; four variables added for the plate (the cited line, the field and verb tones).
LIGHT = {
  "--ink": "#17140f", "--ink-soft": "#2a241b", "--soft": "#6b6358", "--soft-2": "#9a9078",
  "--paper": "#ffffff", "--bg": "#fbfaf6", "--rule": "#e3ddc9", "--rule-strong": "#1a1612",
  "--hover-bg": "#f3eedf", "--hover-bg-soft": "#fcfaf5", "--card-bg": "#ffffff", "--sidebar-bg": "#f5f0e2",
  "--bookmark": "#E96A1A", "--bookmark-text": "#b3480a",
  "--shadow-cover": "rgba(40, 30, 18, 0.16)", "--shadow-soft": "rgba(40, 30, 18, 0.08)",
  "--shadow-side": "rgba(0, 0, 0, 0.12)", "--scrim": "rgba(26, 22, 18, 0.45)", "--scrim-search": "rgba(26, 22, 18, 0.42)",
  "--shadow-panel": "rgba(26, 22, 18, 0.28)", "--shadow-pill": "rgba(26, 22, 18, 0.18)",
  "--mark": "rgba(233, 106, 26, 0.20)", "--mark-strong": "rgba(233, 106, 26, 0.25)",
  "--flash": "rgba(233, 106, 26, 0.22)", "--flash-0": "rgba(233, 106, 26, 0)", "--print-bg": "#ffffff",
  "--code-bg": "#211c15", "--code-rule": "#35302a", "--code-ink": "#e8e1d1", "--code-kw": "#f0914f",
  "--code-str": "#a9c795", "--code-num": "#82c0ae", "--code-com": "#8d8471", "--code-promise": "#d8c3a5",
  "--code-label": "#a39a88", "--code-field": "#82c0ae", "--code-verb": "#e8e1d1",
  "--code-cited": "rgba(233, 106, 90, 0.20)", "--code-cited-rule": "#e99484",
  "--ok": "#2f6b3f", "--ok-bg": "#e8f0e6", "--bad": "#a3392b", "--bad-bg": "#f6e5e0",
  "--neutral": "#5d564b", "--neutral-bg": "#eee9dc", "--designed": "#2f5d7c", "--designed-bg": "#e3ecf2",
  "--decision-bg": "#f3eee2", "--cover-bg": "#1a1612", "--cover-ink": "#fbfaf6", "--cover-soft": "#bdb4a2",
  "--cover-accent": "#E96A1A",
}
DARK = {
  "--ink": "#ece6da", "--ink-soft": "#cfc6b4", "--soft": "#a39a88", "--soft-2": "#7d7565",
  "--paper": "#1d1a16", "--bg": "#14120f", "--rule": "#3a342b", "--rule-strong": "#ece6da",
  "--hover-bg": "#2a251e", "--hover-bg-soft": "#221e19", "--card-bg": "#1d1a16", "--sidebar-bg": "#191612",
  "--bookmark": "#ef7a2e", "--bookmark-text": "#f4a066",
  "--shadow-cover": "rgba(0, 0, 0, 0.55)", "--shadow-soft": "rgba(0, 0, 0, 0.35)",
  "--shadow-side": "rgba(0, 0, 0, 0.5)", "--scrim": "rgba(0, 0, 0, 0.6)", "--scrim-search": "rgba(0, 0, 0, 0.58)",
  "--shadow-panel": "rgba(0, 0, 0, 0.6)", "--shadow-pill": "rgba(0, 0, 0, 0.5)",
  "--mark": "rgba(239, 122, 46, 0.28)", "--mark-strong": "rgba(239, 122, 46, 0.34)",
  "--flash": "rgba(239, 122, 46, 0.26)", "--flash-0": "rgba(239, 122, 46, 0)", "--print-bg": "#ffffff",
  "--code-bg": "#0f0d0b", "--code-rule": "#2e2923", "--code-ink": "#e8e1d1", "--code-kw": "#f0914f",
  "--code-str": "#a9c795", "--code-num": "#82c0ae", "--code-com": "#8d8471", "--code-promise": "#d8c3a5",
  "--code-label": "#8d8471", "--code-field": "#82c0ae", "--code-verb": "#e8e1d1",
  "--code-cited": "rgba(233, 148, 132, 0.18)", "--code-cited-rule": "#e99484",
  "--ok": "#8cc79a", "--ok-bg": "#1f2d22", "--bad": "#e99484", "--bad-bg": "#3a211c",
  "--neutral": "#b9b0a0", "--neutral-bg": "#2a261f", "--designed": "#8fb7d3", "--designed-bg": "#1d2a33",
  "--decision-bg": "#1f1b16", "--cover-bg": "#0f0d0b", "--cover-ink": "#f3eee3", "--cover-soft": "#a39a88",
  "--cover-accent": "#ef7a2e",
}

LIGHT.update(figures.VARS_LIGHT)   # the diagrams' colours (tools/figures.py), in both sets
DARK.update(figures.VARS_DARK)


def css_vars(d):
    return " ".join(f"{k}: {v};" for k, v in d.items())


# ============================================================================ the shell, transformed
# Each edit: (name, old, new). Applied in order; each must match exactly once in the Refine shell.
FONT_FACES = """@font-face { font-family: 'EB Garamond'; font-style: normal; font-weight: 400 800; font-display: swap;
  src: local('EB Garamond'), local('EBGaramond-Regular'), url('../assets/fonts/EBGaramond-normal.woff2') format('woff2'); }
@font-face { font-family: 'EB Garamond'; font-style: italic; font-weight: 400 800; font-display: swap;
  src: local('EB Garamond Italic'), local('EBGaramond-Italic'), url('../assets/fonts/EBGaramond-italic.woff2') format('woff2'); }
@font-face { font-family: 'Inter'; font-style: normal; font-weight: 400 800; font-display: swap;
  src: local('Inter'), local('Inter-Regular'), url('../assets/fonts/Inter-normal.woff2') format('woff2'); }
@font-face { font-family: 'Archivo Black'; font-style: normal; font-weight: 400; font-display: swap;
  src: local('Archivo Black'), local('ArchivoBlack-Regular'), url('../assets/fonts/ArchivoBlack-normal.woff2') format('woff2'); }
"""



def shell_edits(ui):
    return [
        ("html lang", '<html lang="en">', f'<html lang="{ui["lang"]}">'),
        ("title", "<title>Refinement-Oriented Programming — AYOUNI</title>", "<title>" + ui["name"] + " — AYOUNI</title>"),
        ("description",
         '<meta name="description" content="A discipline for software in the agentic era. By Mansour Ayouni. First book from the AYOUNI imprint.">',
         f'<meta name="description" content="{html.escape(ui["description"])}">\n'
         '<script>try{var t=localStorage.getItem("__STORE__-theme");if(t)document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>'),
        ("no CDN: the fonts are local files, with the same families and the same fallbacks",
         '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n',
         ""),
        ("font faces", "<style>\n:root {", "<style>\n" + FONT_FACES + ":root {"),
        ("the overview shows one view at a time: the cards, or the contents as text",
         "    chapterGrid.classList.remove('list-mode');\n",
         "    chapterGrid.classList.remove('list-mode');\n    document.body.classList.remove('vm-list');\n    vmGrid.setAttribute('aria-pressed', 'true'); vmList.setAttribute('aria-pressed', 'false');\n"),
        ("the list view is the contents",
         "    chapterGrid.classList.add('list-mode');\n",
         "    chapterGrid.classList.add('list-mode');\n    document.body.classList.add('vm-list');\n    vmList.setAttribute('aria-pressed', 'true'); vmGrid.setAttribute('aria-pressed', 'false');\n"),
        ("the default reading size is 24px: a Garamond reads small", "  --font-size: 22px;", "  --font-size: " + str(TYPE["body_px"]) + "px;"),
        ("the reading size control starts on 24px", "  let currentSizeIdx = 2;", "  let currentSizeIdx = 3;"),
        ("the reading size control scales every text of the reader, and not a chapter's paragraphs alone",
         "    root.style.setProperty('--font-size', SIZE_STEPS[currentSizeIdx] + 'px');\n",
         "    root.style.setProperty('--font-size', SIZE_STEPS[currentSizeIdx] + 'px');\n"
         "    root.style.setProperty('--type-k', (SIZE_STEPS[currentSizeIdx] / " + str(TYPE["body_px"]) + ").toFixed(4));\n"),
        ("the AYOUNI logo, once, as a symbol", "<body>", "<body>\n" + (ROOT / "reader" / "logo-sprite.html").read_text(encoding="utf-8")),
        ("the logo is the way home, at the top of every page", '<div class="hdr-section hdr-left">',
         '<div class="hdr-section hdr-left">\n    <a class="ayouni-home" href="' + ui["home_url"] + '" aria-label="' + html.escape(ui["home_label"]) + '"><svg viewBox="0 0 2095 518" aria-hidden="true" focusable="false"><use href="#ayouni-logo"/></svg></a>'),
        ("the print icon opens the book's PDF, never a page the browser generates (OPEN-BOOK, HOUSE-11)",
         "  btnPrint.addEventListener('click', () => window.print());",
         f"  btnPrint.addEventListener('click', () => {{ const served = /\\/books\\/[^/]+\\/(en|fr)\\/(index\\.html)?$/.test(location.pathname); "
         f"window.open(served ? '{ui['pdf_public']}' : '{ui['pdf_local']}', '_blank', 'noopener'); }});"),
        ("the menu keeps the current page at its top", "    // Scroll to top of content\n    window.scrollTo({ top: 0, behavior: 'instant' });", "    // Scroll to top of content\n    window.scrollTo({ top: 0, behavior: 'instant' });\n\n    // the current page is underlined in the menu and brought to its top (the menu is visible now)\n    const sbEl = document.querySelector('.chapter-sidebar');\n    const cur = sbEl && sbEl.querySelector('.sidebar-link.active');\n    if (cur) { sbEl.scrollTo({ top: Math.max(0, cur.getBoundingClientRect().top - sbEl.getBoundingClientRect().top + sbEl.scrollTop - 24), behavior: 'instant' }); }"),
        ("colours: hero shadow", "box-shadow: 0 16px 48px rgba(40, 30, 18, 0.16), 0 4px 12px rgba(40, 30, 18, 0.08);",
         "box-shadow: 0 16px 48px var(--shadow-cover), 0 4px 12px var(--shadow-soft);"),
        ("colours: card shadow", "box-shadow: 0 8px 20px rgba(40, 30, 18, 0.08);", "box-shadow: 0 8px 20px var(--shadow-soft);"),
        ("colours: sidebar shadow", "box-shadow: 4px 0 20px rgba(0,0,0,0.12);", "box-shadow: 4px 0 20px var(--shadow-side);"),
        ("colours: backdrop", "background: rgba(26, 22, 18, 0.45);", "background: var(--scrim);"),
        ("colours: search scrim", "background: rgba(26, 22, 18, 0.42);", "background: var(--scrim-search);"),
        ("colours: search panel", "box-shadow: 0 18px 50px rgba(26, 22, 18, 0.28);", "box-shadow: 0 18px 50px var(--shadow-panel);"),
        ("colours: search hover", ".search-hit:hover { background: #fcfaf5; }", ".search-hit:hover { background: var(--hover-bg-soft); }"),
        ("colours: search mark", "background: rgba(233, 106, 26, 0.20);", "background: var(--mark);"),
        ("colours: term mark", "background: rgba(233, 106, 26, 0.25);", "background: var(--mark-strong);"),
        ("colours: pill shadow", "box-shadow: 0 6px 24px rgba(26, 22, 18, 0.18);", "box-shadow: 0 6px 24px var(--shadow-pill);"),
        ("colours: flash",
         "0%   { background: rgba(233, 106, 26, 0.22); box-shadow: 0 0 0 6px rgba(233, 106, 26, 0.22); }\n  100% { background: transparent; box-shadow: 0 0 0 6px rgba(233, 106, 26, 0); }",
         "0%   { background: var(--flash); box-shadow: 0 0 0 6px var(--flash); }\n  100% { background: transparent; box-shadow: 0 0 0 6px var(--flash-0); }"),
        ("colours: print", "body { background: white; font-size: 11pt; }", "body { background: var(--print-bg); font-size: 11pt; }"),
        ("breadcrumb: the book's name", '<a href="#" class="bc-book" id="bcBook">Refinement-Oriented Programming</a>',
         '<a href="#" class="bc-book" id="bcBook">' + ui["name"] + '</a>'),
        ("header: theme",
         '  <div class="hdr-section hdr-right">\n',
         '  <div class="hdr-section hdr-right">\n'
         f'    <button class="circle-btn" id="btnTheme" aria-label="{ui["theme"]}" title="{ui["theme"]}">'
         '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>\n'),
        ("script: theme, spine, summaries",
         "  // Initial route\n  handleHash();",
         "  // THEME (book): light and dark as first-class themes; the reader's choice is kept\n"
         "  const btnTheme = document.getElementById('btnTheme');\n"
         "  function currentTheme() {\n"
         "    const t = root.getAttribute('data-theme');\n"
         "    if (t) return t;\n"
         "    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';\n"
         "  }\n"
         "  btnTheme.addEventListener('click', () => {\n"
         "    const next = currentTheme() === 'dark' ? 'light' : 'dark';\n"
         "    root.setAttribute('data-theme', next);\n"
         "    try { localStorage.setItem('__STORE__-theme', next); } catch (e) {}\n"
         "  });\n"
         "  // SPINE (book): the chapters that carry the argument alone\n"
         "  const spineOpts = Array.from(document.querySelectorAll('.spine-opt'));\n"
         "  function applySpine(on) {\n"
         "    document.body.classList.toggle('spine-only', on);\n"
         "    spineOpts.forEach(b => b.setAttribute('aria-pressed', (b.dataset.spine === '1') === on ? 'true' : 'false'));\n"
         "    try { localStorage.setItem('__STORE__-spine', on ? '1' : '0'); } catch (e) {}\n"
         "  }\n"
         "  spineOpts.forEach(b => b.addEventListener('click', () => applySpine(b.dataset.spine === '1')));\n"
         "  try { if (localStorage.getItem('__STORE__-spine') === '1') applySpine(true); } catch (e) {}\n"
         "  // SUMMARIES (book): the contents show titles; the reader's choice to see what each part and chapter says is kept\n"
         "  const saysOpts = Array.from(document.querySelectorAll('.says-opt'));\n"
         "  function applySays(on) {\n"
         "    document.body.classList.toggle('with-says', on);\n"
         "    saysOpts.forEach(b => b.setAttribute('aria-pressed', (b.dataset.says === '1') === on ? 'true' : 'false'));\n"
         "    try { localStorage.setItem('__STORE__-says', on ? '1' : '0'); } catch (e) {}\n"
         "  }\n"
         "  saysOpts.forEach(b => b.addEventListener('click', () => applySays(b.dataset.says === '1')));\n"
         "  try { if (localStorage.getItem('__STORE__-says') === '1') applySays(true); } catch (e) {}\n\n"
         "  // Initial route\n  handleHash();"),
    ]


def apply_shell(ui):
    shell = (ROOT / "reader" / "shell.refine.html").read_text(encoding="utf-8").replace("\r", "")
    for name, old, new in shell_edits(ui):
        new = new.replace("__STORE__", ui["store"])      # each book keeps its own reader's choices
        n = shell.count(old)
        if n != 1:
            raise SystemExit(f"shell edit '{name}' matched {n} times; the Refine shell changed, re-read it")
        shell = shell.replace(old, new)
    # the theme variables: the Refine :root block is replaced by the book's light set, then dark is added
    root_block = re.search(r":root \{\n(.*?)\n\}", shell, re.S)
    fonts_and_sizes = "\n".join(l for l in root_block.group(1).split("\n") if not re.search(r"#[0-9a-fA-F]{3,6}", l))
    themed = (":root {\n" + fonts_and_sizes + "\n  " + css_vars(LIGHT) + "\n}\n"
              ":root[data-theme=\"dark\"] { " + css_vars(DARK) + " color-scheme: dark; }\n"
              "@media (prefers-color-scheme: dark) { :root:not([data-theme=\"light\"]) { " + css_vars(DARK) + " color-scheme: dark; } }\n"
              "@media print { :root, :root[data-theme=\"dark\"], :root:not([data-theme=\"light\"]) { " + css_vars(LIGHT) + " } }")
    shell = shell[:root_block.start()] + themed + shell[root_block.end():]
    shell = shell.replace("</style>", BOOK_CSS + figures.CSS + type_css() + "\n</style>", 1)
    OV = "<!-- ============ OVERVIEW VIEW ============ -->"
    # the reader's own script is the first <script> after the overview marker (the theme script in the head comes before it)
    return shell[:shell.index(OV)], shell[shell.index("<script>", shell.index(OV)):]


def check_colours(page):
    """Every colour behind a variable: no literal colour outside the variable sets (the mask's #000 is an alpha mask)."""
    css = "\n".join(re.findall(r"<style>(.*?)</style>", page, re.S))
    css = re.sub(r":root[^{]*\{[^}]*\}", "", css)
    css = re.sub(r"@media \((?:prefers-color-scheme|print)[^{]*\{\s*:root[^{]*\{[^}]*\}\s*\}", "", css)
    css = css.replace("#000 70%", "")
    return sorted(set(re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|\bwhite\b(?!-space)", css)))


# ============================================================================ the book's own CSS
def groups(text, parts):
    """A title made of groups of sense (src/structure.yaml, subtitle_sense), each in a span that stays whole on its line where it
    fits: the title is on one line where the window has room, and it breaks between two groups, never inside one."""
    if not parts:
        return html.escape(text)
    if " ".join(parts) != text:
        raise SystemExit("structure.yaml: the groups of subtitle_sense, joined by a space, are not the subtitle")
    return " ".join(f"<span>{html.escape(s)}</span>" for s in parts)


def sentences(text):
    """A title of several sentences, each in a span that stays whole on its line (the Zayn design system's rule B: a line of
    a title never holds the end of one sentence and the start of the next)."""
    parts = re.findall(r"[^.!?]+[.!?]+|[^.!?]+$", text)
    return " ".join(f"<span>{html.escape(s.strip())}</span>" for s in parts if s.strip())


BOOK_CSS = """
/* ---- from the Refine build's additions (web/build.py EXTRA_CSS), through the Softanza book, colours as variables ---- */
.ch-lede{font-style:italic;color:var(--soft);font-size:1.04em;line-height:1.55;margin:0 0 1.7em;padding-bottom:1.1em;border-bottom:1px solid var(--rule);}
h4.subsubsection-h{font-family:var(--sans);font-weight:700;font-size:0.76em;letter-spacing:0.05em;text-transform:uppercase;color:var(--ink-soft);margin:2em 0 0.5em;line-height:1.4;}
.chapter-page ul,.chapter-page ol{margin:1.1em 0 1.1em 1.3em;padding:0;}
.chapter-page li{margin:0.4em 0;line-height:1.6;}
blockquote{margin:1.5em 0;padding:0.3em 0 0.3em 1.3em;border-left:3px solid var(--rule-strong);color:var(--ink-soft);font-style:italic;}
.book-table{width:100%;border-collapse:collapse;font-family:var(--sans);font-size:0.74em;line-height:1.45;margin:1.7em 0;}
.book-table th,.book-table td{border:1px solid var(--rule);padding:7px 10px;text-align:left;vertical-align:top;}
.book-table th{background:var(--sidebar-bg);font-weight:700;color:var(--ink);}
pre{background:var(--code-bg);border:1px solid var(--code-rule);border-radius:10px;padding:1.1em 1.3em;overflow-x:visible;margin:1.5em 0;font-size:0.7em;line-height:1.65;}
.chapter-page pre code{font-family:ui-monospace,'Cascadia Code','SF Mono',Consolas,Menlo,monospace;font-size:1em;white-space:pre-wrap;overflow-wrap:anywhere;word-break:normal;color:var(--code-ink);background:none;padding:0;border-radius:0;font-variant-ligatures:none;font-feature-settings:"liga" 0,"calt" 0;}
pre .c-kw{color:var(--code-kw);font-weight:600;}
pre .c-string{color:var(--code-str);}
pre .c-number{color:var(--code-num);}
pre .c-comment{color:var(--code-com);font-style:italic;}
pre .c-promise{color:var(--code-promise);}
pre .c-field{color:var(--code-field);}
pre .c-verb{color:var(--code-verb);font-weight:600;}
.chapter-page code{font-family:var(--sans);font-size:0.82em;background:var(--sidebar-bg);padding:0.05em 0.35em;border-radius:4px;font-variant-ligatures:none;font-feature-settings:"liga" 0,"calt" 0;}

/* ---- the Softanza book's additions, kept ---- */
.chapter-page p.proof,.chapter-page p.proof-engine,.chapter-page .code-cell p,.chapter-page .court p,.chapter-page .plate p,.chapter-page .law-card p{text-indent:0;text-align:left;hyphens:none;-webkit-hyphens:none;font-feature-settings:normal;}
.status-banner{display:inline-block;font-family:var(--sans);font-weight:700;letter-spacing:2px;text-transform:uppercase;padding:5px 10px;border-radius:4px;margin:0 0 14px;border:1px solid var(--rule);color:var(--soft);background:var(--sidebar-bg);}
.status-banner.st-draft{border-color:var(--bookmark);color:var(--bookmark-text);background:transparent;}
.status-banner.st-review{border-color:var(--designed);color:var(--designed);background:var(--designed-bg);}
.status-banner.st-published{border-color:var(--ok);color:var(--ok);background:var(--ok-bg);}
.status-banner.st-missing{border-color:var(--bad);color:var(--bad);background:transparent;}
.spine-badge{display:inline-block;font-family:var(--sans);font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--paper);background:var(--ink);border-radius:3px;padding:2px 7px;margin-left:10px;vertical-align:2px;}

.proof{font-family:var(--sans);line-height:1.55;color:var(--soft);margin:0 0 6px;}
.proof strong{color:var(--ink);font-weight:600;}
.proof.fails strong{color:var(--bad);}
.proof-engine{font-family:var(--sans);line-height:1.5;color:var(--soft);margin:0 0 8px;font-variant-ligatures:none;font-feature-settings:"liga" 0,"calt" 0;}

.code-cell{margin:1.6em 0;}
.code-cell pre{margin:0;border-radius:10px 10px 0 0;}
.code-cell .cell-label{font-family:var(--sans);font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--code-label);background:var(--code-bg);border:1px solid var(--code-rule);border-bottom:none;border-radius:10px 10px 0 0;padding:8px 1.3em 0;}
.code-cell .cell-label .cl-file{letter-spacing:0;text-transform:none;font-weight:500;margin-left:10px;}
.code-cell .cell-label + pre{border-top:none;border-radius:0;padding-top:0.5em;}
.code-cell .ran{font-family:var(--sans);line-height:1.5;margin:0;padding:8px 14px;border:1px solid var(--rule);border-top:none;background:var(--neutral-bg);color:var(--neutral);}
.code-cell .ran::before{font-weight:700;margin-right:7px;}
.code-cell .ran.nv-kept{background:var(--ok-bg);color:var(--ok);}
.code-cell .ran.nv-kept::before{content:"\\2713";}
.code-cell .ran.nv-differs,.code-cell .ran.nv-not-run,.code-cell .ran.nv-unpromised{background:var(--bad-bg);color:var(--bad);}
.code-cell .ran.nv-differs::before,.code-cell .ran.nv-not-run::before,.code-cell .ran.nv-unpromised::before{content:"\\2717";}
.code-cell .ran.nv-exercise{border-radius:0 0 10px 10px;}
.code-cell .ran.nv-exercise::before{content:"\\270E";}
.code-cell .ran .exit{float:right;font-weight:600;}
.code-cell .ran-out{border-radius:0;margin:0;border-top:none;}
.shell-cell pre.ran-out.shell{white-space:pre-wrap;overflow-wrap:anywhere;}
.shell-cell .sh-cmd{font-weight:600;}
.code-cell.aux-cell{margin-top:10px;}
.code-cell.aux-cell pre{border-radius:0 0 10px 10px;}
.code-cell.run-cell .ran{border-radius:0 0 10px 10px;}
.plate .code-cell + .code-cell{margin-top:10px;}
.code-cell .ran-out:last-child{border-radius:0 0 10px 10px;}
.code-cell .ran-sub{font-family:var(--sans);margin:0;padding:7px 14px;border:1px solid var(--rule);border-top:none;background:var(--sidebar-bg);color:var(--ink-soft);}

.stage-list{list-style:none;margin:0 0 1.2em !important;padding:0;}
.stage-list li{display:flex;gap:12px;align-items:baseline;margin:0.45em 0;}
.stage{display:inline-block;flex:0 0 auto;font-family:var(--sans);font-weight:700;letter-spacing:1.5px;text-transform:uppercase;padding:3px 8px;border-radius:3px;border:1px solid currentColor;min-width:86px;text-align:center;}
.stage.s-built{color:var(--ok);background:var(--ok-bg);}
.stage.s-designed{color:var(--designed);background:var(--designed-bg);}
.stage.s-next{color:var(--neutral);background:var(--neutral-bg);}

.decision{background:var(--decision-bg);border-left:4px solid var(--ink);border-radius:0 6px 6px 0;padding:6px 26px 22px;margin:44px -26px 36px -30px;}
.decision > .subsection-h{margin-top:26px;}
.decision-tag{font-family:var(--sans);font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:var(--bookmark-text);margin-top:18px;}

.court{border:1px solid var(--rule);border-radius:6px;padding:14px 18px;margin:1.4em 0;background:var(--card-bg);font-family:var(--sans);}
.chapter-page .court p.court-head{line-height:1.5;color:var(--soft);margin:0 0 10px;font-family:var(--sans);}
.court ul{list-style:none;margin:0 !important;padding:0;}
.court li{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;padding:7px 0;border-top:1px dotted var(--rule);margin:0 !important;line-height:1.45;}
.court li:first-child{border-top:none;}
.court .g-name code{font-family:ui-monospace,'Cascadia Code',Consolas,monospace;background:none;padding:0;color:var(--ink);}
.court .g-name a{border-bottom:1px solid var(--rule);}
.court .g-name a:hover{border-bottom-color:var(--ink);}
.court .g-count{font-weight:700;color:var(--ink);}
.court .g-path{color:var(--soft);}
.court .g-what{flex-basis:100%;color:var(--ink);}
.code-cell details.cover{border-top:1px dashed var(--rule);}
.code-cell details.cover > summary{cursor:pointer;padding:10px 16px;font-family:var(--sans);font-weight:600;color:var(--ink);list-style-position:inside;}
.code-cell details.cover[open] > summary{border-bottom:1px dotted var(--rule);}
.chapter-page .court p.court-codes{margin:16px 0 6px;padding-top:10px;border-top:1px solid var(--rule);}
.court .g-ok{color:var(--ok);font-weight:600;}
.court .g-missing{color:var(--bad);font-weight:600;}

.author-q{font-family:var(--sans);font-size:0.72em;font-weight:600;color:var(--bookmark-text);border:1px dashed var(--bookmark);border-radius:4px;padding:1px 6px;}

/* ---- this book's additions: the plate, the sentence in words, the sketch, the cards of the law ---- */
.plate{border:1px solid var(--rule);border-radius:12px;margin:2.2em -14px;padding:16px 14px 14px;background:var(--card-bg);}
.plate-h{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;font-family:var(--sans);margin:0 4px 12px;}
.plate-n{font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--bookmark-text);}
.plate-h{font-style:normal;}
.book-table td.one{white-space:nowrap;}
.book-table a{color:var(--bookmark-text);text-decoration:underline;text-underline-offset:2px;}
.book-figure{margin:2.2em -14px;}
.book-figure img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:12px;background:var(--card-bg);}
.book-figure figcaption{font-family:var(--sans);font-size:0.8em;line-height:1.5;color:var(--ink);margin:12px 4px 0;font-style:normal;text-align:left;}
.book-figure .plate-n{margin-right:8px;}
.plate-t{font-weight:600;color:var(--ink);line-height:1.3;}
.plate .code-cell{margin:0;}
.plate .code-cell + .sketch{margin-top:14px;}
pre.numbered code{counter-reset:ln;display:block;}
pre.numbered .cl{display:block;counter-increment:ln;padding-left:3.1em;text-indent:-3.1em;border-left:3px solid transparent;margin:0 -1.3em;padding-right:1.3em;}
pre.numbered .cl::before{content:counter(ln);display:inline-block;width:2.2em;margin-right:0.9em;text-align:right;color:var(--code-com);text-indent:0;}
pre.numbered .cl.cited{background:var(--code-cited);border-left-color:var(--code-cited-rule);}
.chapter-page .code-cell p.in-words{font-family:var(--serif);line-height:1.5;margin:0;padding:11px 16px 12px;border:1px solid var(--rule);border-top:none;background:var(--paper);color:var(--ink);}
.in-words .iw-label{display:block;font-family:var(--sans);font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--soft);margin-bottom:2px;}
.sketch{border:1px solid var(--rule-strong);border-radius:10px;padding:12px 16px 14px;background:var(--paper);font-family:var(--sans);}
.sketch .sk-label{font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--soft);margin-bottom:8px;}
.sketch .sk-title{font-weight:700;color:var(--ink);margin-bottom:4px;}
.chapter-page .sketch p.sk-say{font-family:var(--sans);line-height:1.45;margin:2px 0;color:var(--ink);}
.sketch .sk-controls{display:flex;flex-wrap:wrap;gap:10px 12px;align-items:center;margin-top:12px;}
.sketch .sk-ctl{display:inline-flex;align-items:baseline;gap:8px;border:1.5px solid var(--ink);border-radius:7px;padding:5px 13px;font-weight:600;color:var(--ink);line-height:1.3;}
.sketch .sk-ctl.sk-missing{border-style:dashed;border-color:var(--bad);color:var(--bad);}
.sketch .sk-ctl.sk-restored{border-color:var(--ok);color:var(--ok);}
.sketch .sk-rule{font-weight:500;}
.chapter-page .sketch p.sk-caption{font-family:var(--sans);line-height:1.45;margin:12px 0 0;color:var(--ink-soft);}
.book-table.families td:first-child{white-space:nowrap;}
.book-table.diag td:first-child{white-space:normal;word-break:normal;overflow-wrap:normal;}
.book-table td code{overflow-wrap:break-word;}
.book-table.grid td:not(:first-child),.book-table.grid th:not(:first-child){text-align:center;}
@media (max-width:640px){.book-table th,.book-table td{padding:6px 7px;}.book-table td,.book-table td code{overflow-wrap:anywhere;}.book-table th{overflow-wrap:normal;word-break:normal;hyphens:manual;}.book-table.families td:first-child{white-space:normal;}}
.book-table.sources td{word-break:break-word;}
.book-table.families code{background:none;padding:0;font-family:ui-monospace,'Cascadia Code',Consolas,monospace;font-size:0.92em;}
.chapter-page p.table-src{font-family:var(--sans);color:var(--soft);margin:-1.1em 0 1.6em;text-indent:0;text-align:left;}
.book-table .set-why{display:block;color:var(--soft);margin-top:2px;}
.book-table td code.nb{white-space:nowrap;overflow-wrap:normal;}
.check-list{list-style:none;padding:0;margin:1.4em 0;font-family:var(--sans);font-size:0.8em;line-height:1.5;}
.check-list li{border-top:1px solid var(--rule);padding:0.6em 0;}
.check-list li p{margin:0.2em 0;}
.check-list code{overflow-wrap:anywhere;}
.law-card{border:1px solid var(--rule);border-left:4px solid var(--ink);border-radius:0 8px 8px 0;margin:1.6em 0;padding:12px 18px 12px;background:var(--card-bg);font-family:var(--sans);}
.law-card .lc-head{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline;margin-bottom:6px;}
.law-card .lc-num{font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--bookmark-text);}
.law-card .lc-title{font-weight:700;color:var(--ink);}
.law-card dl{margin:0;display:grid;grid-template-columns:max-content 1fr;gap:3px 14px;line-height:1.45;}
.law-card dt{font-weight:600;color:var(--soft);}
.law-card dd{margin:0;color:var(--ink);}
.law-card dd code{background:none;padding:0;font-family:ui-monospace,'Cascadia Code',Consolas,monospace;font-size:0.92em;}
.chapter-page .law-card p.lc-quote{font-family:var(--serif);font-style:italic;line-height:1.5;margin:2px 0 4px;color:var(--ink);}
.chapter-page .law-card p.lc-src{margin:8px 0 0;color:var(--soft);line-height:1.4;}

/* navigation: parts, the spine, the chapters in writing */
.sb-part{font-family:var(--sans);font-weight:700;text-transform:uppercase;color:var(--ink);}
.sidebar-link .sl-spine{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--ink);margin-right:8px;vertical-align:2px;}
.sidebar-link:not(.is-spine) .sl-spine{background:transparent;border:1px solid var(--soft-2);}
.sidebar-link.active .sl-text{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px;}
.sidebar-link.is-absent{color:var(--soft-2);cursor:default;}
.hero-cover{flex-direction:column;align-items:center;}
.cover-wrap{position:relative;display:block;width:100%;line-height:0;}
@media (max-width: 900px){.cover-wrap{max-width:280px;margin:0 auto;}}
.cover-flip{perspective:2200px;cursor:pointer;border-radius:2px;}
.cover-flip:focus-visible{outline:3px solid var(--ink);outline-offset:6px;}
.cover-inner{position:relative;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.3,.7,.2,1);}
.cover-flip.is-back .cover-inner{transform:rotateY(180deg);}
.cover-face{backface-visibility:hidden;-webkit-backface-visibility:hidden;}
.cover-face.cover-back{position:absolute;top:0;left:0;width:100%;height:100%;transform:rotateY(180deg);}
@media (prefers-reduced-motion: reduce){.cover-inner{transition:none;}}
.cover-zoom{position:absolute;right:14px;bottom:14px;width:46px;height:46px;border-radius:50%;border:1px solid var(--rule-strong);background:var(--paper);color:var(--ink);display:flex;align-items:center;justify-content:center;cursor:zoom-in;padding:0;box-shadow:0 2px 10px var(--shadow-soft);}
.cover-zoom svg{width:22px;height:22px;}
.cover-zoom:hover{background:var(--ink);color:var(--paper);}
.cover-lightbox{position:fixed;top:0;right:0;bottom:0;left:0;z-index:1000;background:var(--scrim);display:flex;flex-direction:column;gap:16px;align-items:center;justify-content:center;padding:24px;cursor:zoom-out;}
.cover-lightbox[hidden]{display:none;}
.cover-lightbox img{cursor:pointer;max-width:calc(100vw - 48px);max-height:calc(100vh - 112px);width:auto;height:auto;background:var(--paper);box-shadow:0 8px 40px var(--shadow-cover);}
.cover-close{position:absolute;top:14px;right:18px;width:46px;height:46px;border-radius:50%;border:1px solid var(--rule-strong);background:var(--paper);color:var(--ink);font-size:28px;line-height:1;cursor:pointer;padding:0;}
.the-invite{margin:3.2em 0 1em;padding:1.6em 0 0;border-top:1px solid var(--rule);}
.the-invite p{text-indent:0;text-align:left;hyphens:none;}
.the-invite .invite-line{font-style:italic;}
.the-invite a{border-bottom:1px solid var(--rule-strong);}
.the-invite .invite-more,.the-invite .colophon-line{font-family:var(--sans);color:var(--soft);line-height:1.5;}
.sidebar-link.is-absent .sl-text{font-style:italic;}
.sidebar-link.is-absent:hover .sl-text{font-weight:400;}
.spine-switch,.cover-sides,.says-switch{display:inline-flex;border:1px solid var(--rule-strong);border-radius:20px;overflow:hidden;margin:0 0 8px;}
.spine-opt,.cover-side,.says-opt{font-family:var(--sans);font-size:15px;font-weight:600;border:0;background:var(--paper);color:var(--ink);padding:9px 16px;cursor:pointer;line-height:1.2;}
.spine-opt + .spine-opt,.cover-side + .cover-side,.says-opt + .says-opt{border-left:1px solid var(--rule-strong);}
.spine-opt:hover,.cover-side:hover,.says-opt:hover{background:var(--hover-bg);}
.spine-opt[aria-pressed="true"],.cover-side[aria-pressed="true"],.says-opt[aria-pressed="true"]{background:var(--ink);color:var(--paper);cursor:default;}
.cover-sides{margin:18px auto 0;}
.lb-sides{margin:0;box-shadow:0 2px 10px var(--shadow-soft);}
body.spine-only .sidebar-link:not(.is-spine),body.spine-only .chapter-card:not(.is-spine),body.spine-only .ce-row:not(.is-spine){display:none;}
.chapter-card.is-spine .card-bookmark{background:var(--ink);}

.hero-series{font-family:var(--sans);color:var(--soft);letter-spacing:1.5px;text-transform:uppercase;margin:-14px 0 26px;}
.hero-tagline{font-family:var(--serif);color:var(--ink-soft);margin:-8px 0 22px;line-height:1.45;}

.overview-contents{max-width:760px;margin:72px auto 0;}
body:not(.vm-list) .overview-contents{display:none;}
body.vm-list .chapter-grid{display:none;}
body.vm-list .overview-contents{margin-top:24px;}
.overview-contents h2{font-family:var(--sans);font-weight:800;letter-spacing:-0.3px;margin-bottom:6px;color:var(--ink);}
/* the contents show titles, as the Softanza book's do; the reader may ask for the sentences of the parts and chapters too (READER-02) */
.contents-head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 24px;margin-bottom:6px;}
.contents-head h2,.contents-head .says-switch{margin:0;}
body:not(.with-says) .contents-listing .ce-says,body:not(.with-says) .contents-listing .ce-say{display:none;}
body.with-says .contents-listing .ce-row{border-bottom:0;}
.contents-listing .ce-row.is-absent .ce-title{color:var(--soft-2);}
.contents-listing .ce-says{font-family:var(--serif);font-style:italic;line-height:1.45;color:var(--ink);margin:0 0 14px;max-width:44em;}
.contents-listing .ce-say{font-family:var(--serif);line-height:1.45;color:var(--ink);margin:-4px 0 10px 46px;max-width:40em;}
body.spine-only .ce-say:not(.is-spine){display:none;}
.contents-listing .ce-row a.ce-title:hover{text-decoration:underline;}
.contents-listing a.ce-part{display:block;color:var(--ink);text-decoration:none;}
.contents-listing a.ce-part:hover{text-decoration:underline;}
.contents-listing .ce-part.ce-intro{margin-top:22px;}
.contents-listing .ce-spine{font-family:var(--sans);font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--paper);background:var(--ink);border-radius:3px;padding:1px 6px;margin-left:8px;}

/* The last line (the Zayn design system's rule B and its check K11 BALANCE; the author, 30 November 2026, on a subtitle
   that ended on the word "agents" alone). Balance is on for every block of text, by default, as on Zayn's own pages: the
   page's text never ends on a short line, a title is balanced, and each sentence of a title of several sentences stays
   whole. tools/balance_measure.mjs reads every page at six widths after a build. */
body{text-wrap:pretty;}
h1,h2,h3,h4,.hero-subtitle,.hero-tagline,.hero-series,.hero-author,.ch-eyebrow,.ce-part,.ce-title,.ce-says,.ce-say,.plate-h,th,td,.sl-text,.decision-tag,.ch-nav-btn{text-wrap:balance;}
.hero-tagline span,.hero-subtitle span{display:inline-block;}
.nb{white-space:nowrap;}
/* the titles the shell sets in fixed pixels follow the reading-size buttons too */
.hero-title{font-size:calc(52px * var(--type-k, 1));}
.ch-title{font-size:calc(44px * var(--type-k, 1));}
.ch-epigraph{font-size:calc(20px * var(--type-k, 1));}
@media (max-width: 900px){.hero-title{font-size:calc(40px * var(--type-k, 1));}}
@media (max-width: 600px){.ch-title,.hero-title{font-size:calc(34px * var(--type-k, 1));}.ch-epigraph{font-size:calc(17px * var(--type-k, 1));}}
.stage-legend{font-family:var(--sans);color:var(--soft);font-size:0.78em;line-height:1.5;margin:0 0 10px;text-indent:0;}

@media (max-width: 600px) {
  .decision{margin-left:-16px;margin-right:-16px;padding:4px 16px 18px;}
  .plate{margin-left:-10px;margin-right:-10px;padding:12px 8px 10px;}
}
@media print {
  .plate, .court, .decision, .law-card { break-inside: avoid; }
  .spine-switch, .cover-sides, .cover-zoom, #btnTheme { display: none !important; }
  body.spine-only .sidebar-link, body.spine-only .chapter-card, body.spine-only .ce-row { display: initial; }
}
"""


# ============================================================================ the type scale
# One scale, and a check (the author's rule, repeated: the size of a text follows its level. A part is above a chapter,
# a chapter above a section, a section above the body text it heads; a label is never smaller than 14px). The Softanza
# book's scale, kept; the plate, the sketch and the cards of the law take their sizes here and nowhere else.
TYPE = {
    # the reader's navigation, in px
    "sidebar_book": 24, "sidebar_part": 20, "sidebar_link": 18.5,
    "contents_h2": 36, "contents_part": 27, "contents_row": 22, "contents_says": 21, "contents_say": 19, "contents_num": 16, "contents_pg": 15, "contents_badge": 14,
    "card_title": 21, "card_words": 15,
    # inside a chapter page, in em of the reading size (so it follows the font control)
    "section_h3": 1.3, "subsection_h4": 1.12, "body": 1.0, "stage_li": 0.92, "in_words": 0.92,
    # labels and notes, in px
    "body_px": 24, "card_preview": 18, "hero_subtitle": 24, "hero_tagline": 22, "hero_author": 20, "hero_label": 14, "micro": 14,
    "eyebrow": 14, "decision_tag": 14, "proof": 15, "proof_engine": 14.5, "ran": 15, "banner": 14, "court_li": 15, "court_head": 14, "court_path": 14,
    "invite_note": 14.5, "plate_title": 18, "plate_label": 14, "sketch": 16, "sketch_note": 14.5, "law_card": 15.5, "law_card_label": 14,
}


def check_type_scale():
    T, bad = TYPE, []
    def above(hi, lo):
        if not T[hi] > T[lo]:
            bad.append(f"the type scale: {hi} ({T[hi]}) must be larger than {lo} ({T[lo]})")
    above("sidebar_book", "sidebar_part"); above("sidebar_part", "sidebar_link")
    above("contents_h2", "contents_part"); above("contents_part", "contents_row"); above("contents_row", "contents_num")
    above("contents_part", "contents_says"); above("contents_row", "contents_say"); above("contents_say", "contents_num")
    above("section_h3", "subsection_h4"); above("subsection_h4", "body")
    above("plate_title", "plate_label"); above("plate_title", "sketch"); above("sketch", "sketch_note")
    above("law_card", "law_card_label")
    for k in ("sidebar_link", "contents_num", "contents_pg", "contents_badge", "card_words", "eyebrow", "decision_tag", "proof", "proof_engine", "ran", "banner",
              "court_li", "court_head", "court_path", "invite_note", "micro", "hero_label", "plate_label", "sketch_note", "law_card_label"):
        if T[k] < 14:
            bad.append(f"the type scale: {k} ({T[k]}px) is below the 14px floor for any label or note")
    if T["body_px"] < 20:
        bad.append(f"the type scale: the default reading size ({T['body_px']}px) is below 20px")
    for k in ("card_preview", "hero_subtitle", "hero_tagline", "hero_author"):
        if T[k] < 18:
            bad.append(f"the type scale: {k} ({T[k]}px) is below 18px")
    r, g, b = (int(LIGHT["--ink"][i:i + 2], 16) for i in (1, 3, 5))
    if 0.299 * r + 0.587 * g + 0.114 * b > 0.299 * 0x17 + 0.587 * 0x14 + 0.114 * 0x0f + 0.5:
        bad.append("the type scale: the body ink is lighter than #17140f")
    for k in ("stage_li", "in_words"):
        if T[k] < 0.85:
            bad.append(f"the type scale: {k} is below 0.85 of the body text")
    return bad


def type_css():
    """The type scale as a stylesheet. Each size is the scale's own at the default reading size, multiplied by --type-k, the
    number the reading-size buttons set: every text of the reader grows and shrinks with them."""
    return re.sub(r"font-size:([0-9.]+)px", r"font-size:calc(\1px * var(--type-k, 1))", type_css_px())


def type_css_px():
    T = TYPE
    return (
        "\n/* ---- the type scale (TYPE in build_book.py): generated, checked at build ---- */\n"
        f".sidebar-book-title{{font-size:{T['sidebar_book']}px;margin-bottom:22px;}}\n"
        f".sb-part{{font-size:{T['sidebar_part']}px;letter-spacing:0;font-weight:600;text-transform:none;margin:30px 0 6px;line-height:1.3;}}\n"
        f".sidebar-link,.sidebar-link.is-absent{{font-size:{T['sidebar_link']}px;line-height:1.32;padding:11px 0;}}\n"
        ".sidebar-link .sl-spine{width:9px;height:9px;margin-right:10px;vertical-align:1px;}\n"
        f".contents-listing .ce-part{{font-size:{T['contents_part']}px;font-weight:600;text-transform:none;letter-spacing:0;line-height:1.25;margin:44px 0 12px;}}\n"
        f".contents-listing .ce-row{{font-size:{T['contents_row']}px;padding:11px 0;}}\n"
        f".contents-listing .ce-says{{font-size:{T['contents_says']}px;}}\n"
        f".contents-listing .ce-say{{font-size:{T['contents_say']}px;}}\n"
        f".contents-listing .ce-num{{font-size:{T['contents_num']}px;width:46px;}}\n"
        f".contents-listing .ce-pg{{font-size:{T['contents_pg']}px;}}\n"
        f".contents-listing .ce-spine{{font-size:{T['contents_badge']}px;}}\n"
        f".overview-contents h2{{font-size:{T['contents_h2']}px;}}\n"
        f".chapter-card .card-title{{font-size:{T['card_title']}px;}}\n"
        f".chapter-card .card-words{{font-size:{T['card_words']}px;}}\n"
        f".chapter-page .subsection-h{{font-size:{T['section_h3']}em;font-weight:600;text-transform:none;letter-spacing:0;line-height:1.3;}}\n"
        f".chapter-page h4.subsubsection-h{{font-size:{T['subsection_h4']}em;font-weight:600;text-transform:none;letter-spacing:0;}}\n"
        f".chapter-page .ch-eyebrow{{font-size:{T['eyebrow']}px;}}\n"
        f".decision-tag{{font-size:{T['decision_tag']}px;}}\n"
        f".chapter-page p.proof{{font-size:{T['proof']}px;}}\n"
        f".chapter-page p.proof-engine{{font-size:{T['proof_engine']}px;}}\n"
        f".chapter-page .code-cell p.ran,.chapter-page .code-cell p.ran-sub{{font-size:{T['ran']}px;line-height:1.5;}}\n"
        f".status-banner{{font-size:{T['banner']}px;}}\n"
        f".stage-list li{{font-size:{T['stage_li']}em;}}\n"
        f".court li{{font-size:{T['court_li']}px;}}\n"
        f".chapter-page .court p.court-head{{font-size:{T['court_head']}px;}}\n"
        f".court .g-path{{font-size:{T['court_path']}px;}}\n"
        f".the-invite .invite-more,.the-invite .colophon-line{{font-size:{T['invite_note']}px;}}\n"
        f".card-preview{{font-size:{T['card_preview']}px;line-height:1.55;color:var(--ink);max-height:340px;}}\n"
        f".hero-subtitle{{font-size:{T['hero_subtitle']}px;color:var(--ink);}}\n"
        f".hero-tagline{{font-size:{T['hero_tagline']}px;color:var(--ink);}}\n"
        f".hero-author{{font-size:{T['hero_author']}px;}}\n"
        f".hero-series,.search-clear-hl{{font-size:{T['hero_label']}px;}}\n"
        f".spine-badge,.code-cell .cell-label,.stage,.aside-h,.cnb-dir,.court .g-name code{{font-size:{T['micro']}px;}}\n"
        f".plate-t{{font-size:{T['plate_title']}px;}}\n"
        f".plate-n,.in-words .iw-label,.sketch .sk-label,.sketch .sk-rule{{font-size:{T['plate_label']}px;}}\n"
        f".chapter-page .code-cell p.in-words,.chapter-page .law-card p.lc-quote{{font-size:{T['in_words']}em;}}\n"
        f".sketch .sk-title,.chapter-page .sketch p.sk-say,.sketch .sk-ctl{{font-size:{T['sketch']}px;}}\n"
        f".chapter-page .sketch p.sk-caption{{font-size:{T['sketch_note']}px;}}\n"
        f".law-card .lc-title,.law-card dd{{font-size:{T['law_card']}px;}}\n"
        f".law-card .lc-num,.law-card dt,.chapter-page .law-card p.lc-src,.chapter-page p.table-src{{font-size:{T['law_card_label']}px;}}\n"
        ".ayouni-home{display:inline-flex;align-items:center;}\n"
        ".top-header .ayouni-home{height:38px;margin-right:6px;}\n"
        ".top-header .ayouni-home svg{height:22px;width:auto;aspect-ratio:2095/518;}\n"
        "@media (max-width: 900px){.top-header .ayouni-home svg{height:16px;}}\n"
        "@media (max-width: 900px){.sb-part{font-size:19px;}.sidebar-link{font-size:18px;}.contents-listing .ce-part{font-size:23px;}.contents-listing .ce-row{font-size:20px;}}\n"
    )


# ============================================================================ Markdown, as the Refine build reads it
def inline(text):
    text = html.escape(text, quote=False)
    codes = []
    def _stash(m):
        codes.append(m.group(1)); return f"\x00C{len(codes)-1}\x00"
    # code first: a piece of code such as globals()[name](prices) is never read as a link
    text = re.sub(r"`([^`]+)`", _stash, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\x00C(\d+)\x00", lambda m: "<code>" + codes[int(m.group(1))] + "</code>", text)
    # a sign that touches a piece of code stays on its line: the browser may break a line on either side of the box a
    # piece of code is drawn in, and a full stop then stood alone on the last line of a paragraph
    text = re.sub(r"([(\u201c]*)(<code>[^<]*</code>)([.,;:!?)\u201d]*)",
                  lambda m: f'<span class="nb">{m.group(0)}</span>' if m.group(1) or m.group(3) else m.group(0), text)
    # the author's open questions stay visible on the page until answered
    text = re.sub(r"\[AUTHOR:(.*?)\]", r'<span class="author-q">[AUTHOR:\1]</span>', text)
    return text


def plain(text):
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text



def render_table(rows, cls="book-table", head=None):
    th = "".join(f"<th>{c}</th>" for c in head) if head else ""
    # a short first cell (a date, a name) stays on one line: its column has the room
    def cell(k, c):
        one = k == 0 and 0 < len(re.sub(r"<[^>]+>|&[a-z]+;", "", c)) <= 20
        return f'<td class="one">{c}</td>' if one else f"<td>{c}</td>"
    trs = "".join("<tr>" + "".join(cell(k, c) for k, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<table class="{cls}">' + (f"<thead><tr>{th}</tr></thead>" if th else "") + f"<tbody>{trs}</tbody></table>"




def run_cell(block, rec, in_words, ui):
    """One run: the command line as a person types it, the lines the program printed that the page prints, the sentence
    that says it in words, and the build's verdict on the run."""
    rows = []
    for k, line in enumerate(block["text"].split(chr(10))):
        s = line.rstrip()
        if re.match(r"^exit:\s*\d+$", s.strip()):
            continue
        if s.startswith("> "):
            rows.append(f'<span class="sh-cmd">{html.escape(s, quote=False)}</span>')
        else:
            rows.append(html.escape(s, quote=False))
    parts = ['<div class="code-cell shell-cell">', f'<div class="cell-label">{html.escape(ui["run_label"])}</div>',
             '<pre class="ran-out shell"><code>' + chr(10).join(rows) + "</code></pre>"]
    if in_words:
        parts.append(f'<p class="in-words"><span class="iw-label">{html.escape(ui["in_words"])}</span> {inline(in_words)}</p>')
    if rec is None:
        parts.append(f'<p class="ran nv-not-run">{html.escape(ui["not_run"])}</p>')
    else:
        v = "kept" if rec["verdict"] == "kept" else "differs"
        note = ui["kept"] if v == "kept" else ui["differs"].format(why=rec.get("why", ""))
        exit_note = f'<span class="exit">{html.escape(ui["exit"].format(n=rec["exit"]))}</span>' if rec.get("exit") is not None else ""
        parts.append(f'<p class="ran nv-{v}">{exit_note}{html.escape(note)}</p>')
    parts.append("</div>")
    return chr(10).join(parts)


def file_cell(info, snap, ui, where, errors):
    """Lines of a file of Aicha, read from the pin: ```file <path> [first-last]."""
    if len(info) < 2:
        errors.append(f"{where}: a file fence names its file: ```file <path> [first-last]")
        return ""
    rel, first, last = info[1], None, None
    if len(info) > 2:
        m = re.match(r"^(\d+)-(\d+)$", info[2])
        if not m:
            errors.append(f"{where}: the lines of the file {rel} are written first-last, as 3-12")
            return ""
        first, last = int(m.group(1)), int(m.group(2))
    got = file_lines(snap, rel, first, last)
    if got is None:
        errors.append(f"{where}: the file {rel}" + (f", lines {first} to {last}," if first else "") + " is not in Aicha at the pin")
        return ""
    a, b, lines = got
    span = ui["file_all"] if first is None else (ui["file_one"].format(a=a) if a == b else ui["file_some"].format(a=a, b=b))
    return ('<div class="code-cell aux-cell"><div class="cell-label">' + html.escape(ui["file_label"])
            + f'<span class="cl-file">{html.escape(rel)} · {html.escape(span)}</span></div>'
            + f"<pre><code>{html.escape(chr(10).join(lines), quote=False)}</code></pre></div>")


def figure_cell(name, alt, caption, number, k, ui, where, errors):
    """A picture of assets/figures, embedded so the reader stays one file: ::: figure <file>, a line 'alt: ...', its caption."""
    if name in figures.FIGS:
        # a diagram drawn by tools/figures.py; its words for a screen reader are in the drawing
        if not caption:
            errors.append(f"{where}: the figure '{name}' needs a caption")
            return ""
        return figures.figure_html(name, f'{ui["figure"]} {number}.{k}', inline(caption), f"{number}-{k}")
    import base64, io
    from PIL import Image
    path = ROOT / "assets" / "figures" / name
    if not name or not path.is_file():
        errors.append(f"{where}: the figure '{name}' is not in assets/figures")
        return ""
    if not alt or not caption:
        errors.append(f"{where}: the figure '{name}' needs a line 'alt: ...' and a caption")
        return ""
    im = Image.open(path).convert("RGB")
    if im.width > 1500:
        im = im.resize((1500, round(im.height * 1500 / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=80, method=6)
    data = base64.b64encode(buf.getvalue()).decode("ascii")
    return (f'<figure class="book-figure" id="figure-{number}-{k}">'
            f'<img src="data:image/webp;base64,{data}" width="{im.width}" height="{im.height}" loading="lazy" alt="{html.escape(alt)}">'
            f'<figcaption><span class="plate-n">{ui["figure"]} {number}.{k}</span> {inline(caption)}</figcaption></figure>')


TOKEN = re.compile(r"\{\{n:([a-z0-9_.\-]+)\}\}")


def fill_tokens(text, facts, where, errors):
    """Every count a page states is a token read from the run's reading of the data files."""
    def sub(m):
        key = m.group(1)
        if key not in facts:
            errors.append(f"{where}: the token {{{{n:{key}}}}} names no fact the build reads")
            return "null"
        if facts[key] is None:
            errors.append(f"{where}: the fact {key} could not be read from the snapshot")
            return "null"
        v = facts[key]
        # a count under ten is spelt, as the house style asks of prose; capitalised where it opens a sentence
        if isinstance(v, int) and not isinstance(v, bool) and 0 <= v < 10:
            word = NUMBER_WORDS[v]
            before = text[:m.start()].rstrip(" ")
            if not before or before.endswith((".", "!", "?", chr(10), ":**")):
                word = word.capitalize()
            return word
        return str(v)
    return TOKEN.sub(sub, text)


NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]



def convert_body(body, meta, ui, run_rec, snap, errors, where):
    """The Refine build's Markdown reading, with this book's chapter shape: the plate, the run, the file read from the
    pin, the decision (boxed), the stage words at the head of "What is built, what is designed"."""
    lines = body.split("\n")
    out, para, n = [], [], len(lines)
    recs = (run_rec or {}).get("blocks", [])
    src_blocks = []
    k_run, k_plate, k_figure = 0, 0, 0
    current, decision_open, in_plate = None, False, False
    number = meta.get("appendix") or meta["number"]

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")
            para.clear()

    def close_section():
        nonlocal decision_open
        flush()
        if decision_open:
            out.append("</section>"); decision_open = False

    i = 0
    while i < n:
        s = lines[i].strip()
        if s == "":
            flush(); i += 1; continue
        if s.startswith(":::"):
            flush()
            rest = s[3:].strip()
            if rest.lower().startswith("plate"):
                if in_plate:
                    errors.append(f"{where}: a plate opens inside a plate")
                k_plate += 1
                in_plate = True
                title = rest[5:].strip()
                out.append(f'<figure class="plate" id="plate-{number}-{k_plate}"><figcaption class="plate-h">'
                           f'<span class="plate-n">{ui["plate"]} {number}.{k_plate}</span>'
                           f'<span class="plate-t">{inline(title)}</span></figcaption>')
            elif rest.lower().startswith("figure"):
                # a picture of assets/figures: its file, a line "alt: ..." that says what it shows, then its caption
                k_figure += 1
                name, alt, caption = rest[6:].strip(), "", []
                i += 1
                while i < n and lines[i].strip() != ":::":
                    line = lines[i].strip()
                    if line.lower().startswith("alt:"):
                        alt = line[4:].strip()
                    elif line:
                        caption.append(line)
                    i += 1
                if i == n:
                    errors.append(f"{where}: the figure '{name}' is not closed")
                out.append(figure_cell(name, alt, " ".join(caption), number, k_figure, ui, where, errors))
            elif rest == "":
                if not in_plate:
                    errors.append(f"{where}: ':::' closes a plate that was not opened")
                in_plate = False
                out.append("</figure>")
            else:
                errors.append(f"{where}: unknown block '{s}'")
            i += 1; continue
        m_cell = re.match(r"^@@CELL (\d+)@@$", s)
        if m_cell:
            flush(); out.append(CELLS[int(m_cell.group(1))]); i += 1; continue
        if s.startswith("## "):
            close_section()
            if in_plate:
                errors.append(f"{where}: the plate before '{s}' is not closed")
            head = s[3:].strip()
            current = head
            if head == "The choices of the design":
                out.append(f'<section class="decision"><div class="decision-tag">{ui["decision"]}</div>'); decision_open = True
            out.append(f'<h3 class="subsection-h">{inline(head)}</h3>')
            if head == "What is built, what is designed" and meta.get("stage"):
                items = "".join(f'<li><span class="stage s-{k}">{ui["stage"].get(k, k)}</span><span>{inline(str(v))}</span></li>'
                                for k, v in meta["stage"].items())
                # the three words are said once, in every chapter: a reader who opens the book here knows what each means
                out.append(f'<p class="stage-legend">{ui["stage_legend"]}</p><ul class="stage-list">{items}</ul>')
            i += 1; continue
        if s.startswith("### "):
            flush(); out.append(f'<h4 class="subsubsection-h">{inline(s[4:].strip())}</h4>'); i += 1; continue
        if s == "---":
            flush(); out.append('<div class="divider">· · ·</div>'); i += 1; continue
        if s.startswith("```"):
            flush()
            info = s[3:].strip().split()
            i += 1; code = []
            while i < n and not lines[i].strip().startswith("```"):
                code.append(lines[i]); i += 1
            i += 1
            tag = info[0].lower() if info else ""
            if tag == "aicha":
                block = src_blocks[k_run]
                rec = recs[k_run] if k_run < len(recs) else None
                k_run += 1
                # the sentence in words follows the run: "In words: ..."
                j = i
                while j < n and lines[j].strip() == "":
                    j += 1
                in_words = None
                if j < n and re.match(r"(?i)^in words:\s*", lines[j].strip()):
                    words = [re.sub(r"(?i)^in words:\s*", "", lines[j].strip())]
                    j += 1
                    while j < n and lines[j].strip() and not lines[j].strip().startswith(("```", ":::", "#")):
                        words.append(lines[j].strip()); j += 1
                    in_words = " ".join(words)
                    i = j
                else:
                    errors.append(f"{where}: the run '{block.get('command') or k_run}' has no \"In words\" line")
                if not in_plate:
                    errors.append(f"{where}: the run '{block.get('command') or k_run}' stands outside a plate")
                out.append(run_cell(block, rec, in_words, ui))
            elif tag == "file":
                out.append(file_cell(info, snap, ui, where, errors))
            else:
                out.append(f"<pre><code>{html.escape(chr(10).join(code))}</code></pre>")
            continue
        if s.startswith(">"):
            flush(); bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip().lstrip(">").strip()); i += 1
            out.append("<blockquote>" + "<br>".join(inline(x) for x in bq) + "</blockquote>"); continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|?$", lines[i + 1].strip()):
            flush(); tbl = [s]; j = i + 1
            while j < n and lines[j].strip().startswith("|"):
                tbl.append(lines[j].strip()); j += 1
            rows = [[inline(c.strip()) for c in split_row(r)] for r in tbl]
            out.append(render_table(rows[2:], head=rows[0])); i = j; continue
        if re.match(r"^[-*]\s+", s) and not s.startswith("**"):
            flush(); items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip())); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>"); continue
        if re.match(r"^\d+\.\s+", s):
            flush(); items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>"); continue
        para.append(s); i += 1
    close_section()
    if in_plate:
        errors.append(f"{where}: the last plate is not closed")
    return "\n".join(out)


CELLS = []   # the HTML of each block of the page being converted, in order: a line @@CELL n@@ stands for it


def split_row(row):
    """The cells of a table's row: split at each | that is not inside a piece of code."""
    cells, cur, in_code = [], "", False
    for ch in row.strip().strip("|"):
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur); cur = ""
        else:
            cur += ch
    cells.append(cur)
    return cells


def code_lines(text, shell):
    rows = []
    for line in text.split("\n"):
        s = html.escape(line.rstrip(), quote=False)
        rows.append(f'<span class="sh-cmd">{s}</span>' if shell and line.startswith("> ") else s)
    return "\n".join(rows)


def cell(ui, label, text, shell=False, file=None, verdict=None):
    parts = [f'<div class="code-cell {"shell-cell" if shell else "aux-cell"}">',
             f'<div class="cell-label">{html.escape(label)}' + (f'<span class="cl-file">{inline(file)}</span>' if file else "") + "</div>",
             f'<pre{" class=\"ran-out shell\"" if shell else ""}><code>{code_lines(text, shell)}</code></pre>']
    if verdict:
        parts.append(f'<p class="ran nv-kept">{inline(verdict)}</p>')
    parts.append("</div>")
    return "\n".join(parts)


def stash(html_text):
    CELLS.append(html_text)
    return f"\n@@CELL {len(CELLS) - 1}@@\n"


def as_cells(md, ui, clear=True):
    """The blocks of a page, as the Testoor book's reading wrote them (build_reader.filled), set in the house's cells: a run
    with its verdict, a file with its name and its lines, a file to save, a drawing of a graph, any other text."""
    if clear:
        CELLS.clear()
    md = re.sub(r"(?s)<figure class=\"graph\">.*?</figure>", lambda m: stash(m.group(0)), md)
    # a run: a fence, its lines (none of them a fence), then the build's verdict on it
    md = re.sub(r"(?m)^```text\n((?:(?!```)[^\n]*\n)*?)```\n\n\*(Run on [^\n]*?)\*[ \t]*$",
                lambda m: stash(cell(ui, ui["run_label"], m.group(1).rstrip("\n"), shell=True, verdict=m.group(2))), md)
    md = re.sub(r"(?m)^\*Save this as\* `([^`]+)`\*:\*\n\n```text\n((?:(?!```)[^\n]*\n)*?)```",
                lambda m: stash(cell(ui, ui["save_label"], m.group(2).rstrip("\n"), file=f"`{m.group(1)}`")), md)
    md = re.sub(r"(?m)^\*(`[^`\n]+`(?:, lines? [^\n:]*)?):\*\n\n```text\n((?:(?!```)[^\n]*\n)*?)```",
                lambda m: stash(cell(ui, ui["file_label"], m.group(2).rstrip("\n"), file=m.group(1))), md)
    md = re.sub(r"(?m)^```[a-z]*\n((?:(?!```)[^\n]*\n)*?)```",
                lambda m: stash(cell(ui, ui["run_label"] if m.group(1).startswith("> ") else ui["file_label"], m.group(1).rstrip("\n"),
                                     shell=m.group(1).startswith("> "))), md)
    return md


def words_of(body):
    no_code = re.sub(r"(?ms)^```.*?^```", "", body)
    no_code = re.sub(r"(?m)^(#+\s.*|:::.*|\{\{.*\}\})$", "", no_code)
    return len(re.findall(r"\b\w+\b", plain(no_code)))


def check_shape(body, meta, where, errors):
    """The fixed headings, each once and in order; at most three questions to the author."""
    if meta.get("appendix") or not meta.get("number") or meta.get("id") == "conclusion":
        return
    heads = [h.strip() for h in re.findall(r"(?m)^## (.+)$", re.sub(r"(?ms)^```.*?^```", "", body))]
    found = [h for h in heads if h in SHAPE]
    if found != SHAPE:
        missing = [h for h in SHAPE if h not in found]
        errors.append(f"{where}: the chapter's fixed headings must be {SHAPE}, each once, in this order"
                      + (f"; missing: {missing}" if missing else f"; found in the order {found}"))
    if not re.search(r"(?ms)^## The principle of this chapter\s*\n+\*\*[^\n]+\*\*\s*$", body):
        errors.append(f"{where}: 'The principle' must open on one bold sentence")
    q = re.findall(r"\[AUTHOR:", body)
    if len(q) > 3:
        errors.append(f"{where}: {len(q)} questions to the author; three at most")


# ============================================================================ the cover
COVER_ZOOM_JS = ("(function(){var f=document.querySelector('.cover-flip'),z=document.querySelector('.cover-zoom'),lb=document.getElementById('coverLightbox');"
    "if(!f||!z||!lb)return;var fr=f.querySelector('.cover-front'),bk=f.querySelector('.cover-back');var faces={front:fr.querySelector('img'),back:bk&&bk.querySelector('img')};"
    "var big=lb.querySelector('img'),x=lb.querySelector('.cover-close'),side='front';"
    "function show(){big.src=faces[side].src;big.alt=faces[side].alt;}"
    "function set(s){if(!faces[s])return;side=s;f.classList.toggle('is-back',s==='back');fr.setAttribute('aria-hidden',s==='back'?'true':'false');"
    "if(bk)bk.setAttribute('aria-hidden',s==='back'?'false':'true');"
    "document.querySelectorAll('.cover-side').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.side===s?'true':'false');});if(!lb.hidden)show();}"
    "function turn(){set(side==='front'?'back':'front');}"
    "f.addEventListener('click',turn);f.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();turn();}});"
    "document.querySelectorAll('.cover-side').forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();set(b.dataset.side);});});"
    "function open(){show();lb.hidden=false;document.body.style.overflow='hidden';x.focus();}"
    "function close(){lb.hidden=true;big.removeAttribute('src');document.body.style.overflow='';z.focus();}"
    "z.addEventListener('click',function(e){e.stopPropagation();open();});big.addEventListener('click',function(e){e.stopPropagation();turn();});"
    "lb.addEventListener('click',function(e){if(e.target===lb||e.target===x)close();});"
    "document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft'||e.key==='ArrowRight')turn();});})();")


def cover_face(path, alt):
    """One face of the cover, embedded so the reader stays one file."""
    import base64, io
    from PIL import Image
    buf = io.BytesIO()
    Image.open(path).convert("RGB").save(buf, "JPEG", quality=86, optimize=True)
    data = base64.b64encode(buf.getvalue()).decode("ascii")
    return (f'<img class="cover-img" src="data:image/jpeg;base64,{data}" width="1097" height="1434" '
            f'alt="{html.escape(alt)}">')


COVER_PNG = ROOT / "assets" / "cover" / "cover.png"
BACK_PNG = ROOT / "assets" / "cover" / "back.png"


def cover_html(ui):
    """The cover, front and back (BACK-01): a click turns it over, as in the series' readers."""
    img = COVER_PNG
    if not img.exists():
        raise SystemExit("assets/cover/cover.png does not exist: run python tools/make_cover.py")
    front = f'<div class="cover-face cover-front" aria-hidden="false">{cover_face(img, ui["cover_alt"])}</div>'
    rear = (f'<div class="cover-face cover-back" aria-hidden="true">{cover_face(BACK_PNG, ui["back_alt"])}</div>'
            if BACK_PNG.exists() else "")
    return (f'<div class="cover-flip" role="button" tabindex="0" aria-label="{html.escape(ui["flip_label"])}">'
            f'<div class="cover-inner">{front}{rear}</div></div>')


def cover_sides(ui, extra=""):
    """The two sides, both named, the one in view pressed."""
    if not BACK_PNG.exists():
        return ""
    return (f'<div class="cover-sides{extra}" role="group" aria-label="{html.escape(ui["side_group"])}">'
            f'<button type="button" class="cover-side" data-side="front" aria-pressed="true">{html.escape(ui["side_front"])}</button>'
            f'<button type="button" class="cover-side" data-side="back" aria-pressed="false">{html.escape(ui["side_back"])}</button></div>')


# ============================================================================ the names gate
def _withheld():
    p = ROOT / "tools" / "withheld.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"replace": [], "never": []}


def withhold(fragment):
    """The book's copy of the law: a withheld name becomes its description in square brackets."""
    for a, b in _withheld()["replace"]:
        fragment = fragment.replace(a, html.escape(b, quote=False))
    return fragment


def check_names(text, where, errors):
    for name in _withheld()["never"]:
        if re.search(r"(?<![A-Za-z])" + re.escape(name) + r"(?![A-Za-z])", text):
            errors.append(f"{where}: prints a name the book leaves out ({name[0]}…, see tools/withheld.json)")


# ============================================================================ pages
def chapter_part(st, number):
    for p in st["parts"]:
        for num, _ in p["chapters"]:
            if num == number:
                return p
    return None


def preview_of(body):
    txt = ""
    for ln in body.split("\n"):
        s = ln.strip()
        if not s or s.startswith(("#", ">", "-", "|", "`", "[", ":", "{")):
            continue
        txt += (" " if txt else "") + plain(s)
        if len(txt) > 230:
            break
    if len(txt) > 250:
        txt = txt[:250].rsplit(" ", 1)[0] + "…"
    return html.escape(txt, quote=False)



def build_pages(st, en_src, runs, ui, errors):
    pages = []
    for path, meta, body in en_src:
        number = meta["number"]
        key = f"en/{path.stem}"
        where = key
        if number == 0:
            slug, eyebrow = "introduction", ui["preface"]
        elif meta["id"] == "conclusion":
            slug, eyebrow = "conclusion", ui["conclusion"]
        else:
            part = chapter_part(st, number)
            if part is None:
                errors.append(f"{where}: chapter {number} is in no part of src/structure.yaml")
                continue
            slug, eyebrow = f"ch{number}-{meta['id']}", f'{ui["part"]} {ROMAN[part["number"]]} · {ui["chapter"]} {number}'
        check_shape(body, meta, where, errors)
        run_rec = runs.get("chapters", {}).get(key)
        md = filled(path.stem, body, runs, as_html=True, keep_plates=True)
        body_html = convert_body(as_cells(md, ui), meta, ui, None, None, errors, where)
        says = meta.get("says") or ""
        if not says:
            errors.append(f"{where}: the page has no sentence for the contents: a `says` in its front matter")
        pages.append(dict(key=key, slug=slug, meta=meta, number=number, title=meta["title"], eyebrow=eyebrow,
                          spine=number in st.get("spine", []), says=says, body_html=body_html, run=run_rec,
                          words=words_of(body), preview=preview_of(re.sub(r"(?s)<figure.*?</figure>", "", md)), appendix=None))
    for k, p in enumerate(pages):
        p["prev"] = pages[k - 1]["slug"] if k > 0 else ""
        p["next"] = pages[k + 1]["slug"] if k < len(pages) - 1 else ""
    return pages


def proof_html(p, runs, ui, stale):
    run = p["run"]
    if stale:
        return f'<p class="proof fails"><strong>{html.escape(ui["stale"])}</strong></p>'
    if not run or not run.get("runs"):
        return f'<p class="proof">{ui["proof_none"]}</p>' if ui["proof_none"] and p["number"] and p["meta"]["id"] != "conclusion" else ""
    line = ui["proof"].format(d=run.get("ran", ""), sha=runs.get("run", {}).get("pin", "")[:7], k=run["kept"], n=run["runs"])
    fails = run["kept"] < run["runs"]
    out = f'<p class="proof{" fails" if fails else ""}"><strong>{html.escape(line)}</strong></p>'
    out += f'<p class="proof-engine">{html.escape(ui["proof_how"])}</p>'
    return out


def invite_mail():
    """The invitation's address, which the author sets himself in the environment variable AYOUNI_INVITE_MAIL; the
    script holds no address. On Windows a variable set for the user after the session began is read from the registry."""
    v = os.environ.get("AYOUNI_INVITE_MAIL", "").strip()
    if not v and sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                v = str(winreg.QueryValueEx(k, "AYOUNI_INVITE_MAIL")[0]).strip()
        except OSError:
            v = ""
    if not v:
        raise SystemExit("the invitation's address is not set: set the environment variable AYOUNI_INVITE_MAIL")
    return v


def the_invitation(ui):
    """The open book's standing invitation to organisations and the colophon line, once, at the end of the reader
    (house OPEN-BOOK.md, lines 27 and 28): word for word, no payment."""
    col = html.escape(ui["colophon"]).replace("CC BY-NC-ND 4.0", f'<a href="{ui["licence_url"]}">CC BY-NC-ND 4.0</a>')
    mail = html.escape(invite_mail())
    return (f'<section class="the-invite"><p class="invite-line">{html.escape(ui["invite"])}<a href="mailto:{mail}">{mail}</a>.</p>'
            f'<p class="invite-more"><a href="{ui["offer_url"]}">{html.escape(ui["offer_link"])}</a></p>'
            f'<p class="colophon-line">{col}</p></section>\n')


STAGES = ("draft", "review", "published")      # a page's life (HOUSE-18): only the author moves a page beyond draft


def status_banner(meta, ui):
    st = meta.get("status", "draft")
    label = ui.get(st, st) if st in STAGES or st == "missing" else st
    title = ui.get(f"{st}_title", "")
    return f'<div class="status-banner st-{st}" title="{html.escape(title)}">{html.escape(label)}</div>'


def render_reader(st, pages, runs, stale_keys):
    ui = UI["en"]
    head, script = apply_shell(ui)
    by_number = {p["number"]: p for p in pages if not p["appendix"]}

    cards, articles = [], []
    last_chapter = max((p["number"] for p in pages if not p["appendix"]), default=0)
    for p in pages:
        sp = " is-spine" if p["spine"] else ""
        meta_line = p["eyebrow"] + f' · {p["words"]} {ui["words"]}'
        cards.append(f'<a class="chapter-card{sp}" href="#{p["slug"]}">\n<span class="card-bookmark"></span>'
                     f'<div class="card-preview"><p>{p["preview"]}</p></div>\n'
                     f'<div class="card-meta"><h3 class="card-title">{html.escape(p["title"], quote=False)}</h3>'
                     f'<p class="card-words">{html.escape(meta_line)}</p></div>\n</a>')
        stale = p["key"] in stale_keys
        spine_badge = f'<span class="spine-badge" title="{html.escape(ui["spine_title"])}">{ui["spine"]}</span>' if p["spine"] else ""
        articles.append(
            f'<article class="chapter-page" id="page-{p["slug"]}" data-slug="{p["slug"]}" '
            f'data-title="{html.escape(p["title"], quote=True)}" data-prev="{p["prev"]}" data-next="{p["next"]}">\n'
            f'<div class="ch-eyebrow">{html.escape(p["eyebrow"])}{spine_badge}</div>\n'
            f'<h1 class="ch-title">{html.escape(p["title"], quote=False)}</h1>\n'
            f'{status_banner(p["meta"], ui)}\n{proof_html(p, runs, ui, stale)}\n'
            f'<div class="ch-rule"></div>\n{p["body_html"]}\n{the_invitation(ui) if p["number"] == last_chapter and not p["appendix"] else ""}</article>')

    # the navigation: the whole book, parts and chapters; a chapter in writing is shown and not linked
    side, rows = [], []
    if 0 in by_number:
        intro = by_number[0]
        ilabel = f'{ui["preface"]} · {html.escape(intro["title"], quote=False)}'
        side.append(f'<a class="sidebar-link is-spine" href="#{intro["slug"]}"><span class="sl-text" data-t="{ilabel}">'
                    f'<span class="sl-spine"></span>{ilabel}</span><span class="sl-leader"></span></a>')
        # the introduction stands at the level of the parts: its title and its sentence begin at the left edge, as theirs do
        rows.append(f'<a class="ce-part ce-intro" href="#{intro["slug"]}">{ilabel}</a>'
                    f'<p class="ce-says">{inline(intro["says"])}</p>')
    for part in st["parts"]:
        ptitle = f'{ui["part"]} {ROMAN[part["number"]]} · {part["title"]}'
        side.append(f'<div class="sb-part">{html.escape(ptitle)}</div>')
        rows.append(f'<div class="ce-part">{html.escape(ptitle)}</div>')
        if not part.get("says"):
            raise SystemExit(f"structure.yaml: part {part['number']} has no `says`, the one sentence the contents print under its title")
        rows.append(f'<p class="ce-says">{inline(part["says"])}</p>')
        for num, ctitle in part["chapters"]:
            sp = num in st.get("spine", [])
            cls = " is-spine" if sp else ""
            p = by_number.get(num)
            label = f"{num} · {html.escape(p['title'] if p else ctitle, quote=False)}"
            spine_mark = f'<span class="ce-spine">{ui["spine"]}</span>' if sp else ""
            if p:
                side.append(f'<a class="sidebar-link{cls}" href="#{p["slug"]}"><span class="sl-text" data-t="{label}">'
                            f'<span class="sl-spine"></span>{label}</span><span class="sl-leader"></span></a>')
                rows.append(f'<div class="ce-row{cls}"><span class="ce-num">{num}</span><a class="ce-title" href="#{p["slug"]}">{html.escape(p["title"])}</a>{spine_mark}</div>'
                            f'<p class="ce-say{cls}">{inline(p["says"])}</p>')
            else:
                side.append(f'<span class="sidebar-link is-absent{cls}" title="{ui["not_drafted"]}"><span class="sl-text" data-t="{label}">'
                            f'<span class="sl-spine"></span>{label}</span></span>')
                rows.append(f'<div class="ce-row is-absent{cls}"><span class="ce-num">{num}</span><span class="ce-title">{html.escape(ctitle)}</span>{spine_mark}<span class="ce-pg">{ui["not_drafted"]}</span></div>')
    # after the parts: the pages that are in none, the conclusion, and in the short book its last chapter and its words
    for q in pages:
        if q["number"] == 0 or q["appendix"] or chapter_part(st, q["number"]):
            continue
        lead = f'{ui["conclusion"]} · ' if q["slug"] == "conclusion" else f'{q["number"]} · ' if q["slug"].startswith("ch") else ""
        clabel = f'{lead}{html.escape(q["title"], quote=False)}'
        side.append(f'<a class="sidebar-link is-spine" href="#{q["slug"]}"><span class="sl-text" data-t="{clabel}">'
                    f'<span class="sl-spine"></span>{clabel}</span><span class="sl-leader"></span></a>')
        rows.append(f'<a class="ce-part ce-intro" href="#{q["slug"]}">{clabel}</a>'
                    f'<p class="ce-says">{inline(q["says"])}</p>')
    by_letter = {str(p["appendix"]): p for p in pages if p.get("appendix")}
    if st.get("appendices"):
        side.append(f'<div class="sb-part">{html.escape(ui["appendices"])}</div>')
        rows.append(f'<div class="ce-part">{html.escape(ui["appendices"])}</div>')
        for letter, atitle in st["appendices"]:
            p = by_letter.get(letter)
            label = f"{letter} · {html.escape(p['title'] if p else atitle, quote=False)}"
            if p:
                side.append(f'<a class="sidebar-link" href="#{p["slug"]}"><span class="sl-text" data-t="{label}">'
                            f'<span class="sl-spine"></span>{label}</span><span class="sl-leader"></span></a>')
                rows.append(f'<div class="ce-row"><span class="ce-num">{letter}</span><a class="ce-title" href="#{p["slug"]}">{html.escape(p["title"])}</a></div>')
            else:
                side.append(f'<span class="sidebar-link is-absent" title="{ui["not_drafted"]}"><span class="sl-text" data-t="{label}">'
                            f'<span class="sl-spine"></span>{label}</span></span>')
                rows.append(f'<div class="ce-row is-absent"><span class="ce-num">{letter}</span><span class="ce-title">{html.escape(atitle)}</span><span class="ce-pg">{ui["not_drafted"]}</span></div>')
    spine_btn = ""   # the Testoor book has no spine: every chapter is shown

    overview = f"""<!-- ============ OVERVIEW VIEW ============ -->
<div class="view view-overview active" id="viewOverview">
<div class="overview-container">

<section class="book-hero">
<div class="hero-cover">
<div class="cover-wrap">{cover_html(ui)}<button type="button" class="cover-zoom" aria-label="{html.escape(ui["zoom_label"])}" title="{html.escape(ui["zoom_label"])}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><line x1="15.5" y1="15.5" x2="21" y2="21"/><line x1="10.5" y1="7.5" x2="10.5" y2="13.5"/><line x1="7.5" y1="10.5" x2="13.5" y2="10.5"/></svg></button></div>
{cover_sides(ui)}
</div>
<div class="cover-lightbox" id="coverLightbox" role="dialog" aria-modal="true" aria-label="{html.escape(ui["zoom_label"])}" hidden><button type="button" class="cover-close" aria-label="{html.escape(ui["close_label"])}">&times;</button><img alt="{html.escape(ui["cover_alt"])}">{cover_sides(ui, " lb-sides")}</div>
<script>{COVER_ZOOM_JS}</script>
<div class="hero-info">
<p class="hero-series">{html.escape(st["series"])}</p>
<h1 class="hero-title">{html.escape(st["title"])}</h1>
<p class="hero-subtitle">{groups(st["subtitle"], st.get("subtitle_sense") or [])}</p>
<p class="hero-tagline">{sentences(st["tagline"])}</p>
<p class="hero-author">Mansour Ayouni</p>
{spine_btn}
<div class="view-mode-toggle" role="group" aria-label="View mode">
<button class="vm-list" id="vmList" aria-label="List view">
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><circle cx="4" cy="6" r="1.2"/><circle cx="4" cy="12" r="1.2"/><circle cx="4" cy="18" r="1.2"/></svg>
</button>
<button class="vm-grid active" id="vmGrid" aria-label="Grid view">
<svg viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="3" width="8" height="8" rx="1"/><rect x="13" y="3" width="8" height="8" rx="1"/><rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/></svg>
</button>
</div>
</div>
</section>

<section class="chapter-grid" id="chapterGrid">
{chr(10).join(cards)}
</section>

<section class="overview-contents">
<div class="contents-head"><h2>{ui["contents"]}</h2>
<div class="says-switch" role="group" aria-label="{ui["says_group"]}"><button type="button" class="says-opt" data-says="0" aria-pressed="true">{ui["says_off"]}</button><button type="button" class="says-opt" data-says="1" aria-pressed="false">{ui["says_on"]}</button></div></div>
<div class="contents-listing">
{chr(10).join(rows)}
</div>
</section>

</div><!-- /overview-container -->
</div><!-- /view-overview -->

<!-- ============ CHAPTER VIEW ============ -->
<div class="view view-chapter" id="viewChapter">
<div class="chapter-container">

<aside class="chapter-sidebar" id="chapterSidebar">
<h2 class="sidebar-book-title"><a href="#">{html.escape(st["title"])}</a></h2>
{spine_btn}
<nav class="sidebar-nav" id="sidebarNav">
{chr(10).join(side)}
</nav>
</aside>

<main class="chapter-main">

{chr(10).join(articles)}

<nav class="ch-nav" id="chapterNav" aria-label="Chapter navigation">
<a class="ch-nav-btn" id="cnPrev" href="#">
<span class="cnb-dir">{ui["prev"]}</span>
<span class="cnb-title">—</span>
</a>
<a class="ch-nav-btn next" id="cnNext" href="#">
<span class="cnb-dir">{ui["next"]}</span>
<span class="cnb-title">—</span>
</a>
</nav>

</main>

</div><!-- /chapter-container -->
</div><!-- /view-chapter -->

"""
    return head + overview + script



def main():
    built = stamp(now())
    st = structure()
    title_words(st)
    runs = load_json("book-run.json", {}) or {}
    en_src = sources("en")
    errors = []

    errors.extend(check_type_scale())
    stale_keys = set()
    pin_ok = runs.get("run", {}).get("pin") == HARO_PIN
    for path, m, body in en_src:
        key = f"en/{path.stem}"
        r = runs.get("chapters", {}).get(key)
        hashes = [b["hash"] for b in blocks(body)]
        if hashes and (not r or [b.get("hash") for b in r["blocks"]] != hashes or not pin_ok):
            stale_keys.add(key); errors.append(f"{key}: its blocks changed since their last run (or never ran): run tools/book_run.py")
        elif r and r["runs"] and r["kept"] < r["runs"]:
            errors.append(f"{key}: {r['kept']} of {r['runs']} runs answered as printed")
        if m.get("status", "draft") not in STAGES:
            errors.append(f"{key}: status '{m.get('status')}' is not one of {STAGES}")
    if stale_keys:
        print("BUILD FAILED:\n  " + "\n  ".join(errors))
        sys.exit(1)

    pages = build_pages(st, en_src, runs, UI["en"], errors)
    page = render_reader(st, pages, runs, stale_keys)
    left = check_colours(page)
    if left:
        errors.append(f"en/index.html: colours outside the variables: {left}")
    for word in ("substrate",):
        if word in page.lower():
            errors.append(f"en/index.html: the word '{word}' appears")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (ROOT / "index.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                                     f'<meta http-equiv="refresh" content="0; url=en/index.html"><title>{html.escape(st["title"])} — AYOUNI</title></head>'
                                     f'<body><a href="en/index.html">{html.escape(st["title"])}</a></body></html>\n', encoding="utf-8", newline="\n")
    print(f"built {built}: en/index.html ({len(page):,} characters), {len(pages)} page(s)")
    if errors:
        print("BUILD FAILED:\n  " + "\n  ".join(dict.fromkeys(errors)))
        sys.exit(1)
    print("build passed")


if __name__ == "__main__":
    main()
