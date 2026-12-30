#!/usr/bin/env python3
"""
Selected work as a little Japanese shopping street, for the Nazzioo profile.

Every project is one shop with a lit window, and the last shop is still empty.
Each shop is its own SVG, so in the README each one can link to its own page.
Side by side they make one street: five shops are as wide as the sakura header,
with pixels of the same size.

    python3 tools/build_street.py

writes assets/street/<id>.svg and a smaller-sized twin in assets/street/small/
for phones (two shops in a row). Change this file, not the SVGs.
"""
import math
from pathlib import Path

W, H = 48, 64
BIG, SMALL = 169, 136  # width in the README, in CSS pixels: computer, phone
OUT = Path(__file__).resolve().parent.parent / "assets" / "street"

C = {
    "k": "#1a1338", "n": "#2c2a6b", "b": "#3955a8", "B": "#6890df", "l": "#c6d9fb",
    "w": "#fff8ef", "p": "#f08cb5", "P": "#ffc6db", "d": "#b9487f", "r": "#e0563f",
    "R": "#a83440", "o": "#f27a2a", "O": "#c9561c", "y": "#ffd65a", "Y": "#c49a2a",
    "m": "#8a5a3a", "M": "#5e3a30", "c": "#d9a066", "t": "#3f9f8a", "T": "#25695f",
    "s": "#b9a6f2", "S": "#7a63e6", "g": "#8b87ad",
}
SKY = ["#14123a", "#1f1850", "#33246c", "#533285", "#814391", "#b95c97"]
LIT = ["#e9a94c", "#f6c566", "#ffdc8a", "#ffeab4"]

# what kind of project: board, board edge, cloth, cloth shade
KIND = {
    "panel": ("#22306f", "#4c6fc6", "#3955a8", "#2a4088"),
    "app": ("#3a2672", "#8a74ec", "#6a52cf", "#4f3aa8"),
    "ai": ("#6b2558", "#e0709f", "#c9568c", "#a23f70"),
    "landing": ("#17484f", "#4fae9c", "#2f8577", "#22665d"),
    "let": ("#5e3a30", "#c49a2a", "#c98a3a", "#a56a28"),
}

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def thr(x, y):
    return (BAYER[y % 4][x % 4] + 0.5) / 16


def h01(x, y, s=0):
    n = (x * 374761393 + y * 668265263 + s * 974711) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65536


def ramp(colors, f, x, y, sharp=2.0):
    n = len(colors) - 1
    f = max(0.0, min(1.0, f)) * n
    i = min(int(f), n - 1)
    k = max(0.0, min(1.0, (f - i - 0.5) * sharp + 0.5))
    return colors[i + 1] if k > thr(x, y) else colors[i]


