"""Annotated tutorial screenshots, one image per language.

House style (CONTRIBUTING.md, « Images et captures ») : a yellow « Step N »
pill and a title, the real screen captured at DPR 2, a thin blue ring round
each thing to look at, and an ARROW to it from its note. The notes stand in
the margins, never on the screen; an arrow takes the emptiest way it finds, so
it does not run over the words. One file per language: name.fr.webp,
name.nl.webp, name.webp (English), picked by Sphinx through
`figure_language_filename`.

Everything drawn is sized for the width the site shows a picture at
(`DISPLAY`): a note reads the same on a whole screen and on a detail. The
SCREEN shrinks with its width: at 1080 pixels, its words still read in the page;
at 1366 with notes beside it, they do not (5 pixels high). So shoot in a window
of 1080, and let the layout work: it chooses the side of each note so that the
screen stays large and the arrows run over few words.

Usage, from a script run with the docs venv (Playwright lives there only):

    from tutorial_shot import Studio, Note

    def settings(page):
        page.goto(studio.url("/odoo/settings#healthcare_accommodation_billing"))
        block = page.locator("#billing_auto_invoice_settings")
        return {"clip": block, "marks": [(block.locator("text=...").first, "top")]}

    with Studio("http://localhost:8075", sid, out_dir) as studio:
        studio.shoot("depart-reglage", settings, step=1,
                     title={"fr": "...", "nl": "...", "en": "..."},
                     notes=[Note(fr=("Titre", "Une phrase."), nl=(...), en=(...))])

Phone screens (the WideCare app, `/app`): `Studio(..., phone=True)` opens a
440 px wide touch viewport at DPR 3; the notes then stand at its two sides.

The session id comes from a session minted server side (admin of a local test
base): no password is ever typed. The scene function is called once per
language, after the user's language has been switched; it navigates, prepares
the screen and returns the region to capture (`clip`, a locator or a
{x, y, width, height} box in CSS pixels) and the marks to point at, one per
note. A mark is a locator or a box, alone or in a tuple with the side one would
like its note on: "top", "bottom", "left", "right"; a wish, followed when it
costs little, or an order: "top!". `None` in place of a mark: a note without arrow. The notes are
numbered as one reads the picture; `"ordered": True` keeps the order given, for
the steps of a window.
"""
import base64
import io
import json
import urllib.request
from dataclasses import dataclass, field
from itertools import combinations, permutations, product
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright

LANGS = {"fr": "fr_BE", "nl": "nl_BE", "en": "en_US"}
STEP_WORD = {"fr": "Étape", "nl": "Stap", "en": "Step"}
SUFFIX = {"fr": ".fr", "nl": ".nl", "en": ""}

BLUE = "#0F43FF"
INK = "#1B2733"
GREY = "#4A5568"
PAGE_BG = "#F6F8FD"


DISPLAY = 790          # how wide the site shows a picture, in CSS pixels
# In pixels of the picture as shown: the outer margin, the room of an arrow
# beside the screen and above it, a side column, the widest note.
PAD, GAP, RISE, COL, CARD = 18, 40, 34, 176, 300
SIDES = ("top", "left", "right", "bottom")
READ = {"top": 0, "left": 1, "right": 1, "bottom": 2}      # the order one reads the sides in
LETTERS, GOAL = 13, 8.6                                     # a word of the screen, and how high it should stay in the page


@dataclass
class Note:
    fr: tuple
    nl: tuple
    en: tuple

    def text(self, lang):
        return getattr(self, lang)


@dataclass
class Shot:
    png: bytes
    width: float          # CSS pixels
    height: float
    marks: list = field(default_factory=list)   # (x, y, w, h, side) or None
    ordered: bool = False                        # the notes keep the numbers given


