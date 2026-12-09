"""Shared helpers for the workshop site builder.

All page text lives in the p_*.py modules. This file only has the page shell,
the menu and small HTML helpers, so every page looks and works the same.
"""
import base64
import html
import os
import re

import importlib.util
import subprocess

SITE_DIR = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(SITE_DIR)
ROOT = os.path.dirname(os.path.dirname(TOOLS))
_spec = importlib.util.spec_from_file_location("kit", os.path.join(TOOLS, "kit.py"))
kit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kit)
SITE_DATE = "2026-12-09"
MASTER = os.path.join(ROOT, "facilitator", "master")

# file, plate, level, menu label, time text
PARTICIPANT_PAGES = [
    ("index.html", "G", "g", "Start here", "10 min"),
    ("before.html", "B", "g", "Before the workshop", "prep"),
    ("setup.html", "G", "g", "Setup check", "10 min"),
    ("lab-1-modes.html", "1", "1", "Lab 1: Meet Bob's modes", "30 min"),
    ("lab-2-skills-mcp.html", "2", "2", "Lab 2: Teach Bob your way", "25 min"),
    ("lab-3-build-deploy.html", "3", "3", "Lab 3: Change, build, deploy, test", "30 min"),
    ("wrap-up.html", "R", "r", "Wrap-up", "5 min"),
    ("glossary.html", "A", "g", "Words list", ""),
]
FACILITATOR_PAGES = [
    ("facilitator/index.html", "F", "staff", "Facilitator guide", ""),
    ("facilitator/answers.html", "F", "staff", "Answer sheet", ""),
    ("facilitator/sources.html", "F", "staff", "Official sources", ""),
]
ALL_PAGES = PARTICIPANT_PAGES + FACILITATOR_PAGES
FLOW_P = [p[0] for p in PARTICIPANT_PAGES if p[0] not in ("glossary.html", "before.html")]
FLOW_F = [p[0] for p in FACILITATOR_PAGES]
LABEL = {p[0]: p[3] for p in ALL_PAGES}

# time, plate, level, name, note, file or None, minutes text
AGENDA = [
    ("0:00", "G", "g", "Welcome and story", "Meet the story. Learn the rules.", "index.html#story", "10 min"),
    ("0:10", "G", "g", "Setup check", "Open the files. Connect. Say hello to Bob.", "setup.html", "10 min"),
    ("0:20", "1", "1", "Meet Bob's modes", "Ask, IBM i Developer, rules, a slash command and a workflow.", "lab-1-modes.html", "30 min"),
    ("0:50", "P", "g", "Break", "Stand up. Drink some water.", None, "5 min"),
    ("0:55", "2", "2", "Teach Bob your way", "Connect an MCP server. Make a custom mode and a skill.", "lab-2-skills-mcp.html", "25 min"),
    ("1:20", "3", "3", "Change, build, deploy, test", "Plan, change, compile on the IBM i, test, write the note.", "lab-3-build-deploy.html", "30 min"),
    ("1:50", "R", "r", "Wrap-up", "What you did. Safe use. Next step.", "wrap-up.html", "5 min"),
    ("1:55", "?", "g", "Time to spare", "Questions. Catch-up for slow steps.", None, "5 min"),
]


def esc(s):
    return html.escape(s, quote=True)


def rel(src, dst):
    """Relative link from page src to file dst (dst may end with #anchor)."""
    anchor = ""
    if "#" in dst:
        dst, anchor = dst.split("#", 1)
        anchor = "#" + anchor
    d = os.path.dirname(src) or "."
    r = os.path.relpath(dst, d).replace(os.sep, "/") if dst else ""
    return (r or os.path.basename(src)) + anchor


# --------------------------------------------------------------------------
# RPG facts: line numbers are read from the real file so text never drifts
# --------------------------------------------------------------------------
class Rpg:
    def __init__(self):
        path = os.path.join(MASTER, "workshop-files", "rpg", "parkfee.rpgle")
        self.lines = open(path, encoding="ascii").read().split("\n")
        if self.lines and self.lines[-1] == "":
            self.lines.pop()

    def find(self, pattern, nth=1):
        hits = [i + 1 for i, ln in enumerate(self.lines) if re.search(pattern, ln)]
        if len(hits) < nth:
            raise SystemExit(f"RPG pattern not found: {pattern!r} (hits={hits})")
        return hits[nth - 1]

    def hits(self, pattern):
        return [i + 1 for i, ln in enumerate(self.lines) if re.search(pattern, ln)]


