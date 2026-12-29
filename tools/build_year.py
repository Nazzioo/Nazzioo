#!/usr/bin/env python3
"""
My year on GitHub as pixel art, in blue and violet, with the fox running along the top.

The squares are the real ones from GitHub's own contribution calendar, as every
visitor sees it. Writes two animated SVGs: assets/year.svg with the whole year, and
assets/year-small.svg with the latest months for phones. A GitHub Action runs this
every day (.github/workflows/year.yml).

    GITHUB_TOKEN=... python3 tools/build_year.py
    python3 tools/build_year.py calendar.json out-folder   # from a saved calendar
"""
import json
import os
import random
import sys
import urllib.request
from datetime import date
from pathlib import Path

USER = "Nazzioo"
HERE = Path(__file__).resolve().parent
FOX = json.loads((HERE / "fox.json").read_text())
LETTERS = json.loads((HERE / "letters.json").read_text())
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
SHADES = ["#1f2768", "#3a52cc", "#6c6cf6", "#a470fb", "#d8bcff"]  # a quiet day to a full one
STEP = 13  # a square of 10 and a gap of 3
LOOP, SIT, OFF = 20, 0.25, 0.34  # seconds; the fox sits on today until SIT, is gone by OFF, then runs through the year


def fetch():
    query = """query($u: String!) { user(login: $u) { contributionsCollection { contributionCalendar {
      totalContributions weeks { contributionDays { date contributionLevel } } } } } }"""
    ask = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": {"u": USER}}).encode(),
        {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": USER},
    )
    with urllib.request.urlopen(ask, timeout=30) as r:
        answer = json.load(r)
    if answer.get("errors"):
        sys.exit(f"GitHub said no: {answer['errors']}")
    return answer["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def squares(pixels):
    """{(x, y)} as one path, a rectangle for every run of pixels in a row."""
    out, done = [], set()
    for x, y in sorted(pixels, key=lambda p: (p[1], p[0])):
        if (x, y) in done:
            continue
        w = 1
        while (x + w, y) in pixels:
            w += 1
        done.update((x + i, y) for i in range(w))
        out.append(f"M{x} {y}h{w}v1h-{w}z")
    return "".join(out)


def sprite(rows):
    by = {}
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c != ".":
                by.setdefault(c, set()).add((x, y))
    return "".join(f'<path fill="{FOX["colours"][c]}" d="{squares(p)}"/>' for c, p in by.items())


def text(words, x, y, k, colour, right=False):
    pixels, at = set(), 0
    for ch in words:
        if ch == " ":
            at += 4
            continue
        rows = LETTERS[ch].split()
        pixels |= {(at + i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == "#"}
        at += max(map(len, rows)) + 1
    if right:
        x -= (at - 1) * k
    return f'<path fill="{colour}" transform="translate({x} {y}) scale({k})" d="{squares(pixels)}"/>'


def square(x, y):
    return f"M{x + 1} {y}h8v1h1v8h-1v1h-8v-1h-1v-8h1z"


def draw(calendar, count, side, lines):
    weeks = calendar["weeks"][-count:]
    total = calendar["totalContributions"]
    width = side * 2 + count * STEP - 3
    top = 62 + 20 * len(lines)
    foot = top + 7 * STEP - 3
    height = foot + (40 if count > 40 else 28)
    end = side + (count - 1) * STEP + 10 - 21  # the fox sits on this week's square
    speed = (end + 50) / (LOOP * (1 - OFF))
    lines = [l.replace("#", f"{total:,}") for l in lines]
    name = f"{total:,} contributions in the last year, as blue and violet squares with a fox running along the top"

    css = f"""
.go{{animation:go {LOOP}s linear infinite}}
@keyframes go{{0%,{SIT:.0%}{{transform:translateX({end - 9}px)}}{OFF - 0.0001:.2%}{{transform:translateX({width + 10}px)}}{OFF:.0%}{{transform:translateX(-50px)}}100%{{transform:translateX({end - 9}px)}}}}
.run{{opacity:0;animation:run {LOOP}s steps(1) infinite}}
@keyframes run{{0%{{opacity:0}}{SIT:.0%},100%{{opacity:1}}}}
.sit{{animation:sit {LOOP}s steps(1) infinite}}
@keyframes sit{{0%{{opacity:1}}{SIT:.0%},100%{{opacity:0}}}}
.r{{opacity:0;animation:r .72s steps(1) infinite}}
@keyframes r{{0%{{opacity:1}}12.5%,100%{{opacity:0}}}}
.t{{opacity:0;animation:t 1.6s steps(1) infinite}}
.t0{{opacity:1}}
@keyframes t{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
.w{{animation:w {LOOP}s ease-out infinite}}
@keyframes w{{0%{{transform:none}}.9%{{transform:translateY(-4px)}}2.6%,100%{{transform:none}}}}
.s{{animation:s 4s ease-in-out infinite}}
@keyframes s{{0%,100%{{opacity:.25}}50%{{opacity:.9}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}"""

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" shape-rendering="crispEdges" role="img" aria-labelledby="n">',
        f'<title id="n">{name}</title><style>{css}</style>',
        '<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#0a0d38"/><stop offset="1" stop-color="#1a1c66"/></linearGradient></defs>',
        f'<path fill="url(#g)" d="M6 0H{width - 6}V2h2V4h2V6h2V{height - 6}h-2v2h-2v2h-2v2H6v-2H4v-2H2v-2H0V6H2V4H4V2H6z"/>',
    ]

    rng = random.Random(2027)
    for i in range(count):
        x, y = rng.randrange(8, width - 8), rng.randrange(6, top - 8)
        if y > 26 + 20 * len(lines) or side + 340 < x < width - side - 34:
            out.append(f'<path class="s" style="animation-delay:-{rng.random() * 4:.1f}s" fill="#aab4ff" d="M{x} {y}h2v2h-2z"/>')
    mx, my = width - side - 12, 27  # a moon in the corner
    disc = {(x, y) for x in range(-12, 13) for y in range(-12, 13) if x * x + y * y < 150}
    bite = {(x, y) for x, y in disc if (x + 6) ** 2 + (y + 4) ** 2 < 112}
    out.append(f'<path fill="#e6dcff" transform="translate({mx} {my})" d="{squares(disc - bite)}"/>')
    for i, l in enumerate(lines):
        out.append(text(l, side, 20 + 20 * i, 2, "#ffffff"))

    last = None
    for i, week in enumerate(weeks):
        x, by = side + i * STEP, {}
        for d in week["contributionDays"]:
            day = date.fromisoformat(d["date"])
            by.setdefault(LEVELS.index(d["contributionLevel"]), []).append((day.weekday() + 1) % 7)
        cells = "".join(f'<path fill="{SHADES[n]}" d="{"".join(square(x, top + r * STEP) for r in rows)}"/>' for n, rows in sorted(by.items()))
        if 4 in by:  # the fullest days shine a little
            cells += f'<path fill="#fff" d="{"".join(f"M{x + 2} {top + r * STEP + 2}h3v1h-2v2h-1z" for r in by[4])}"/>'
        wait = LOOP * OFF + (x + 56) / speed - LOOP  # just behind the tail
        out.append(f'<g class="w" style="animation-delay:{wait:.2f}s">{cells}</g>')
        month = date.fromisoformat(week["contributionDays"][0]["date"])
        if month.month != last and (last is not None or month.day < 15) and i < count - 2:
            out.append(text(month.strftime("%b"), x, foot + 7, 1, "#b9c1ff"))
        last = month.month

    if count > 40:  # Less to More, under the squares on the right
        x, y = width - side, foot + 24
        out.append(text("More", x, y, 1, "#b9c1ff", right=True))
        for n in range(5):
            out.append(f'<path fill="{SHADES[n]}" d="{square(x - 95 + n * STEP, y - 1)}"/>')
        out.append(text("Less", x - 101, y, 1, "#b9c1ff", right=True))
    ground = top - 25
    run = "".join(f'<g class="r" style="animation-delay:{i * 0.09 - 0.72:.2f}s">{sprite(f)}</g>' for i, f in enumerate(FOX["run"]))
    sit = "".join(f'<g class="t{" t0" if not i else ""}" style="animation-delay:{i * 0.4 - 1.6:.1f}s">{sprite(f)}</g>' for i, f in enumerate(FOX["sit"]))
    out.append(f'<g class="go"><g class="run" transform="translate(0 {ground})">{run}</g></g>')
    out.append(f'<g class="sit" transform="translate({end} {ground})">{sit}</g></svg>')
    return "\n".join(o for o in out if o)


if __name__ == "__main__":
    calendar = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else fetch()
    folder = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / "assets"
    (folder / "year.svg").write_text(draw(calendar, len(calendar["weeks"]), 28, ["# contributions in the last year"]))
    (folder / "year-small.svg").write_text(draw(calendar, 24, 20, ["# contributions", "in the last year"]))
    print(calendar["totalContributions"], "contributions", *(f"{p.name} {p.stat().st_size // 1024} KB" for p in sorted(folder.glob("year*.svg"))))