def _css(u, full):
    """Sizes are given as the reader sees them, then scaled by `u`."""
    def px(v):
        return f"{v * u:.2f}px"
    return f"""
    * {{ box-sizing: border-box; }}
    body {{ margin:0; background:{PAGE_BG}; font-family:"Segoe UI", system-ui, sans-serif; }}
    .wrap {{ position:relative; width:{full}px; background:{PAGE_BG}; overflow:hidden; }}
    .head {{ position:absolute; left:{px(PAD)}; right:{px(PAD)}; top:{px(PAD)}; display:flex; align-items:center; gap:{px(10)}; }}
    .step {{ background:#FDF0C4; border:{px(1)} solid #FBBC05; color:{INK}; border-radius:999px;
             padding:{px(2.5)} {px(11)}; font-weight:600; font-size:{px(13.5)}; white-space:nowrap; }}
    .title {{ color:{INK}; font-weight:700; font-size:{px(18)}; line-height:1.2; }}
    .screen {{ position:absolute; background:#fff; border-radius:{px(6)};
               box-shadow:0 0 0 {px(.6)} rgba(11,31,77,.10), 0 {px(3)} {px(12)} rgba(11,31,77,.08); }}
    .screen img {{ width:100%; height:100%; border-radius:{px(6)}; display:block; }}
    .card {{ position:absolute; background:#fff; border-radius:{px(8)}; border:{px(1)} solid rgba(15,67,255,.28);
             padding:{px(8)} {px(11)}; display:flex; gap:{px(8)}; box-shadow:0 {px(1)} {px(3)} rgba(11,31,77,.07); }}
    .num {{ flex:none; width:{px(19)}; height:{px(19)}; border-radius:50%; background:{BLUE}; color:#fff; font-weight:700;
            font-size:{px(11.5)}; display:flex; align-items:center; justify-content:center; margin-top:{px(.5)}; }}
    .ct {{ color:{INK}; font-weight:700; font-size:{px(14)}; line-height:1.3; }}
    .cx {{ color:{GREY}; font-size:{px(12.5)}; line-height:1.4; margin-top:{px(1.5)}; }}
    svg {{ position:absolute; left:0; top:0; }}
    """


def _scale(w, cols):
    """How many screen pixels go in one pixel of the page, with `cols` columns of notes beside the screen."""
    return w / 300 if w <= 480 else max(1.0, w / (DISPLAY - 2 * PAD - cols * (COL + GAP)))


def _facing(ink, mark, side):
    """The best place along a mark for a straight arrow from this side: the
    price of what it runs over, and that place."""
    h, w = ink.shape
    x, y, mw, mh = (int(v) for v in mark[:4])
    span, start = (mw, x) if side in ("top", "bottom") else (mh, y)
    found = []
    for f in np.linspace(.06, .94, 23):
        at = start + span * f
        c, r = int(np.clip(at, 0, w - 1)), int(np.clip(at, 0, h - 1))
        line = {"top": ink[:max(y, 0), c], "bottom": ink[y + mh:, c], "left": ink[r, :max(x, 0)], "right": ink[r, x + mw:]}[side]
        found.append((float(line.sum() * 5 + len(line) * .35 + abs(f - .5) * span * .06), at))
    return min(found)


def _sides(ink, w, h, marks, ordered):
    """The side each note stands on. Beside a phone: the nearest, in turn.
    Around a wide screen: all of them together, for a screen that stays large
    and arrows that run over few words."""
    if w < 480:
        sides = []
        for m in marks:
            near = "left" if m and m[0] + m[2] / 2 < w / 2 - 20 else "right"
            other = "right" if near == "left" else "left"
            sides.append(m[4].rstrip("!") if m and m[4] else other if sides.count(near) > sides.count(other) else near)
        return sides

    drawn = [m for m in marks if m]
    ways = [{side: _facing(ink, m, side)[0] for side in SIDES} for m in drawn]
    best, cheap = [], None
    for sides in product(SIDES, repeat=len(drawn)):
        if {"left", "right"} <= set(sides):
            continue
        u = _scale(w, ("left" in sides) + ("right" in sides))
        cost = sum(v[side] for v, side in zip(ways, sides)) / u + 170 * max(0, GOAL - LETTERS / u) ** 1.3
        cost += sum({4: 120, 5: 400, 6: 900}.get(sides.count(v), 10 if sides.count(v) == 3 else 0) for v in ("top", "bottom"))
        cost += sum(9000 if m[4][-1] == "!" else 14 for m, side in zip(drawn, sides) if m[4] and m[4].rstrip("!") != side)
        if ordered:
            cost += 25 * sum(1 for a, b in combinations(sides, 2) if READ[a] > READ[b])
        if cheap is None or cost < cheap:
            best, cheap = sides, cost
    turn = iter(best)
    return [next(turn) if m else "bottom" for m in marks]


def _spread(at, sizes, low, high, gap, order):
    """Slide notes along their side, in this order, until none overlaps, as
    near as possible to where each wanted to be."""
    out = list(at)
    edge = low
    for i in order:
        out[i] = max(out[i], edge)
        edge = out[i] + sizes[i] + gap
    edge = high
    for i in reversed(order):
        out[i] = min(out[i], edge - sizes[i])
        edge = out[i] - gap
    short = low - out[order[0]]           # a column taller than its screen
    return [v + short for v in out] if short > 0 else out


