"""Annotated tutorial screenshots, one image per language.

House style (CONTRIBUTING.md, « Images et captures ») : a yellow « Step N »
pill and a title, the real screen captured at DPR 2, thin blue rings and
numbered badges on what to look at, and the notes in cards UNDER the screen,
never on top of it. One file per language: name.fr.webp, name.nl.webp,
name.webp (English), picked by Sphinx through `figure_language_filename`.

Usage, from a script run with the docs venv (Playwright lives there only):

    from tutorial_shot import Studio, Note

    def settings(page):
        page.goto(studio.url("/odoo/settings#healthcare_accommodation_billing"))
        block = page.locator("#billing_auto_invoice_settings")
        return {"clip": block, "marks": [(block.locator("text=...").first, "1")]}

    with Studio("http://localhost:8075", sid, out_dir) as studio:
        studio.shoot("depart-reglage", settings, step=1,
                     title={"fr": "...", "nl": "...", "en": "..."},
                     notes=[Note(fr=("Titre", "Une phrase."), nl=(...), en=(...))])

Phone screens (the WideCare app, `/app`): `Studio(..., phone=True)` opens a
440 px wide touch viewport at DPR 3; a narrow shot puts its notes in a column
beside the screen instead of under it.

The session id comes from a session minted server side (admin of a local test
base): no password is ever typed. The scene function is called once per
language, after the user's language has been switched; it navigates, prepares
the screen and returns the region to capture (`clip`, a locator or a
{x, y, width, height} box in CSS pixels) and the marks to draw — each mark is
(locator, badge text) or (locator, badge text, badge position) with position
one of "tl", "tr", "bl", "br", "l", "r", "t", "b".
"""
import base64
import io
import json
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

LANGS = {"fr": "fr_BE", "nl": "nl_BE", "en": "en_US"}
STEP_WORD = {"fr": "Étape", "nl": "Stap", "en": "Step"}
SUFFIX = {"fr": ".fr", "nl": ".nl", "en": ""}

BLUE = "#0F43FF"
INK = "#1B2733"
GREY = "#4A5568"
PAGE_BG = "#F6F8FD"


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
    marks: list = field(default_factory=list)   # (x, y, w, h, badge, pos)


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
            device_scale_factor=self.dpr, **extra)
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
            self.url("/web/dataset/call_kw"), data=json.dumps(payload).encode(),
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
        marks = []
        for m in scene_result.get("marks", []):
            loc, badge = m[0], m[1]
            pos = m[2] if len(m) > 2 else "tl"
            b = loc.bounding_box() if hasattr(loc, "bounding_box") else dict(loc)
            if not b:
                raise RuntimeError(f"mark {badge} not visible")
            marks.append((b["x"] - box["x"], b["y"] - box["y"], b["width"], b["height"], badge, pos))
        png = p.screenshot(clip=box, animations="disabled", caret="hide")
        return Shot(png, box["width"], box["height"], marks)

    # -- composition -------------------------------------------------------------

    def _compose(self, shot, step, title, notes, lang):
        img64 = base64.b64encode(shot.png).decode()
        pad_ring = 5
        svg = []
        badges = []
        for (x, y, w, h, badge, pos) in shot.marks:
            rx, ry, rw, rh = x - pad_ring, y - pad_ring, w + 2 * pad_ring, h + 2 * pad_ring
            svg.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="8" '
                       f'fill="rgba(15,67,255,0.035)" stroke="{BLUE}" stroke-width="2.4"/>')
            cx = {"tl": rx, "bl": rx, "l": rx, "tr": rx + rw, "br": rx + rw, "r": rx + rw,
                  "t": rx + rw / 2, "b": rx + rw / 2}[pos]
            cy = {"tl": ry, "tr": ry, "t": ry, "bl": ry + rh, "br": ry + rh, "b": ry + rh,
                  "l": ry + rh / 2, "r": ry + rh / 2}[pos]
            badges.append(f'<div class="badge" style="left:{cx - 13}px;top:{cy - 13}px">{badge}</div>')
        cards = []
        for i, n in enumerate(notes, 1):
            t, txt = n.text(lang)
            num = n.badge if hasattr(n, "badge") else str(i)
            cards.append(f'<div class="card"><div class="num">{num}</div>'
                         f'<div><div class="ct">{t}</div><div class="cx">{txt}</div></div></div>')
        cols = min(3, max(1, len(notes)))
        w = shot.width
        # A narrow screen (a phone) keeps its notes in a column at its side.
        side = w < 700 and bool(cards)
        notes_w = 420
        wrap_w = w + 64 + (notes_w + 32 if side else 0)
        html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
        * {{ box-sizing: border-box; }}
        body {{ margin:0; background:{PAGE_BG}; font-family:"Segoe UI", system-ui, sans-serif; }}
        .wrap {{ width:{wrap_w}px; padding:28px 32px 32px; }}
        .body {{ display:{'flex' if side else 'block'}; gap:32px; align-items:flex-start; }}
        .body .notes {{ {'width:%dpx; margin-top:0; grid-template-columns:1fr;' % notes_w if side else ''} }}
        .head {{ display:flex; align-items:center; gap:18px; margin-bottom:22px; }}
        .step {{ background:#FDF0C4; border:1.5px solid #FBBC05; color:{INK}; border-radius:999px;
                 padding:5px 16px; font-weight:600; font-size:22px; white-space:nowrap; }}
        .title {{ color:{INK}; font-weight:700; font-size:28px; line-height:1.2; }}
        .screen {{ position:relative; width:{w}px; height:{shot.height}px; background:#fff;
                   border-radius:10px; box-shadow:0 1px 2px rgba(11,31,77,.06), 0 6px 18px rgba(11,31,77,.07); }}
        .screen img {{ width:{w}px; height:{shot.height}px; border-radius:10px; display:block; }}
        .screen svg {{ position:absolute; left:0; top:0; overflow:visible; }}
        .badge {{ position:absolute; width:26px; height:26px; border-radius:50%; background:{BLUE};
                  color:#fff; font-weight:700; font-size:15px; display:flex; align-items:center;
                  justify-content:center; border:2px solid #fff; box-shadow:0 1px 3px rgba(11,31,77,.25); }}
        .notes {{ display:grid; grid-template-columns:repeat({cols}, 1fr); gap:18px; margin-top:24px; }}
        .card {{ background:#fff; border-radius:10px; border-left:3px solid {BLUE}; padding:16px 18px;
                 display:flex; gap:14px; box-shadow:0 1px 2px rgba(11,31,77,.05); }}
        .num {{ flex:none; width:26px; height:26px; border-radius:50%; background:{BLUE}; color:#fff;
                font-weight:700; font-size:15px; display:flex; align-items:center; justify-content:center; margin-top:2px; }}
        .ct {{ color:{INK}; font-weight:700; font-size:19px; margin-bottom:4px; }}
        .cx {{ color:{GREY}; font-size:16.5px; line-height:1.45; }}
        </style></head><body><div class="wrap">
        <div class="head"><div class="step">{STEP_WORD[lang]} {step}</div><div class="title">{title[lang]}</div></div>
        <div class="body"><div class="screen"><img src="data:image/png;base64,{img64}">
        <svg width="{w}" height="{shot.height}">{''.join(svg)}</svg>{''.join(badges)}</div>
        {'<div class="notes">' + ''.join(cards) + '</div>' if cards else ''}
        </div></div></body></html>"""
        c = self.composer
        c.set_content(html)
        c.wait_for_timeout(150)
        return c.locator(".wrap").screenshot()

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