RPG = Rpg()
L = {
    "c_free": RPG.find(r"FIRST 90 MINUTES"),
    "c_max": RPG.find(r"MAXIMUM FEE FOR ONE VISIT IS 250"),
    "c_log": RPG.find(r"FREE TIME CHANGED"),
    "plist": RPG.find(r"\*ENTRY\s+PLIST"),
    "exsr_chk": RPG.find(r"EXSR\s+CHKINP"),
    "goto": RPG.find(r"GOTO\s+ENDPGM"),
    "exsr_free": RPG.find(r"EXSR\s+FREEMIN"),
    "comp41": RPG.find(r"MINS\s+COMP\s+FREEM"),
    "sub": RPG.find(r"MINS\s+SUB\s+FREEM"),
    "div": RPG.find(r"BILLM\s+DIV\s+60"),
    "mvr": RPG.find(r"\sMVR\s"),
    "comp42": RPG.find(r"REMN\s+COMP\s+0"),
    "add1": RPG.find(r"ADD\s+1\s+HOURS"),
    "mult20": RPG.find(r"HOURS\s+MULT\s+20"),
    "comp200": RPG.find(r"FEE\s+COMP\s+200"),
    "z200": RPG.find(r"Z-ADD\s+200\s+FEE"),
    "comps": RPG.find(r"MEMBR\s+COMP\s+'S'"),
    "mult09": RPG.find(r"MULT\s+0\.9"),
    "tag": RPG.find(r"ENDPGM\s+TAG"),
    "move_e": RPG.find(r"MOVE\s+'E'"),
    "setlr": RPG.find(r"SETON\s+LR"),
    "chk_beg": RPG.find(r"CHKINP\s+BEGSR"),
    "chk_iflt": RPG.find(r"MINS\s+IFLT\s+0"),
    "chk_ifne": RPG.find(r"MEMBR\s+IFNE\s+'N'"),
    "free_beg": RPG.find(r"FREEMIN\s+BEGSR"),
    "free60": RPG.find(r"Z-ADD\s+60\s+FREEM"),
    "if2000": RPG.find(r"RCPT\s+IFGE\s+2000"),
    "add240": RPG.find(r"ADD\s+240"),
    "if500": RPG.find(r"RCPT\s+IFGE\s+500"),
    "add120": RPG.find(r"ADD\s+120"),
    "ifg": RPG.find(r"MEMBR\s+IFEQ\s+'G'"),
    "add60": RPG.find(r"[ ]ADD\s+60\s+FREEM"),
    "total": len(RPG.lines),
}
# first line that is not a comment = end of the header comments + 1
for _i, _ln in enumerate(RPG.lines, 1):
    if not (len(_ln) > 6 and _ln[6] == "*"):
        L["hdr_end"] = _i - 1
        break
L["c_rcpt"] = RPG.find(r"A SHOP RECEIPT GIVES")
L["c_mem"] = RPG.find(r"MEMBER CODE   N = NONE")
L["c_rate"] = RPG.find(r"CHARGE IS 20 BAHT")
L["d_first"] = RPG.find(r"^     DMINS")
L["d_last"] = RPG.find(r"^     DREMN")
L["parm_last"] = RPG.find(r"PARM\s+RTNCD")
L["z0fee"] = RPG.find(r"Z-ADD\s+0\s+FEE")
L["setoff"] = RPG.find(r"SETOFF")
L["z0billm"] = RPG.find(r"Z-ADD\s+0\s+BILLM")
L["return"] = RPG.find(r"\sRETURN")
L["endsr1"] = RPG.find(r"\sENDSR", 1)
L["endsr2"] = RPG.find(r"\sENDSR", 2)
L["chk_set90_a"] = RPG.find(r"SETON\s+90", 1)
L["chk_set90_b"] = RPG.find(r"SETON\s+90", 2)





# --------------------------------------------------------------------------
# Small HTML helpers
# --------------------------------------------------------------------------
def prompt(text, label="Type this to Bob"):
    return (
        '<div class="prompt" data-copy>'
        f'<div class="prompt-top"><span>{esc(label)}</span><button class="copy" type="button">Copy</button></div>'
        f'<pre class="prompt-text" data-copy-text>{esc(text.strip())}</pre></div>'
    )


def code(text, copy=False, ruler=False):
    cls = "code" + (" has-copy" if copy else " is-block") + (" is-ruler" if ruler else "")
    btn = '<button class="copy" type="button">Copy</button>' if copy else ""
    attr = " data-copy" if copy else ""
    inner = f'<code data-copy-text>{esc(text.rstrip())}</code>' if copy else f"<code>{esc(text.rstrip())}</code>"
    return f'<div class="{cls}"{attr} tabindex="0">{btn}{inner}</div>'