BIG_FONT = {  # 7 rows, for the boards
    "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "B": ["###.", "#..#", "#..#", "###.", "#..#", "#..#", "###."],
    "C": [".##.", "#..#", "#...", "#...", "#...", "#..#", ".##."],
    "D": ["###.", "#..#", "#..#", "#..#", "#..#", "#..#", "###."],
    "E": ["####", "#...", "#...", "###.", "#...", "#...", "####"],
    "F": ["####", "#...", "#...", "###.", "#...", "#...", "#..."],
    "H": ["#..#", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "I": ["#", "#", "#", "#", "#", "#", "#"],
    "K": ["#..#", "#..#", "#.#.", "##..", "#.#.", "#..#", "#..#"],
    "L": ["#..", "#..", "#..", "#..", "#..", "#..", "###"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#..#", "##.#", "##.#", "#.##", "#.##", "#..#", "#..#"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "P": ["###.", "#..#", "#..#", "###.", "#...", "#...", "#..."],
    "Q": [".##.", "#..#", "#..#", "#..#", "#..#", "#.#.", ".#.#"],
    "R": ["###.", "#..#", "#..#", "###.", "#.#.", "#..#", "#..#"],
    "S": [".###", "#...", "#...", ".##.", "...#", "...#", "###."],
    "T": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", ".#."],
    "U": ["#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["####", "...#", "..#.", "..#.", ".#..", "#...", "####"],
    "?": [".##.", "#..#", "...#", "..#.", "..#.", "....", "..#."],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}
TINY = {  # 5 rows, for the cloth over the window
    "A": [".#.", "#.#", "###", "#.#", "#.#"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "G": [".##", "#..", "#.#", "#.#", ".##"],
    "I": ["#", "#", "#", "#", "#"], "K": ["#.#", "#.#", "##.", "#.#", "#.#"],
    "L": ["#..", "#..", "#..", "#..", "###"], "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "O": ["###", "#.#", "#.#", "#.#", "###"], "P": ["##.", "#.#", "##.", "#..", "#.."],
    "S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "W": ["#...#", "#...#", "#.#.#", "#.#.#", ".#.#."], "Y": ["#.#", "#.#", ".#.", ".#.", ".#."],
    "1": [".#.", "##.", ".#.", ".#.", "###"], "3": ["##.", "..#", ".#.", "..#", "##."],
    " ": [".", ".", ".", ".", "."],
}


class Shop:
    def __init__(self, i):
        self.i = i
        self.px = [[None] * W for _ in range(H)]
        self.anim = []

    def put(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[y][x] = C.get(c, c)

    def box(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.put(xx, yy, c)

    def frame(self, x, y, w, h, line, fill):
        self.box(x, y, w, h, line)
        self.box(x + 1, y + 1, w - 2, h - 2, fill)

    def disc(self, cx, cy, r, c, ry=None):
        ry = ry or r
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                if ((x + 0.5 - cx) / r) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1:
                    self.put(x, y, c)

    def sprite(self, rows, x0, y0):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != ".":
                    self.put(x0 + i, y0 + j, ch)

    def text(self, s, y0, font, color, shadow=None):
        gap = 1
        width = sum(len(font[ch][0]) + gap for ch in s) - gap
        x, lit = (W - width) // 2, set()
        for ch in s:
            for j, row in enumerate(font[ch]):
                for i, b in enumerate(row):
                    if b == "#":
                        lit.add((x + i, y0 + j))
            x += len(font[ch][0]) + gap
        if shadow:
            for (lx, ly) in lit:
                self.put(lx, ly + 1, shadow)
        for (lx, ly) in lit:
            self.put(lx, ly, color)

    # animated pieces: cells are (x, y, colour) or (x, y, w, h, colour)
    def move(self, cls, cells, dur=None, delay=None):
        style = "".join([f"animation-duration:{dur}s;" if dur else "", f"animation-delay:{delay}s" if delay else ""])
        body = "".join(
            f'<rect x="{c[0]}" y="{c[1]}" width="{c[2] if len(c) == 5 else 1}" height="{c[3] if len(c) == 5 else 1}" '
            f'fill="{C.get(c[-1], c[-1])}"/>' for c in cells)
        self.anim.append(f'<g class="{cls}"' + (f' style="{style}"' if style else "") + f">{body}</g>")

    def flip(self, a, b, dur=1.0):
        self.move("fa", a, dur)
        self.move("fb", b, dur)

    def cells(self, rows, x0, y0):
        return [(x0 + i, y0 + j, ch) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != "."]


# ---------------------------------------------------------------- the street
def sky(s):
    gx = (s.i % 5) * W  # the sky runs on from shop to shop
    row = s.i // 5
    for y in range(0, 58):
        for x in range(W):
            s.put(x, y, ramp(SKY, y / 26, x + gx, y))
    for y in range(0, 12):
        for x in range(W):
            if h01(x + gx, y, 70 + row) > 0.975:
                s.put(x, y, "l" if h01(x + gx, y, 5) > 0.4 else "y")
    for x in range(W):  # far roofs between the shops
        top = 14 + int(3 * h01((x + gx) // 5, row, 8))
        for y in range(top, 58):
            s.put(x, y, "#241a4e" if y > top else "#3a2a68")


def pavement(s):
    for x in range(W):
        s.put(x, 57, "k")
        for y in range(58, H):
            t = (y - 58) / 5
            reach = 17 + 5 * t  # light from the window, wider and weaker further out
            glow = (1 - 0.62 * t) * min(1.0, (reach - abs(x - 23.5)) / 5)
            if glow > 0.12 + 0.85 * thr(x, y):
                c = "#e8b765" if t < 0.2 else "#c08a86" if t < 0.6 else "#8a5f92"
            else:
                c = "#4a3a78" if y % 3 else "#3a2c66"
                if (x + (6 if (y // 3) % 2 else 0)) % 12 == 0:
                    c = "#3a2c66"
            s.put(x, y, c)


def tiles(s, x0, x1, y, dark, mid, light):
    for x in range(x0, x1 + 1):
        s.put(x, y, light if x % 4 == 1 else dark if x % 4 == 3 else mid)


def roof(s, style, wall):
    dark, mid, light = "#1c1a4a", "#34397f", "#5563b4"
    if style == "gable":
        s.box(4, 9, 40, 7, wall)
        for y in range(2, 14):
            half = int((y - 1) * 1.9)
            for x in range(24 - half, 24 + half):
                edge = min(x - (24 - half), 24 + half - 1 - x)
                s.put(x, y, light if edge < 1 else mid if edge < 3 else wall)
        s.disc(24, 9, 2.6, "y")
        s.disc(24, 9, 1.4, "Y")
    elif style == "kawara":
        for k, y in enumerate(range(3, 13)):
            tiles(s, 9 - k, 38 + k, y, dark, mid, light)
        s.box(9, 2, 30, 2, light)
        s.box(9, 3, 30, 1, dark)
        s.box(7, 1, 3, 3, mid)
        s.box(38, 1, 3, 3, mid)
        s.box(4, 13, 40, 2, wall)
    elif style == "upstairs":
        s.box(4, 3, 40, 11, wall)
        tiles(s, 2, 45, 2, dark, mid, light)
        s.box(3, 1, 42, 1, light)
        for wx in (7, 20, 33):
            s.box(wx - 1, 4, 10, 8, "k")
            for y in range(5, 11):
                for x in range(wx, wx + 8):
                    s.put(x, y, "k" if (x - wx) % 4 == 3 else ramp(LIT, 0.35 + 0.1 * (11 - y), x, y))
    elif style == "curve":
        for x in range(1, 47):
            u = abs(x - 23.5) / 23
            top = int(round(4 + 7 * u ** 1.3 - (2.4 if u > 0.86 else 0)))
            for y in range(top, 14):
                s.put(x, y, light if y == top else mid if y < top + 3 else dark if y == top + 3 else wall)
        s.box(22, 1, 4, 3, "y")
        s.box(22, 3, 4, 1, "Y")
    elif style == "steps":
        for (x, y, w) in ((14, 1, 20), (9, 4, 30), (4, 7, 40)):
            s.box(x, y, w, 15 - y, wall)
            tiles(s, x - 1, x + w, y, dark, mid, light)
        s.disc(24, 8.6, 3, "k")
        s.disc(24, 8.6, 2.2, "w")
        s.put(23, 7, "k")
        s.put(23, 8, "k")
        s.put(24, 8, "k")
    tiles(s, 1, 46, 14, dark, mid, light)
    s.box(1, 15, 46, 1, "k")


def front(s, name, label, kind, style, wall):
    board, edge, cloth, shade = KIND[kind]
    s.box(3, 14, 42, 43, wall)
    roof(s, style, wall)
    s.box(2, 16, 44, 12, "k")
    s.box(2, 16, 44, 11, edge)
    s.box(3, 17, 42, 9, board)
    s.text(name, 18, BIG_FONT, "#fff3d6", "k")
    # the window
    s.box(4, 28, 40, 26, "M")
    for y in range(29, 52):
        for x in range(5, 43):
            f = 1 - math.hypot((x - 23.5) / 26, (y - 36) / 24)
            s.put(x, y, ramp(LIT, 0.15 + f, x, y))
    # the shelf and the wall under it
    s.box(3, 52, 42, 1, "c")
    s.box(3, 53, 42, 1, "m")
    for x in range(3, 45):
        for y in range(54, 57):
            s.put(x, y, "M" if x % 6 else "k")
    s.box(3, 28, 1, 26, "m")
    s.box(44, 28, 1, 26, "M")
    # the cloth with the kind of work on it
    s.box(8, 28, 32, 1, "m")
    for x in range(8, 40):
        for y in range(29, 36):
            slit = x in (15, 16, 31, 32) and y == 35
            if not slit:
                s.put(x, y, shade if y == 35 or x in (15, 31) else cloth)
    s.text(label, 29, TINY, "#fff3d6")


def lanterns(s, color):
    dark, mid, light = {"red": ("R", "r", "#ff8a5c"), "yellow": ("Y", "y", "#fff3c9")}[color]
    for x in (2, 41):
        s.box(x + 1, 28, 3, 1, "k")
        s.box(x, 29, 5, 5, mid)
        s.box(x + 1, 29, 2, 5, light)
        for y in (30, 32):
            s.box(x, y, 5, 1, dark if color == "red" else "#e8bd3a")
        s.box(x + 1, 34, 3, 1, "k")
        s.put(x + 2, 35, "y")
        s.move("glow", [(x + 1, 29, 2, 5, "#fff3c9")], delay=-(s.i * 0.7 + x * 0.05) % 3 - 3)


# ---------------------------------------------------------------- what is in the windows (x 5-42, y 36-51)
def pos(s):
    s.sprite([
        ".....kkkkkkkkkk.....",
        ".....knnnnnnnnk.....",
        ".....knynyynynk.....",
        ".....kkkkkkkkkk.....",
        ".........kk.........",
        "..kkkkkkkkkkkkkkkk..",
        ".kBwBwBwBwBBppppBBk.",
        ".kBBBBBBBBBBppppBBk.",
        ".kBwBwBwBwBBBBBBBBk.",
        "kkkkkkkkkkkkkkkkkkkk",
        "kbbbbbbbbyybbbbbbbbk",
        "kbbbbbbbbbbbbbbbbbbk",
        "kkkkkkkkkkkkkkkkkkkk",
    ], 12, 39)
    s.sprite(["yyyy", "YYYY", "yyyy", "YYYY", "yyyy", "YYYY"], 35, 46)
    s.sprite([".yyyy", ".YYYY"], 34, 44)
    s.frame(6, 40, 5, 12, "g", "w")
    for y in (42, 44, 46):
        s.box(7, y, 3, 1, "g")
    s.box(7, 49, 3, 1, "p")
    s.flip([(18, 41, "y"), (20, 41, "y"), (21, 41, "y"), (23, 41, "y"), (25, 41, "n")],
           [(18, 41, "n"), (20, 41, "y"), (21, 41, "n"), (23, 41, "y"), (25, 41, "y")], 1.6)


def returns(s):
    s.box(13, 41, 22, 11, "k")
    s.box(14, 42, 20, 9, "c")
    s.box(14, 42, 20, 2, "#eec08a")
    s.box(14, 50, 20, 1, "m")
    s.move("bob", s.cells(["..ww.......", ".ww........", "wwwwwwwww..", "wwwwwwwwww.", ".ww.....ww.", "..ww....ww.",
                           ".......www.", "...wwwwww..", "...wwwww..."], 19, 42))
    s.sprite(["kkkkkk", "kppPPk", "kppppk", "kkkkkk"], 36, 48)  # a folded shirt
    s.sprite(["kkkkkk", "kBBllk", "kBBBBk", "kkkkkk"], 36, 45)
    s.sprite(["kkkkkk", "kccwck", "kccwck", "kccwck", "kkkkkk"], 6, 47)


def ripli(s):
    s.box(17, 37, 13, 15, "k")
    s.box(18, 38, 11, 12, "w")
    s.box(18, 38, 11, 2, "p")
    s.box(19, 41, 6, 2, "l")
    s.box(22, 44, 6, 2, "p")
    s.box(19, 47, 7, 2, "l")
    s.box(22, 50, 3, 1, "g")
    heart = [".d.d.", "ddddd", "ddddd", ".ddd.", "..d.."]
    s.move("rise", s.cells(heart, 9, 44), 4)
    s.move("rise", s.cells(heart, 34, 45), 4, -2)
    s.sprite(["kkkkkkkk", "kwwwwwwk", "kwkwkwwk", "kwwwwwwk", "kkkkkkkk", ".kk....."], 32, 38)
    s.sprite(["kkkkkkk", "kPPPPPk", "kPkkkPk", "kPPPPPk", "kkkkkkk", "....kk."], 7, 37)


def visitor(s):
    s.box(8, 41, 21, 11, "k")
    s.box(9, 42, 19, 9, "#d9efc9")
    s.box(9, 48, 19, 3, "#a9d6f0")
    for (x, y) in [(10, 49), (12, 47), (14, 46), (16, 46), (18, 45), (20, 44)]:
        s.put(x, y, "d")
        s.put(x + 1, y, "d")
    s.box(13, 42, 1, 9, "w")
    s.box(9, 44, 11, 1, "w")
    pin = [".rrrr.", "rrrrrr", "rrwwrr", "rrwwrr", "rrrrrr", ".rrrr.", "..rr..", "..rr.."]
    s.move("bob", s.cells(pin, 20, 37))
    s.sprite([".kk.", ".kk.", "kPPk", "kPPk", "kwwk", "kPPk", "kPPk", "kkkk"], 31, 44)
    s.sprite(["..k..", ".kkk.", "ksssk", "kswsk", "ksssk", "kkkkk"], 36, 46)


def selfit_panel(s):
    s.box(8, 37, 25, 13, "k")
    s.box(9, 38, 23, 11, "w")
    s.box(9, 38, 5, 11, "t")
    for y in (40, 42, 44):
        s.box(10, y, 3, 1, "w")
    for k, h in enumerate((3, 5, 4, 7, 6)):
        s.box(16 + k * 3, 48 - h, 2, h, "t" if k != 3 else "o")
    s.box(16, 39, 6, 1, "g")
    s.box(18, 50, 5, 1, "k")
    s.box(15, 51, 11, 1, "k")
    s.sprite([".kk..kk.", "kookkook", "kookkook", "koowwook", "kookkook", "kookkook", ".kk..kk."], 34, 45)
    s.move("grow", [(25, 40, 2, 1, "o"), (28, 41, 2, 1, "t")], 2.4)


def optical(s):
    s.box(7, 37, 11, 15, "k")
    s.box(8, 38, 9, 13, "w")
    s.sprite(["..kkk..", "..k....", "..kk...", "..kkk..", ".......", ".kk.kk.", ".k..k.k", ".......", "k.k.k.k", ".......", "k.k.k.k"], 9, 39)
    glasses = [
        ".kkkkkk....kkkkkk.",
        "kllllllkkkkllllllk",
        "klwllllk..klwllllk",
        "kwlllllk..kwlllllk",
        "kllllllk..kllllllk",
        ".kkkkkk....kkkkkk.",
    ]
    s.sprite(glasses, 21, 39)
    s.box(20, 47, 20, 1, "m")
    s.box(20, 48, 20, 4, "s")
    s.box(20, 51, 20, 1, "S")
    s.sprite([".oo..oo.", "o..oo..o", ".oo..oo."], 26, 48)
    s.move("tw", [(24, 40, 1, 3, "w"), (23, 41, 3, 1, "w")], 3)
    s.move("tw", [(35, 41, 1, 3, "w"), (34, 42, 3, 1, "w")], 3, -1.5)


def callector(s):
    s.sprite([
        "..rrrrrrrrrrrrrr..",
        ".rrrrrrrrrrrrrrrr.",
        "rrrr..rrrrrr..rrrr",
        "rrr...rRRRRr...rrr",
        ".....rrwwwwrr.....",
        "....rrwkwwkwrr....",
        "...rrrwwkkwwrrr...",
        "...rrrwkwwkwrrr...",
        "..rrrrrwwwwrrrrr..",
        "..rrrrrrrrrrrrrr..",
        "..RRRRRRRRRRRRRR..",
    ], 15, 41)
    left = [[(12, 44, 1, 3, "S")], [(10, 42, 1, 7, "S")], [(8, 40, 1, 11, "S")]]
    right = [[(35, 44, 1, 3, "S")], [(37, 42, 1, 7, "S")], [(39, 40, 1, 11, "S")]]
    for k in range(3):
        s.move("wave", left[k] + right[k], 1.8, round(k * 0.3 - 1.8, 1))


def ibolak(s):
    s.box(7, 37, 34, 1, "k")
    s.box(8, 38, 1, 14, "k")
    s.box(39, 38, 1, 14, "k")
    coat = ["...kk...", ".bbkkbb.", "bbbwwbbb", "bbbbbbbb", "bnbbkbnb", "bnbbbbnb", "bnbbkbnb", ".nbbbbn.", ".nbbkbn.", ".nbbbbn.", ".nbbbbn.", "..nnnn.."]
    dress = ["...k....", "..k.k...", "..ppp...", "..ppp...", "..ddd...", ".ppppp..", ".pPppp..", "ppPpppp.", "ppPpppp.", "pPPppPp.", "ddddddd."]
    shirt = ["...kk...", ".wwkkww.", "wwwwwwww", "wwrrrrww", "w.wwww.w", "..rrrr..", "..wwww..", "..rrrr..", "..gggg.."]
    s.sprite(coat, 10, 38)
    s.move("sway", s.cells(dress, 20, 38), 3.4)
    s.sprite(shirt, 29, 38)
    s.sprite(["kkk..", "kSk..", "kkkkk", "kSSSk"], 31, 48)


def selfit(s):
    for y in range(44, 52):
        for x in range(5, 43):
            s.put(x, y, "#3f8fd8" if (x + (y % 4) * 2) % 8 > 1 else "#8fd0f8")
    s.box(5, 43, 38, 1, "w")
    s.sprite(["gwg", "g.g", "gwg", "g.g", "gwg", "g.g", "gwg", "g.g"], 36, 37)
    ring = ["..rrww..", ".rrwwrr.", "ww....rr", "ww....rr", ".rrwwrr.", "..rrww.."]
    s.move("bob", s.cells(ring, 22, 43))
    s.sprite(["..kkk..", ".krwwk.", "krrwwyk", "kbbwyyk", ".kbbyk.", "..kkk.."], 9, 37)
    s.flip([(8, 46, 4, 1, "w"), (33, 48, 5, 1, "w"), (14, 50, 4, 1, "w")],
           [(10, 46, 4, 1, "w"), (31, 48, 5, 1, "w"), (16, 50, 4, 1, "w")], 2)


def eskano(s):
    for y in range(36, 52):
        for x in range(5, 43):
            s.put(x, y, ramp(["k", "#241a5a", "#3a2a86"], (y - 34) / 20, x, y).replace("k", C["k"]))
            if h01(x, y, 44) > 0.955:
                s.put(x, y, "w" if h01(x, y, 45) > 0.5 else "y")
    s.disc(24, 44, 6.2, "S")
    for y in range(37, 52):
        for x in range(17, 31):
            if math.hypot(x + 0.5 - 24, y + 0.5 - 44) <= 6.2:
                q = (x - 24) + (y - 44)
                s.put(x, y, "P" if q < -5 else "p" if q < 0 or (y in (45, 46) and q < 5) else "d")
    for k in range(200):  # the ring
        a = k / 200 * math.tau
        x, y = 24 + math.cos(a) * 12, 44 + math.sin(a) * 2.6 - math.cos(a) * 2.2
        if math.sin(a) > -0.05 or abs(math.cos(a)) > 0.6:
            s.put(int(x), int(y), "y" if math.sin(a) > 0 else "Y")
    s.move("tw", [(10, 39, 1, 3, "w"), (9, 40, 3, 1, "w")], 3)
    s.move("tw", [(37, 46, 1, 3, "y"), (36, 47, 3, 1, "y")], 3, -1.4)
    s.move("fly", [(8, 48, 2, 1, "w"), (10, 47, 1, 3, "r"), (7, 48, 1, 1, "o")], 7)


def ads_bot(s):
    s.sprite([
        "......y......",
        "......k......",
        ".kkkkkkkkkkk.",
        ".kBBBBBBBBBk.",
        "kkBkkkkkkkBkk",
        "kkBkyykyykBkk",
        "kkBkyykyykBkk",
        ".kBkkkkkkkBk.",
        ".kBBBBBBBBBk.",
        ".kkkkkkkkkkk.",
        "...kbbbbbk...",
        "..kkbbwbbkk..",
        ".kBkbbbbbkBk.",
        "...kkkkkkk...",
        "...kk...kk...",
    ], 9, 37)
    plane = ["..........kkk", ".......kkkwwk", "....kkkwwwBk.", ".kkkwwwwBBwk.", "kwwwwwBBwwk..", ".kkkkBwwwwk..", "....kBkkwk...", "....kk..kk..."]
    s.move("bob", s.cells(plane, 28, 37), 3)
    for (x, y) in [(27, 47), (29, 49), (32, 50), (35, 49), (37, 47)]:
        s.put(x, y, "O")
    s.move("blink", [(13, 42, 2, 2, "k"), (16, 42, 2, 2, "k")], 4)


def qr_menu(s):
    s.box(7, 38, 13, 14, "k")
    s.box(8, 39, 11, 12, "w")
    s.sprite(["kkk.k.kkk", "k.k.k.k.k", "kkk.k.kkk", "....k....", "k.kk.kk.k", "...k.k.k.", "kkk.kk.k.", "k.k..k.kk", "kkk.k.k.k"], 9, 41)
    s.sprite([
        "..............mm.",
        "............mm...",
        "..yPPywwygggmm...",
        ".yyyywyywyyyyyyt.",
        "rrrrrrrrrrrrrrrrr",
        "rwrrwrrwrrwrrwrrw",
        ".rrrrrrrrrrrrrrr.",
        "..rrrrrrrrrrrrr..",
        "....RRRRRRRRR....",
    ], 23, 43)
    s.move("steam", [(28, 41, "w"), (29, 40, "w"), (28, 39, "w"), (33, 41, "w"), (34, 40, "w"), (33, 39, "w")], 3)


def maziuc(s):
    s.disc(18, 44, 8, "k")
    s.disc(18, 44, 5.6, "n")
    s.disc(18, 44, 4.6, "k")
    s.disc(18, 44, 2.7, "p")
    s.put(17, 43, "w")
    s.put(18, 44, "w")
    s.flip([(12, 41, 2, 1, "g"), (22, 46, 2, 1, "g")], [(14, 39, 1, 2, "g"), (21, 48, 1, 2, "g")], 0.8)
    s.sprite([  # a podcast mic
        ".kkkk.",
        "kBlBlk",
        "klBlBk",
        "kBlBlk",
        "kyyyyk",
        "kBBBBk",
        ".kkkk.",
        "k.kk.k",
        ".kkkk.",
        "..kk..",
        "..kk..",
        "..kk..",
        "kkkkkk",
    ], 32, 39)
    s.move("rise", [(27, 41, 1, 5, "S"), (28, 41, 1, 1, "S"), (29, 42, 1, 1, "S"), (25, 45, 2, 2, "S")], 4)


def barchian(s):
    s.box(5, 37, 38, 1, "m")  # prints on a line
    for x, a, b in ((7, "#8fd0f8", "t"), (32, "#ffb48f", "S")):
        s.box(x + 3, 37, 2, 2, "r")
        s.box(x, 39, 8, 9, "w")
        s.box(x + 1, 40, 6, 4, a)
        s.box(x + 1, 44, 6, 2, b)
        s.put(x + 5, 41, "y")
    s.sprite([
        "...kkkk.....",
        ".kkkkkkkkkk.",
        "kggggggggrgk",
        "kkkkkkkkkkkk",
        "kkkkllllkkkk",
        "kkklBBBBlkkk",
        "kkklBwBBlkkk",
        "kkklBBBBlkkk",
        "kkkkllllkkkk",
        ".kkkkkkkkkk.",
        "...k.kk.k...",
        "..k..kk..k..",
    ], 18, 40)
    s.move("flash", [(22, 36, 4, 4, "w"), (20, 38, 8, 1, "w"), (23, 35, 2, 6, "w")], 5)


def yours(s):
    s.box(7, 38, 13, 9, "k")
    s.box(8, 39, 11, 7, "w")
    s.sprite(["..rr.rr..", ".rrrrrrr.", ".rrrrrrr.", "..rrrrr..", "...rrr...", "....r...."], 9, 39)
    s.box(13, 47, 1, 5, "m")
    s.box(11, 51, 5, 1, "m")
    fox = [
        ".oo.....oo..",
        ".oPo...oPo..",
        ".ooooooooo..",
        "ooooooooooo.",
        "ookooooookoo",
        "wooookkoooow",
        ".wwwwwwwwww.",
        "...ooooooo..",
        "..ooowwwoo..",
        "..ooowwwooo.",
        "..ooowwwooo.",
        "..kk.ooo.kk.",
    ]
    s.sprite(fox, 23, 40)
    tail_a = ["...ww", "..www", "..ooo", ".ooo.", "ooo..", "oo..."]
    tail_b = ["ww...", "www..", ".ooo.", ".ooo.", "ooo..", "oo..."]
    s.flip(s.cells(tail_a, 34, 45), s.cells(tail_b, 34, 45), 1.8)
    s.move("blink", [(25, 44, "o"), (32, 44, "o")], 4.5)


# id, board, cloth, kind, roof, wall, lanterns, window, title
SHOPS = [
    ("pos", "POS", "PANEL", "panel", "kawara", "#4a3560", "red", pos, "POS, a point of sale: a cash register, a receipt and coins"),
    ("return", "RETURNS", "PANEL", "panel", "steps", "#6b4a63", "yellow", returns, "Returns: a parcel with an arrow back, and folded shirts"),
    ("ripli", "RIPLI", "AI 3 DAYS", "ai", "gable", "#50406f", "red", ripli, "Ripli, Instagram automation in 3 days: a phone with chat bubbles and hearts"),
    ("visitor", "VISITOR", "APP", "app", "upstairs", "#5b3f5c", "yellow", visitor, "Visitor app: a map with a pin, and cosmetics samples"),
    ("selfit-panel", "SELFIT", "PANEL", "panel", "curve", "#4a3560", "red", selfit_panel, "SELFiT panel: a dashboard with bars, and a dumbbell"),
    ("optical", "OPTICAL", "AI 1 WEEK", "ai", "steps", "#5b3f5c", "yellow", optical, "Optical panel, made in 1 week with AI: glasses and an eye chart"),
    ("vui", "CALLECTOR", "LANDING", "landing", "kawara", "#50406f", "red", callector, "Callector, a voice agent: a red telephone, ringing"),
    ("ibolak", "IBOLAK", "LANDING", "landing", "upstairs", "#6b4a63", "yellow", ibolak, "iBolak, a clothing store: a coat, a dress and a shirt on a rail"),
    ("selfit", "SELFIT", "LANDING", "landing", "gable", "#4a3560", "red", selfit, "SELFiT, wellness: a swimming pool with a ring and a ball"),
    ("eskano", "ESKANO", "LANDING", "landing", "curve", "#5b3f5c", "yellow", eskano, "Eskano, the agency as a planet: a pink planet with a golden ring"),
    ("ads-bot", "ADS BOT", "AI 3 DAYS", "ai", "upstairs", "#4a3560", "red", ads_bot, "Telegram ads bot, made in 3 days with AI: a robot and a paper plane"),
    ("qr-menu", "QR MENU", "APP", "app", "curve", "#6b4a63", "yellow", qr_menu, "QR menu for a cafe: a QR code and a hot bowl of noodles"),
    ("music-app", "MAZIUC", "APP", "app", "kawara", "#5b3f5c", "red", maziuc, "Maziuc, a podcast-first music app: a record and a microphone"),
    ("barchian", "BARCHIAN", "LANDING", "landing", "gable", "#50406f", "yellow", barchian, "Barchian, a photographer's portfolio: a camera and two prints"),
    ("yours", "YOURS?", "TO LET", "let", "steps", "#4a3560", "red", yours, "An empty shop, to let: a small orange fox is waiting for your idea"),
]

STYLE = """
g{transform-box:fill-box}
.glow{animation:glow 3s ease-in-out infinite}
@keyframes glow{0%,100%{opacity:.15}50%{opacity:.85}}
.tw{animation:tw 3s ease-in-out infinite}
@keyframes tw{0%,60%,100%{opacity:0}80%{opacity:1}}
.fa{animation:fa 1s steps(1) infinite}
.fb{animation:fb 1s steps(1) infinite}
@keyframes fa{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes fb{0%,49%{opacity:0}50%,100%{opacity:1}}
.bob{animation:bob 2s steps(1) infinite}
@keyframes bob{0%,49%{transform:translateY(0)}50%,100%{transform:translateY(-1px)}}
.sway{animation:sway 3s steps(1) infinite}
@keyframes sway{0%,49%{transform:translateX(0)}50%,100%{transform:translateX(1px)}}
.rise{animation:rise 4s steps(8) infinite}
@keyframes rise{0%{transform:translateY(3px);opacity:0}25%,70%{opacity:1}100%{transform:translateY(-5px);opacity:0}}
.steam{animation:steam 3s steps(4) infinite}
@keyframes steam{0%{transform:translateY(1px);opacity:.2}50%{opacity:1}100%{transform:translateY(-3px);opacity:0}}
.wave{animation:wave 1.8s steps(1) infinite}
@keyframes wave{0%,45%{opacity:1}46%,100%{opacity:.12}}
.grow{animation:tw 2.4s steps(2) infinite}
.fly{animation:fly 7s steps(28) infinite}
@keyframes fly{from{transform:translate(0,0)}to{transform:translate(28px,-10px)}}
.blink{opacity:0;animation:blink 4s steps(1) infinite}
@keyframes blink{0%,93%{opacity:0}94%,99%{opacity:1}}
.flash{opacity:0;animation:flash 5s steps(1) infinite}
@keyframes flash{0%,91%{opacity:0}92%,95%{opacity:.95}96%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.fb,.tw{opacity:0}}
"""


def to_svg(s, title, width):
    by_color = {}
    for y in range(H):
        x = 0
        while x < W:
            c, x0 = s.px[y][x], x
            while x < W and s.px[y][x] == c:
                x += 1
            if c is not None:
                by_color.setdefault(c, []).append(f"M{x0} {y}h{x - x0}v1h-{x - x0}z")
    paths = "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{width}" '
            f'height="{round(width * H / W)}" shape-rendering="crispEdges" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title><style>{STYLE.strip()}</style>{paths}{"".join(s.anim)}</svg>\n')


def main():
    (OUT / "small").mkdir(parents=True, exist_ok=True)
    total = 0
    for i, (sid, name, label, kind, style, wall, lamp, window, title) in enumerate(SHOPS):
        s = Shop(i)
        sky(s)
        pavement(s)
        front(s, name, label, kind, style, wall)
        window(s)
        lanterns(s, lamp)
        for folder, width in ((OUT, BIG), (OUT / "small", SMALL)):
            f = folder / f"{sid}.svg"
            f.write_text(to_svg(s, title, width))
            total += f.stat().st_size
    print(f"wrote {len(SHOPS)} shops, twice, to {OUT} ({total / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