def _ink(png, w, h):
    """How busy each pixel of the screen is, 0 to 1: words and icons are dear,
    blanks are free. Spread a little: an arrow keeps off the letters."""
    img = Image.open(io.BytesIO(png)).convert("L").resize((max(2, round(w)), max(2, round(h))))
    a = np.asarray(img, dtype=float)
    g = np.abs(np.diff(a, axis=1, append=a[:, -1:])) + np.abs(np.diff(a, axis=0, append=a[-1:, :]))
    busy = Image.fromarray(np.uint8(np.clip(g * 2.2, 0, 255))).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.BoxBlur(3))
    return np.asarray(busy, dtype=float) / 255


def _route(card, rings, mine, ink, x0, y0, u, taken, tries, aim):
    """The way from a note to the ring it points at, and its price: of a few
    hundred curves, the one that runs over the least of the screen."""
    ring, others = rings[mine], [r for j, r in enumerate(rings) if r and j != mine]
    out = np.array({"top": (0, 1), "bottom": (0, -1), "left": (1, 0), "right": (-1, 0)}[card["side"]], dtype=float)
    f = np.linspace(.05, .95, tries)
    if out[0] == 0:
        leave = np.append(f, np.clip((aim - card["x"]) / card["w"], .05, .95))          # and right above its aim
        starts = np.stack([card["x"] + card["w"] * leave, np.full(tries + 1, card["y"] + (card["h"] if out[1] > 0 else 0))], 1)
    else:
        leave = np.append(f, np.clip(((aim - card["y"]) / card["h"] - .2) / .6, .05, .95))
        starts = np.stack([np.full(tries + 1, card["x"] + (card["w"] if out[0] > 0 else 0)), card["y"] + card["h"] * (.2 + .6 * leave)], 1)
    rx, ry, rw, rh = ring
    ends = [((rx + rw * v, ry), (0, 1)) for v in f] + [((rx + rw * v, ry + rh), (0, -1)) for v in f] \
        + [((rx, ry + rh * v), (1, 0)) for v in f] + [((rx + rw, ry + rh * v), (-1, 0)) for v in f] \
        + [({"top": (aim, ry), "bottom": (aim, ry + rh), "left": (rx, aim), "right": (rx + rw, aim)}[card["side"]], tuple(out))]
    a, tip, into, bend, aside = [], [], [], [], []
    for n, p0 in enumerate(starts):
        for p3, way in ends:
            d = np.array(p3) - p0
            if np.hypot(*d) > 14 * u and np.dot(d, way) > .15 * np.hypot(*d):     # else it comes from inside
                for v in (.28, .42, .6):
                    a.append(p0), tip.append(p3), into.append(way), bend.append(v), aside.append(abs(leave[n] - .5))
    if not a:
        return np.linspace(starts[tries // 2], np.array([rx + rw / 2, ry + rh / 2]), 70), 1e6
    a, tip, into = (np.array(v, dtype=float)[:, None, :] for v in (a, tip, into))
    pull = np.linalg.norm(tip - a, axis=2, keepdims=True) * np.array(bend)[:, None, None]
    t = np.linspace(0, 1, 70)[None, :, None]
    pts = (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * (a + out * pull) + 3 * (1 - t) * t ** 2 * (tip - into * pull) + t ** 3 * tip
    step = np.diff(pts, axis=1)
    length = np.linalg.norm(step, axis=2).sum(1)
    x, y = pts[..., 0], pts[..., 1]

    ix, iy = np.round(x - x0).astype(int), np.round(y - y0).astype(int)
    on = (ix >= 0) & (iy >= 0) & (ix < ink.shape[1]) & (iy < ink.shape[0])
    busy = np.where(on, ink[iy.clip(0, ink.shape[0] - 1), ix.clip(0, ink.shape[1] - 1)], 0).mean(1)

    def over(box, points=slice(None)):
        bx, by, bw, bh = box
        return ((x[:, points] > bx) & (x[:, points] < bx + bw) & (y[:, points] > by) & (y[:, points] < by + bh)).mean(1)

    cost = length * (.55 + 5 * busy + 8 * over(ring, slice(None, -1)) + sum(3 * over(v) for v in others))
    cost += np.abs(np.diff(np.unwrap(np.arctan2(step[..., 1], step[..., 0]), axis=1), axis=1)).sum(1) * 26 * u
    cost += np.array(aside) * 12 * u
    for other in taken:
        gap = np.hypot(x[:, ::2, None] - other[None, None, ::2, 0], y[:, ::2, None] - other[None, None, ::2, 1]).min((1, 2))
        cost += np.where(gap < 7 * u, 400 * u, 0)
    n = int(np.argmin(cost))
    return pts[n], float(cost[n])


def _arrow(pts, u):
    """A blue line on a white edge, which reads over any colour of the screen."""
    size, half = 11 * u, 5.4 * u
    tip = pts[-1]
    back = next((p for p in pts[::-1] if np.hypot(*(p - tip)) >= size * .9), pts[0])
    d = (tip - back) / (np.hypot(*(tip - back)) or 1)
    base, n = tip - d * size, np.array([-d[1], d[0]])
    keep = [p for p in pts if np.dot(tip - p, d) > size * .8] or [pts[0]]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in [*keep, base + d * u])
    head = " ".join(f"{x:.1f},{y:.1f}" for x, y in (tip, base + n * half, base + d * size * .18, base - n * half))
    return (f'<g stroke-linecap="round" stroke-linejoin="round"><path d="{line}" fill="none" stroke="#fff" stroke-width="{6 * u:.2f}"/>'
            f'<polygon points="{head}" fill="#fff" stroke="#fff" stroke-width="{4 * u:.2f}"/>'
            f'<path d="{line}" fill="none" stroke="{BLUE}" stroke-width="{2.4 * u:.2f}"/>'
            f'<polygon points="{head}" fill="{BLUE}" stroke="{BLUE}" stroke-width="{.8 * u:.2f}"/>'
            f'<circle cx="{pts[0][0]:.1f}" cy="{pts[0][1]:.1f}" r="{3.2 * u:.2f}" fill="{BLUE}" stroke="#fff" stroke-width="{1.2 * u:.2f}"/></g>')


class Studio:
    def __init__(self, base, sid, out_dir, width=1680, height=1050, langs=("fr", "nl", "en"), uid=2,
                 phone=False):
        self.base = base.rstrip("/")
        self.sid = sid
        self.out = Path(out_dir)
        self.phone = phone
        self.size = (440, 956) if phone else (width, height)
        self.dpr = 3 if phone else 2
        self.langs = langs
        self.uid = uid   # the user the session belongs to: its language is switched
        self.errors = []

    # -- browser ---------------------------------------------------------------

    def __enter__(self):
        self._pw = sync_playwright().start()
        self.browser = self._pw.chromium.launch()
        host = self.base.split("//", 1)[1].split(":")[0].split("/")[0]
        extra = {}
        if self.phone:
            extra = {"is_mobile": True, "has_touch": True, "user_agent": (
                "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36")}
        self.ctx = self.browser.new_context(
            viewport={"width": self.size[0], "height": self.size[1]},
            device_scale_factor=self.dpr, service_workers="block", **extra)
        self.ctx.add_cookies([{"name": "session_id", "value": self.sid,
                               "domain": host, "path": "/"}])
        self.page = self.ctx.new_page()
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        # The composer renders the final card in a page of its own.
        self.composer = self.ctx.new_page()
        return self

    def __exit__(self, *exc):
        self.browser.close()
        self._pw.stop()

    def url(self, path):
        return self.base + path

    def rpc(self, model, method, args, kwargs=None):
        """call_kw with the same session cookie as the browser."""
        payload = {"jsonrpc": "2.0", "method": "call", "params": {
            "model": model, "method": method, "args": args, "kwargs": kwargs or {}}}
        req = urllib.request.Request(
            # Windows tries the IPv6 localhost first and waits 21 s: straight to the other.
            self.url("/web/dataset/call_kw").replace("//localhost", "//127.0.0.1"), data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json", "Cookie": f"session_id={self.sid}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            res = json.loads(r.read())
        if res.get("error"):
            raise RuntimeError(json.dumps(res["error"])[:800])
        return res.get("result")

    def set_lang(self, lang):
        self.rpc("res.users", "write", [[self.uid], {"lang": LANGS[lang]}])

    def settle(self, ms=600):
        """Wait for the web client to be idle (no spinner, no pending RPC)."""
        p = self.page
        try:
            p.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        p.wait_for_timeout(ms)

    # -- capture ---------------------------------------------------------------

    def _capture(self, scene_result, pad=0):
        p = self.page
        clip = scene_result["clip"]
        if isinstance(clip, (list, tuple)):
            # Union of several locators (a block title and its settings, say).
            clip[0].scroll_into_view_if_needed()
            bs = [c.bounding_box() for c in clip]
            x0 = min(b["x"] for b in bs); y0 = min(b["y"] for b in bs)
            x1 = max(b["x"] + b["width"] for b in bs); y1 = max(b["y"] + b["height"] for b in bs)
            box = {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}
        elif hasattr(clip, "bounding_box"):
            clip.scroll_into_view_if_needed()
            box = clip.bounding_box()
        else:
            box = dict(clip)
        if not box:
            raise RuntimeError("clip region not visible")
        box = {"x": max(0, box["x"] - pad), "y": max(0, box["y"] - pad),
               "width": box["width"] + 2 * pad, "height": box["height"] + 2 * pad}
        low = p.viewport_size["height"] if p.viewport_size else 0
        if low and box["y"] + box["height"] > low + 1:       # nothing is drawn below the window
            print(f"LOOK, cut at the bottom of the window: {box['y'] + box['height'] - low:.0f} px", flush=True)
            box["height"] = low - box["y"]
        marks = []
        for i, m in enumerate(scene_result.get("marks", []), 1):
            m = m if isinstance(m, (tuple, list)) else (m,)
            if m[0] is None:
                marks.append(None)
                continue
            side = next((v for v in m[1:] if v.rstrip("!") in SIDES), None)
            b = m[0].bounding_box() if hasattr(m[0], "bounding_box") else dict(m[0])
            if not b:
                raise RuntimeError(f"mark {i} not visible")
            marks.append((b["x"] - box["x"], b["y"] - box["y"], b["width"], b["height"], side))
        png = p.screenshot(clip=box, animations="disabled", caret="hide")
        return Shot(png, box["width"], box["height"], marks, scene_result.get("ordered", False))

    # -- composition -------------------------------------------------------------

    def _compose(self, shot, step, title, notes, lang):
        """The picture: header, notes in the margins, screen, rings, arrows."""
        c = self.composer
        w, h = shot.width, shot.height
        ink = _ink(shot.png, w, h)
        marks = list(shot.marks) + [None] * (len(notes) - len(shot.marks))
        sides = _sides(ink, w, h, marks, shot.ordered)
        cols = ("left" in sides) + ("right" in sides)
        # `u`: one pixel of the picture AS THE SITE SHOWS IT, in screen pixels.
        u = _scale(w, cols)
        full = DISPLAY * u
        col = (full - w - 2 * PAD * u) / max(cols, 1) - GAP * u if cols else 0
        x0 = PAD * u + (col + GAP * u if "left" in sides else 0) if cols else (full - w) / 2

        # The widths first; the browser then says how high each note is.
        cards = []
        for note, side in zip(notes, sides):
            row = [k for k, v in enumerate(sides) if v == side]
            if side in ("left", "right"):
                width = min(col, 230 * u)
            else:
                width = min(CARD * u, (full - 2 * PAD * u - (len(row) - 1) * 14 * u) / len(row))
            t, txt = note.text(lang)
            body = f'<div class="cx">{txt}</div>' if txt else ""
            cards.append({"side": side, "w": width, "html":
                          f'<div class="num">#</div><div><div class="ct">{t}</div>{body}</div>'})
        head = (f'<div class="step">{STEP_WORD[lang]} {step}</div>' if step else "") + f'<div class="title">{title[lang]}</div>'
        css = _css(u, full)
        c.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="wrap">'
                      f'<div class="head">{head}</div>' + "".join(
                          f'<div class="card" style="width:max-content;max-width:{k["w"]}px">{k["html"]}</div>' for k in cards) + "</div></body></html>")
        head_h, sizes = c.evaluate("""() => [document.querySelector('.head').getBoundingClientRect().height,
            [...document.querySelectorAll('.card')].map((e) => { const b = e.getBoundingClientRect(); return [Math.ceil(b.width) + 1, b.height]; })]""")
        for k, (wide, high) in zip(cards, sizes):
            k["w"], k["h"] = wide, high

        row_h = {v: max([k["h"] for k in cards if k["side"] == v] or [0]) for v in ("top", "bottom")}
        y0 = PAD * u + head_h + 16 * u + (row_h["top"] + RISE * u if row_h["top"] else 0)
        ring = 4 + 0.9 * u
        rings = [m and (x0 + m[0] - ring, y0 + m[1] - ring, m[2] + 2 * ring, m[3] + 2 * ring) for m in marks]
        ways = self._place(cards, marks, rings, (x0, y0, w, h), (PAD * u, full - PAD * u), ink, u, shot.ordered)
        # 1, 2, 3 as one reads: along the top, down the sides, along the bottom.
        read = list(cards) if shot.ordered else sorted(cards, key=lambda k: (READ[k["side"]], k["y"] if k["side"] in ("left", "right") else k["x"]))
        for n, k in enumerate(read, 1):
            k["html"] = k["html"].replace('"num">#<', f'"num">{n}<')
        foot = max([y0 + h] + [k["y"] + k["h"] for k in cards]) + PAD * u
        svg = [f'<rect x="{r[0]:.1f}" y="{r[1]:.1f}" width="{r[2]:.1f}" height="{r[3]:.1f}" rx="{6 * u:.1f}" '
               f'fill="rgba(15,67,255,0.035)" stroke="{BLUE}" stroke-width="{1.8 * u:.2f}"/>' for r in rings if r]
        svg += [_arrow(pts, u) for pts in ways]

        img64 = base64.b64encode(shot.png).decode()
        c.set_content(f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
        <div class="wrap" style="height:{foot}px"><div class="head">{head}</div>
        <div class="screen" style="left:{x0}px;top:{y0}px;width:{w}px;height:{h}px"><img src="data:image/png;base64,{img64}"></div>
        {''.join(f'<div class="card" style="left:{k["x"]}px;top:{k["y"]}px;width:{k["w"]}px">{k["html"]}</div>' for k in cards)}
        <svg width="{full}" height="{foot}">{''.join(svg)}</svg></div></body></html>""")
        c.wait_for_timeout(150)
        return c.locator(".wrap").screenshot()

    @staticmethod
    def _place(cards, marks, rings, screen, edges, ink, u, ordered):
        """Sets every note on its side, facing what it points at, and returns
        the arrows. The order along a side is the one whose arrows cross
        nothing and run over the least of the screen."""
        x0, y0, w, h = screen
        taken, aims = [], {}
        for side in SIDES:
            row = [i for i, k in enumerate(cards) if k["side"] == side]
            if not row:
                continue
            across = side in ("top", "bottom")
            size = "w" if across else "h"
            low, high = edges if across else (y0, y0 + h)
            want = []
            for i in row:
                aims[i] = (x0 if across else y0) + _facing(ink, marks[i], side)[1] if marks[i] else (low + high) / 2
                want.append(aims[i] - cards[i][size] / 2)
            best, cheap = None, None
            for order in permutations(range(len(row))) if len(row) < 5 else [sorted(range(len(row)), key=lambda n: want[n])]:
                spots = _spread(want, [cards[i][size] for i in row], low, high, 14 * u, order)
                put, drawn = [], list(taken)
                cost = sum(abs(a - b) for a, b in zip(spots, want)) * .35
                cost += 60 * u * ordered * sum(1 for a, b in combinations(order, 2) if a > b)
                for i, v in zip(row, spots):
                    k = cards[i]
                    if across:
                        put.append((v, y0 - RISE * u - k["h"] if side == "top" else y0 + h + RISE * u))
                    else:
                        put.append((x0 - GAP * u - k["w"] if side == "left" else x0 + w + GAP * u, v))
                for n, i in enumerate(row):
                    if rings[i]:
                        pts, price = _route({**cards[i], "x": put[n][0], "y": put[n][1]}, rings, i, ink, x0, y0, u, drawn, 5, aims[i])
                        drawn.append(pts)
                        cost += price
                if cheap is None or cost < cheap:
                    best, cheap = put, cost
            for i, (x, y) in zip(row, best):
                cards[i]["x"], cards[i]["y"] = x, y
                if rings[i]:
                    taken.append(_route(cards[i], rings, i, ink, x0, y0, u, taken, 13, aims[i])[0])
        return taken

    def shoot(self, name, scene, step, title, notes=(), pad=0, langs=None):
        """Capture `scene` in every language and write the three WebP files."""
        self.out.mkdir(parents=True, exist_ok=True)
        written = []
        for lang in (langs or self.langs):
            self.set_lang(lang)
            result = scene(self.page)
            self.settle(300)
            shot = self._capture(result, pad=pad)
            png = self._compose(shot, step, title, list(notes), lang)
            path = self.out / f"{name}{SUFFIX[lang]}.webp"
            Image.open(io.BytesIO(png)).convert("RGB").save(path, "WEBP", quality=90, method=6)
            written.append(path)
        return written

    def restore_lang(self, lang="fr"):
        self.set_lang(lang)