def box(kind, title, body):
    return f'<div class="{kind}"><p class="callout-title">{title}</p>{body}</div>'


def note(title, body):
    return box("note", title, body)


def careful(title, body):
    return box("careful", title, body)


def table(headers, rows, caption, cls="", raw=False):
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    if raw:
        trs = rows
    else:
        trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (
        f'<div class="scroll" tabindex="0" role="region" aria-label="{esc(caption)}">'
        f'<table class="tbl {cls}"><caption>{esc(caption)}</caption><thead><tr>{th}</tr></thead>'
        f"<tbody>{trs}</tbody></table></div>"
    )


def step(n, title, mins, body, see=None, stuck=None, skip=False):
    sid = f"s{n}"
    tag = '<span class="mini">Can skip if late</span>' if skip else ""
    out = [
        f'<li class="step" id="{sid}">',
        f'<div class="step-head"><span class="step-num" aria-hidden="true"></span>'
        f'<h3><span class="sr-only">Step {n}: </span>{title}</h3>{tag}<span class="mins">{mins} min</span></div>',
        '<div class="step-body">',
        body,
    ]
    if see:
        out.append(f'<div class="see"><p class="see-title">You should see</p>{see}</div>')
    if stuck:
        out.append(f'<details class="stuck"><summary>If you are stuck</summary><div class="stuck-body">{stuck}</div></details>')
    out.append(f'<label class="done"><input type="checkbox" data-tick="{sid}"> I did this step</label>')
    out.append("</div></li>")
    return "".join(out)


def steps(items, heading="Steps"):
    return f'<h2 id="steps">{heading}</h2><ol class="steps">' + "".join(items) + "</ol>"


def do(*items):
    return '<ol class="do">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def hero(plate, lv, title, lead, facts=None):
    out = [
        '<header class="hero">',
        f'<span class="plate is-big" data-l="{lv}" aria-hidden="true">{plate}</span>',
        f"<h1>{title}</h1>",
        f'<p class="lead">{lead}</p>',
    ]
    if facts:
        out.append('<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts) + "</dl>")
    out.append("</header>")
    return "".join(out)


def sources(src, items):
    """items: (label, url)"""
    lis = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in items)
    return f'<details class="sources"><summary>Official sources for this page</summary><ul>{lis}</ul></details>'


def kbd(t):
    return f'<span class="kbd">{esc(t)}</span>'


def board(src):
    rows = []
    for t, plate, lv, name, notes, target, mins in AGENDA:
        inner = (
            f'<span class="plate" aria-hidden="true">{plate}</span>'
            f'<span><span class="floor-name">{esc(name)}</span><span class="floor-note">{esc(notes)}</span></span>'
            f'<span class="floor-time">{t}<small>{mins}</small></span>'
        )
        if target:
            rows.append(f'<li><a class="floor" data-l="{lv}" href="{rel(src, target)}">{inner}</a></li>')
        else:
            rows.append(f'<li><div class="floor is-break" data-l="{lv}">{inner}</div></li>')
    return (
        '<div class="board"><div class="board-in">'
        f'<ol class="floors">{"".join(rows)}</ol></div></div>'
    )


def linkcard(src, file, plate, lv, name, note_text="", time=""):
    t = f'<span class="l-time">{time}</span>' if time else ""
    return (f'<li><a href="{rel(src, file)}"><span class="plate" data-l="{lv}" aria-hidden="true">{plate}</span>'
            f'<span><span class="l-name">{esc(name)}</span><span class="l-note">{esc(note_text)}</span></span>{t}</a></li>')


def checks(items):
    """items: list of (tick id, inner html)."""
    return '<ul class="checks">' + "".join(check_item(i, h) for i, h in items) + "</ul>"


def check_item(tid, inner):
    return (f'<li><label class="done is-item"><input type="checkbox" data-tick="{tid}"><span>{inner}</span></label></li>')


def reveal(title, body):
    """Closed box for answer keys. Uses the same look as the stuck box."""
    return (f'<details class="stuck"><summary>{title}</summary><div class="stuck-body">{body}</div></details>')


def note_input(nid, label):
    return (f'<div class="fieldrow"><label for="n-{nid}">{label}</label>'
            f'<input class="noteline" id="n-{nid}" type="text" data-note="{nid}" autocomplete="off"></div>')


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------
def menu(cur, facilitator):
    groups = [("Workshop pages", PARTICIPANT_PAGES)]
    if facilitator:
        groups.append(("Facilitator pages", FACILITATOR_PAGES))
    out = ['<details class="menu"><summary>Pages</summary><nav class="menu-panel" aria-label="All pages">']
    for gname, items in groups:
        out.append(f'<p class="menu-group">{gname}</p>')
        for f, plate, lv, label, tm in items:
            cur_attr = ' aria-current="page"' if f == cur else ""
            t = f'<span class="m-time">{tm}</span>' if tm else ""
            out.append(
                f'<a href="{rel(cur, f)}"{cur_attr}><span class="plate" data-l="{lv}" aria-hidden="true">{plate}</span>'
                f"<span>{esc(label)}</span>{t}</a>"
            )
    out.append("</nav></details>")
    return "".join(out)


