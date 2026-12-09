"""Build every page, then check the result.

Run:  python3 -I facilitator/build-tools/site/build.py   (from the project folder)
(-I keeps the current folder off sys.path; the script adds its own folder.)
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import lib  # noqa: E402
import prompts  # noqa: E402
import p_start  # noqa: E402
import p_scenario1  # noqa: E402
import p_scenario2  # noqa: E402
import p_scenario3  # noqa: E402
import p_wrap  # noqa: E402
import p_facilitator  # noqa: E402
from urls import U  # noqa: E402

ROOT = lib.ROOT
problems = []


def build():
    for old in glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "facilitator", "*.html")):
        os.remove(old)
    n = lib.build_css()
    p_start.build()
    p_scenario1.build()
    p_scenario2.build()
    p_scenario3.build()
    p_wrap.build()
    p_facilitator.build()
    print("css bytes (fonts inside):", n)


def pages():
    return sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "facilitator", "*.html")))


def rel(path):
    return os.path.relpath(path, ROOT)


def check_links():
    ids = {}
    for p in pages():
        h = open(p, encoding="utf-8").read()
        ids[p] = set(re.findall(r'\sid="([^"]+)"', h))
    ok_external = {u for u, _ in U.values()}
    ext_seen = set()
    for p in pages():
        h = open(p, encoding="utf-8").read()
        for m in re.finditer(r'(?:href|src)="([^"]+)"', h):
            u = m.group(1)
            if u.startswith(("http://", "https://")):
                ext_seen.add(u)
                if u not in ok_external:
                    problems.append(f"{rel(p)}: external link not in the sources table: {u}")
                continue
            if u.startswith(("mailto:", "data:", "javascript:")):
                continue
            path, _, frag = u.partition("#")
            target = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else p
            if not os.path.exists(target):
                problems.append(f"{rel(p)}: broken link {u}")
            elif frag and target.endswith(".html") and frag not in ids.get(target, set()):
                problems.append(f"{rel(p)}: missing anchor {u}")
    return ext_seen


def check_pages():
    expected = [p[0] for p in lib.ALL_PAGES]
    for e in expected:
        if not os.path.exists(os.path.join(ROOT, e)):
            problems.append(f"missing page {e}")
    for p in pages():
        h = open(p, encoding="utf-8").read()
        name = rel(p)
        ids_all = re.findall(r'\sid="([^"]+)"', h)
        dup = {i for i in ids_all if ids_all.count(i) > 1}
        if dup:
            problems.append(f"{name}: duplicate ids {sorted(dup)}")
        if "<h1>" not in h or h.count("<h1>") != 1:
            problems.append(f"{name}: needs exactly one h1")
        for tick in re.findall(r'data-tick="([^"]+)"', h):
            if re.findall(r'data-tick="([^"]+)"', h).count(tick) > 1:
                problems.append(f"{name}: duplicate tick id {tick}")
                break
        # labels for inputs
        for m in re.finditer(r"<input\b[^>]*>", h):
            tag = m.group(0)
            if 'type="checkbox"' in tag or 'type="text"' in tag:
                if "aria-label" not in tag and "id=" not in tag and "<label" not in h[max(0, m.start() - 160):m.start()]:
                    problems.append(f"{name}: input without a label: {tag[:80]}")
        # steps and minutes
        mins = [int(x) for x in re.findall(r'class="mins">(\d+) min', h)]
        if mins:
            print(f"  {name:36s} steps {len(mins):2d}  minutes {sum(mins):3d}")
        shown = re.sub(r'<div class="code.*?</div>|<pre.*?</pre>', " ", h, flags=re.S)
        for bad in ("TODO", "lorem", "{{", "}}", "None</", ">None<", "undefined"):
            if bad in shown:
                problems.append(f"{name}: contains {bad!r}")


def check_agenda():
    # agenda minutes and per-page step minutes must agree
    want = {"scenario-1-document.html": 30, "scenario-2-explain.html": 25, "scenario-3-javascript.html": 30}
    for f, w in want.items():
        h = open(os.path.join(ROOT, f), encoding="utf-8").read()
        got = sum(int(x) for x in re.findall(r'class="mins">(\d+) min', h))
        if got != w:
            problems.append(f"{f}: step minutes add up to {got}, agenda says {w}")
    h = open(os.path.join(ROOT, "setup.html"), encoding="utf-8").read()
    got = sum(int(x) for x in re.findall(r'class="mins">(\d+) min', h))
    if got != 10:
        problems.append(f"setup.html: step minutes add up to {got}, agenda says 10")
    total = sum(int(re.sub(r"\D", "", a[6])) for a in lib.AGENDA)
    if total != 120:
        problems.append(f"agenda adds up to {total}, not 120")


def check_text():
    """Words and rules for plain English: long sentences, hard words, banned wording."""
    banned = {
        r"\bLANSA\b": "participants pages must not mention LANSA (facilitator pages may)",
        r"\bRDML\b": "no RDML anywhere",
        r"\bleverage\b": "plain word: use",
        r"\butili[sz]e\b": "plain word: use",
        r"\bseamless(ly)?\b": "plain word",
        r"\bin order to\b": "plain word: to",
        r"\bfacilitate\b": "plain word",
        r"\bcomprehensive\b": "plain word",
        r"\brobust\b": "plain word",
        r"\bsubsequent(ly)?\b": "plain word: next, later",
        r"\bhowever\b": "short word: but",
        r"\bfurthermore\b": "plain word: also",
        r"\bmoreover\b": "plain word: also",
        r"\bapproximately\b": "plain word: about",
    }
    for p in pages():
        h = open(p, encoding="utf-8").read()
        name = rel(p)
        body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
        body = re.sub(r'<div class="code.*?</div>|<pre.*?</pre>|<div class="listing.*?</div></div>', " ", body, flags=re.S)
        text = re.sub(r"<[^>]+>", " ", body)
        text = re.sub(r"&[a-z]+;|&#\d+;", " ", text)
        for pat, why in banned.items():
            if pat.startswith(r"\bLANSA") and name.startswith("facilitator"):
                continue
            if re.search(pat, text, re.I):
                problems.append(f"{name}: {why}  [{pat}]")
    return


def reading_stats():
    """Report average sentence length and the longest sentences, for participant pages."""
    out = []
    for p in pages():
        name = rel(p)
        if name.startswith("facilitator"):
            continue
        h = open(p, encoding="utf-8").read()
        h = re.sub(r"<script.*?</script>|<style.*?</style>|<header class=\"bar\".*?</header>|<footer.*?</footer>", " ", h, flags=re.S)
        h = re.sub(r'<div class="code.*?</div>|<pre.*?</pre>|<div class="listing.*?</div>|<table.*?</table>|<details class="sources".*?</details>', " ", h, flags=re.S)
        h = re.sub(r"</(p|li|h\d|dd|dt|div|label)>", ". ", h)
        t = re.sub(r"<[^>]+>", " ", h)
        t = re.sub(r"&[a-z]+;|&#\d+;", " ", t)
        t = re.sub(r"\s+", " ", t)
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if len(s.split()) >= 2]
        words = [len(s.split()) for s in sents]
        if not words:
            continue
        long_ = sorted(zip(words, sents), reverse=True)[:3]
        out.append((name, len(words), sum(words) / len(words), long_))
    return out


def main():
    build()
    probs = prompts.check()
    for p in probs:
        problems.append("prompt: " + p)
    print("pages:")
    check_pages()
    check_agenda()
    check_text()
    ext = check_links()
    print("external links used:", len(ext))
    if problems:
        print("\nPROBLEMS (%d):" % len(problems))
        for x in problems:
            print(" -", x)
    else:
        print("\nALL CHECKS PASSED")
    print("\nreading stats (words per sentence):")
    for name, n, avg, long_ in reading_stats():
        print(f"  {name:36s} sentences {n:4d}  average {avg:4.1f}")
        for w, s in long_[:2]:
            print(f"      {w:3d}w  {s[:110]}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