def pager(cur, flow):
    if cur not in flow:
        return ""
    i = flow.index(cur)
    parts = []
    if i > 0:
        f = flow[i - 1]
        parts.append(f'<a class="p-prev" href="{rel(cur, f)}"><span><span class="p-hint">Back</span><span class="p-name">{esc(LABEL[f])}</span></span></a>')
    if i < len(flow) - 1:
        f = flow[i + 1]
        parts.append(f'<a class="p-next" href="{rel(cur, f)}"><span><span class="p-hint">Next</span><span class="p-name">{esc(LABEL[f])}</span></span></a>')
    return f'<nav class="pager" aria-label="Back and next">{"".join(parts)}</nav>'


def page(file, title, plate, lv, body, *, desc="", srcs="", has_ticks=False, wide=False, short=None):
    facilitator = file.startswith("facilitator/")
    base = "../" if facilitator else ""
    flow = FLOW_F if facilitator else FLOW_P
    pid = os.path.splitext(os.path.basename(file))[0]
    home = rel(file, "facilitator/index.html" if facilitator else "index.html")
    reset = '<button type="button" id="reset-page">Clear ticks and notes on this page</button>' if has_ticks else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | Bob for IBM i workshop</title>
<meta name="description" content="{esc(desc or title)}">
<link rel="stylesheet" href="{base}assets/workshop.css">
<script>document.documentElement.className+=' js'</script>
</head>
<body data-page="{pid}" data-l="{lv}">
<a class="skip" href="#main">Skip to the page</a>
<header class="bar">
<div class="bar-in">
<a class="bar-home" href="{home}"><span class="plate" aria-hidden="true">{plate}</span><span class="bar-title">{esc(short or title)}</span></a>
<div class="bar-right"><span class="progress" id="progress" hidden></span>{menu(file, facilitator)}</div>
</div>
<div class="stripe"></div>
</header>
<main id="main" class="page{' is-wide' if wide else ''} flow">
{body}
{srcs}
{pager(file, flow)}
</main>
<footer class="foot">
<div class="foot-in">
<p>Made on {SITE_DATE} from IBM documents. Bob changes often. If a screen looks different from these pages, tell your facilitator.</p>
<p><button type="button" id="print-page">Print or save this page as PDF</button></p>
{('<p>' + reset + '</p>') if reset else ''}
</div>
</footer>
<script src="{base}assets/workshop.js"></script>
</body>
</html>
"""


def write_page(file, text):
    path = os.path.join(ROOT, file)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_css():
    """Copy the CSS into the site with fonts embedded, so file:// pages work in every browser."""
    src = open(os.path.join(SITE_DIR, "assets", "workshop.css"), encoding="utf-8").read()
    fdir = os.path.join(SITE_DIR, "assets", "fonts")

    def inline(m):
        name = m.group(1)
        data = base64.b64encode(open(os.path.join(fdir, name), "rb").read()).decode("ascii")
        return f"url(data:font/woff2;base64,{data}) format(\"woff2\")"

    out = re.sub(r"url\(fonts/([A-Za-z0-9\-]+\.woff2)\) format\(\"woff2\"\)", inline, src)
    dst = os.path.join(ROOT, "assets")
    os.makedirs(os.path.join(dst, "fonts"), exist_ok=True)
    open(os.path.join(dst, "workshop.css"), "w", encoding="utf-8", newline="\n").write(out)
    open(os.path.join(dst, "workshop.js"), "w", encoding="utf-8", newline="\n").write(
        open(os.path.join(SITE_DIR, "assets", "workshop.js"), encoding="utf-8").read())
    open(os.path.join(dst, "fonts", "LICENSES.txt"), "w", encoding="utf-8", newline="\n").write(
        open(os.path.join(fdir, "LICENSES.txt"), encoding="utf-8").read())
    return len(out)


L["d_fee"] = RPG.find(r"^     DFEE")
L["if_end1"] = L["if500"] + 3          # last ENDIF of the receipt block
L["ifg_end"] = L["ifg"] + 2            # ENDIF of the Gold block
L["chk_end"] = L["endsr1"]
