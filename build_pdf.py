#!/usr/bin/env python3
"""Génère le manuel WideCare en PDF, une langue par fichier.

CHAÎNE : Sphinx `singlehtml` (toutes les pages en un seul document, dans
l'ordre du toctree), une préparation du HTML, puis le moteur d'impression de
Chromium via Playwright.

Pourquoi pas LaTeX : `sphinx-build -b latex` exige une distribution TeX
complète (~4 Go, à maintenir sur chaque poste). Chromium est déjà installé
pour les captures, gère le CSS d'impression, la pagination et les liens
internes — et rend exactement ce que le lecteur voit sur le site.

Le manuel n'est pas dans git : .github/workflows/build.yml le refait à chaque
publication. Outils en plus de requirements.txt : requirements-pdf.txt, puis
`python -m playwright install chromium`.

    .venv/Scripts/python.exe build_pdf.py          # fr + nl
    .venv/Scripts/python.exe build_pdf.py fr       # une seule langue
"""
import datetime
import html as htmllib
import os
import re
import runpy
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_publish"
LOGO = ROOT / "_static" / "logos" / "widecare-horizontal-positif.svg"
LANGS = {"fr": "Manuel WideCare", "nl": "WideCare-handleiding"}
TOC_TITLE = {"fr": "Table des matières", "nl": "Inhoudsopgave"}
SUBJECT = {"fr": "Documentation utilisateur du logiciel de soins WideCare",
           "nl": "Gebruikersdocumentatie van de zorgsoftware WideCare"}
MONTHS = {
    "fr": "janvier février mars avril mai juin juillet août septembre octobre "
          "novembre décembre".split(),
    "nl": "januari februari maart april mei juni juli augustus september "
          "oktober november december".split(),
}

# Environ 41 Mo en décembre 2026. Bien au-delà, les captures ne sont sans doute
# plus allégées (245 Mo sans to_jpeg) : on ne publie pas un tel fichier.
MAX_MB = 90
# Une image occupe au plus 178 mm : 1250 px y donnent 178 points par pouce.
IMG_WIDTH, IMG_HEIGHT, IMG_QUALITY = 1250, 1700, 75

# Le thème du site est fait pour l'écran : barres latérales, en-tête collant,
# bouton de recherche. À l'impression tout cela est du bruit — et la sidebar
# mangerait un tiers de chaque page. Le reste (titres, cartes, schémas) vient
# du bloc « Impression » de _static/resthome-brand.css.
PRINT_CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
.md-header, .md-sidebar, .md-nav, .md-footer, .md-search,
.md-skip, .lplg-support-fab { display: none !important; }
.md-main__inner, .md-content, .md-grid { margin: 0 !important; max-width: none !important; }
.md-content__inner { margin: 0 !important; padding: 0 !important; }
.md-content__inner::before { display: none !important; }
body { font-size: 10.5pt; line-height: 1.45; }
/* Une page du site = un chapitre, qui commence en haut d'une feuille.
   Les 2 mm : sans eux l'accent d'un « É » déborde sur la feuille précédente. */
.md-typeset h1 { break-before: page; margin-top: 0; padding-top: 2mm; }
.md-typeset h1.rh-pdf-first { break-before: avoid; }
/* 16 cm : une capture haute tient sous le titre et l'introduction de sa page,
   au lieu de passer seule à la feuille suivante. */
.md-typeset img { max-width: 100% !important; height: auto; max-height: 16cm; }
pre { white-space: pre-wrap; word-wrap: break-word; font-size: 9pt; }
/* Une ombre floue devient une image de fond par capture dans le PDF. */
*, *::before, *::after { box-shadow: none !important; text-shadow: none !important; filter: none !important; }
"""

FONTS = ('@import url("https://fonts.googleapis.com/css2?family=Outfit:wght@500;600'
         '&family=Karla:wght@400;700&display=swap");')
HEADER = ('<div style="font-size:7pt;color:#4A5568;width:100%;padding:0 16mm;'
          'text-align:right;">{title}</div>')
FOOTER = ('<div style="font-size:7pt;color:#4A5568;width:100%;padding:0 16mm;'
          'text-align:center;">'
          '<span class="pageNumber"></span> / <span class="totalPages"></span>'
          '</div>')
# Adresse factice : link_toc() la remplace par un saut vers la page.
TOC_URL = "https://sommaire.invalid/"


def build_singlehtml(lang: str, dest: Path) -> Path:
    """Assemble toutes les pages en un seul document, dans l'ordre du toctree."""
    subprocess.run(
        [sys.executable, "-m", "sphinx", "-b", "singlehtml", "-c", str(ROOT),
         "-D", f"language={lang}", "-q", str(ROOT / "content"), str(dest)],
        check=True, cwd=ROOT)
    return dest / "index.html"


def to_jpeg(src: Path) -> str:
    """Copie JPEG d'une capture, à la taille du papier ; renvoie son nom.

    Chromium recopie un JPEG tel quel dans le PDF, mais y décompresse un WebP
    ou un PNG : le manuel pesait 245 Mo pour 45 Mo de captures.
    """
    from PIL import Image
    dest = src.with_name(src.name + ".jpg")
    with Image.open(src) as im:
        im = im.convert("RGBA")
        page = Image.new("RGB", im.size, "white")
        page.paste(im, mask=im.getchannel("A"))
    page.thumbnail((IMG_WIDTH, IMG_HEIGHT), Image.LANCZOS)
    page.save(dest, "JPEG", quality=IMG_QUALITY, subsampling=0, optimize=True)
    return dest.name


def prepare(index: Path) -> list:
    """Transforme le document du site en manuel. Renvoie [(profondeur, titre)].

    Dans `singlehtml`, chaque page commence par <span id="document-…"> et ses
    titres sont abaissés selon sa place dans le menu : le titre d'une page est
    un h3, un h4 ou un h5. On rend à chacune ses niveaux d'origine (h1, h2…).
    """
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(index.read_text(encoding="utf-8"), "html.parser")
    conf = runpy.run_path(str(ROOT / "conf.py"))
    # Pages d'un pays pas encore ouvert (« Bientôt ») : rien à imprimer.
    soon = tuple(c["space"] + "/" for c in conf["rh_countries"]
                 if c["status"] != "live")

    # Les scripts du site filtrent par secteur et par pays ; le manuel montre
    # tout. Seul reste celui qui dessine les schémas.
    for tag in soup.find_all("script"):
        if "rh-mermaid" not in (tag.get("src") or ""):
            tag.decompose()
    article = soup.find("article")
    for tag in article.select(".headerlink"):
        tag.decompose()

    # L'accueil du site (choix du secteur, cartes) : la couverture et le
    # sommaire en tiennent lieu.
    kept = []
    for wrapper in article.select(".toctree-wrapper"):
        if wrapper.find_parent(class_="toctree-wrapper") is None:
            kept.append(wrapper.extract())
    article.clear()
    for wrapper in kept:
        article.append(wrapper)

    def starts_page(node):
        return (getattr(node, "attrs", None) or {}).get("id", "").startswith("document-")

    # Une page d'accueil d'application déclare son menu avant son texte :
    # Sphinx y insère toutes les sous-pages, et la suite du texte sortait des
    # dizaines de feuilles plus loin. Les sous-pages passent après la page.
    for wrapper in reversed(article.select(".toctree-wrapper .toctree-wrapper")):
        last = None
        for node in wrapper.next_siblings:
            if starts_page(node):
                break
            last = node
        if last is not None:
            last.insert_after(wrapper.extract())

    pages, skipping, shift = [], False, 0
    pending = None
    for tag in list(article.find_all(["span", "h1", "h2", "h3", "h4", "h5", "h6"])):
        if tag.name == "span":
            if starts_page(tag):
                pending = tag
            continue
        level = int(tag.name[1])
        if pending is not None:                     # titre d'une page
            doc = pending["id"][len("document-"):]
            skipping = doc.startswith(soon)
            shift = level - 1
            if skipping:
                pending["data-drop"] = "1"
            else:
                # L'ancre va dans le titre : laissée devant, elle resterait
                # au bas de la feuille précédente.
                tag.insert(0, pending.extract())
                pages.append((level, tag.get_text(" ", strip=True)))
                if len(pages) == 1:
                    tag["class"] = tag.get("class", []) + ["rh-pdf-first"]
            pending = None
        if not skipping:
            tag.name = f"h{level - shift}"

    # Retire les pages écartées : de leur ancre à la suivante.
    for start in article.select("span[data-drop]"):
        for node in list(start.next_siblings):
            if getattr(node, "name", None) and (
                    starts_page(node) or node.select_one('[id^="document-"]')):
                break
            node.extract()
        start.decompose()

    # Un lien vers une page absente, ou relatif au site, ne mène nulle part
    # (et écrirait dans le PDF un chemin de ce poste).
    ids = {t["id"] for t in article.find_all(id=True)}
    for a in article.find_all("a", href=True):
        href = a["href"]
        if href.startswith("#"):
            if href[1:] not in ids:
                a.unwrap()
        elif not href.startswith(("https://", "http://", "mailto:")):
            a.unwrap()
    for tag in article.find_all("details"):
        tag["open"] = ""

    images = {}
    for img in article.find_all("img", src=True):
        if img["src"].lower().endswith((".webp", ".png", ".jpg", ".jpeg")):
            images.setdefault(img["src"], []).append(img)
    with ThreadPoolExecutor() as pool:
        names = pool.map(lambda s: to_jpeg(index.parent / s), images)
        for (src, tags), name in zip(images.items(), names):
            for img in tags:
                img["src"] = src.rsplit("/", 1)[0] + "/" + name

    index.write_text(str(soup), encoding="utf-8")
    return pages


def to_pdf(html: Path, pdf: Path, title: str) -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_default_timeout(600_000)
        page.goto(html.as_uri(), wait_until="load")
        page.add_style_tag(content=PRINT_CSS)
        page.evaluate("() => document.fonts.ready.then(() => 0)")
        # Un schéma non rendu reste un `.rh-mermaid` avec son code source.
        page.wait_for_function(
            "() => !document.querySelector('.rh-mermaid')", timeout=60_000)
        drawn, broken = page.evaluate(
            "() => [document.querySelectorAll('.rh-mermaid-diagram svg').length,"
            " [...document.images].filter(i => !i.naturalWidth).map(i => i.src)]")
        if broken:
            sys.exit(f"ÉCHEC : images introuvables : {broken[:5]}")
        print(f"     diagrammes rendus : {drawn}")
        # `outline` : un signet par titre, dont on tire les numéros de page.
        page.pdf(path=str(pdf), format="A4", print_background=True,
                 display_header_footer=True, tagged=True, outline=True,
                 header_template=HEADER.format(title=title),
                 footer_template=FOOTER,
                 margin={"top": "18mm", "bottom": "20mm",
                         "left": "16mm", "right": "16mm"})
        browser.close()


def page_numbers(body: Path, pages: list) -> list:
    """Page (à partir de 0) de chaque titre, lue dans les signets du PDF."""
    from pypdf import PdfReader
    reader = PdfReader(str(body))
    top = [o for o in reader.outline if not isinstance(o, list)]
    if len(top) != len(pages):
        sys.exit(f"ÉCHEC : {len(top)} titres dans le PDF, {len(pages)} attendus.")
    numbers = [reader.get_destination_page_number(o) for o in top]

    # Le titre doit se lire sur la feuille annoncée (Chromium double le texte
    # de certains signets : on ne compare pas les signets eux-mêmes).
    def letters(text):
        return re.sub(r"\W+", "", text)
    for num, (_, label) in zip(numbers, pages):
        if letters(label) not in letters(reader.pages[num].extract_text() or ""):
            sys.exit(f"ÉCHEC : « {label} » absent de la page {num + 1}.")
    return numbers


def print_html(html: str, pdf: Path, **options) -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(html, wait_until="load")
        page.evaluate("() => document.fonts.ready.then(() => 0)")
        page.pdf(path=str(pdf), format="A4", print_background=True, **options)
        browser.close()


def toc_pdf(pages: list, numbers: list, pdf: Path, lang: str) -> None:
    """Imprime le sommaire : une ligne par page du site, en retrait selon le menu."""
    base = min(depth for depth, _ in pages)
    rows = "".join(
        f'<a class="d{depth - base}" href="{TOC_URL}{i}">'
        f'<span>{htmllib.escape(label)}</span><b>{num + 1}</b></a>'
        for i, ((depth, label), num) in enumerate(zip(pages, numbers)))
    print_html(f"""<html lang="{lang}"><style>
      {FONTS}
      @page {{ size: A4; margin: 20mm 22mm; }}
      body {{ font-family: Karla, "Segoe UI", sans-serif; color: #1B2733; font-size: 10pt; }}
      h1 {{ font-family: Outfit, "Segoe UI", sans-serif; font-weight: 600;
            color: #0B1F4D; font-size: 22pt; margin: 0 0 6mm 0; }}
      a {{ display: flex; align-items: baseline; gap: 3mm; padding: 1mm 0;
           border-bottom: 1px solid #DBE6FB; color: inherit;
           text-decoration: none; break-inside: avoid; }}
      a span {{ flex: 1; }}
      a b {{ font-variant-numeric: tabular-nums; color: #0F43FF; }}
      .d0 {{ font-weight: 700; color: #0B1F4D; margin-top: 3mm; break-after: avoid; }}
      .d1 span {{ padding-left: 6mm; }}
      .d2 span {{ padding-left: 12mm; }}
    </style><h1>{TOC_TITLE[lang]}</h1>{rows}</html>""", pdf)
    print(f"     entrées de sommaire : {len(pages)}")


def cover_pdf(pdf: Path, lang: str) -> None:
    """Imprime la couverture + la page légale dans un PDF à part."""
    today = datetime.date.today()
    day = "1er" if lang == "fr" and today.day == 1 else today.day
    html = (ROOT / "_cover.html").read_text(encoding="utf-8")
    edition = runpy.run_path(str(ROOT / "conf.py"))["rh_version"]
    for key, value in {
            "@LANG@": lang, "@EDITION@": edition,
            "@DATE@": f"{day} {MONTHS[lang][today.month - 1]} {today.year}",
            "@LOGO@": LOGO.read_text(encoding="utf-8")}.items():
        html = html.replace(key, value)
    print_html(html, pdf,
               margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})


def merge(cover: Path, toc: Path, body: Path, pages: list, numbers: list,
          lang: str, dest: Path) -> None:
    """Assemble le manuel : liens du sommaire, signets, titre et langue.

    Écrit à côté puis REMPLACE en une opération. Écrire directement sur la
    destination a déjà produit un fichier de 37 Mo pour 21 Mo de contenu : le
    PDF valide suivi de résidus de l'écriture précédente, avec un `startxref`
    pointant au milieu — donc un manuel entièrement blanc à l'ouverture.
    """
    from pypdf import PdfWriter
    from pypdf.generic import (ArrayObject, NameObject, NullObject, NumberObject,
                               TextStringObject)
    w = PdfWriter()
    for src in (cover, toc):
        w.append(str(src), import_outline=False)
    offset = len(w.pages)
    w.append(str(body), import_outline=False)

    for page in w.pages[:offset]:
        for ref in page.get("/Annots") or []:
            annot = ref.get_object()
            uri = str((annot.get("/A") or {}).get("/URI", ""))
            if uri.startswith(TOC_URL):
                target = w.pages[offset + numbers[int(uri[len(TOC_URL):])]]
                del annot["/A"]
                annot[NameObject("/Dest")] = ArrayObject(
                    [target.indirect_reference, NameObject("/XYZ"),
                     NumberObject(0), NullObject(), NullObject()])

    parents = {}
    for (depth, label), num in zip(pages, numbers):
        parents[depth] = w.add_outline_item(
            label, offset + num, parent=parents.get(depth - 1), is_open=False)
        for deeper in [d for d in parents if d > depth]:
            del parents[deeper]
    w.add_metadata({"/Title": LANGS[lang], "/Author": "LPLG SRL",
                    "/Subject": SUBJECT[lang]})
    w.root_object[NameObject("/Lang")] = TextStringObject(f"{lang}-BE")

    tmp = dest.with_suffix(".pdf.part")
    with open(tmp, "wb") as fh:
        w.write(fh)
        fh.flush()
        os.fsync(fh.fileno())          # sur le disque avant de renommer
    os.replace(tmp, dest)


def verify(pdf: Path, expected_pages: int, entries: int) -> None:
    """Relit le PDF PRODUIT et refuse de le déclarer bon sur la foi du build.

    Un `page.pdf()` qui réussit et un `write()` qui ne lève pas ne prouvent
    rien : le manuel a déjà été livré corrompu, toutes pages blanches, alors
    que la chaîne n'avait signalé aucune erreur.
    """
    from pypdf import PdfReader
    data = pdf.read_bytes()
    if not data.rstrip().endswith(b"%%EOF"):
        sys.exit(f"ÉCHEC : {pdf.name} ne se termine pas par %%EOF (tronqué).")
    reader = PdfReader(str(pdf))
    pages = len(reader.pages)
    if pages != expected_pages:
        sys.exit(f"ÉCHEC : {pdf.name} a {pages} pages, {expected_pages} attendues.")
    blank, old, local, jumps = 0, 0, 0, 0
    for p in reader.pages:
        text = p.extract_text() or ""
        blank += not text.strip() and not p.images
        old += "resthome" in text.lower()
        for ref in p.get("/Annots") or []:
            annot = ref.get_object()
            uri = str((annot.get("/A") or {}).get("/URI", ""))
            local += uri.startswith(("file:", TOC_URL))
            jumps += isinstance(annot.get("/Dest"), list)
    if blank:
        sys.exit(f"ÉCHEC : {pdf.name} a {blank} page(s) vide(s) sur {pages}.")
    if old:
        sys.exit(f"ÉCHEC : {pdf.name} écrit « Resthome » sur {old} page(s).")
    if local or jumps < entries:
        sys.exit(f"ÉCHEC : {pdf.name} a {local} lien(s) local(aux) et {jumps} "
                 f"entrée(s) de sommaire cliquable(s) sur {entries}.")
    size = pdf.stat().st_size / 1e6
    if size > MAX_MB:
        sys.exit(f"ÉCHEC : {pdf.name} pèse {size:.0f} Mo (maximum {MAX_MB}).")
    print(f"     vérifié : {pages} pages, aucune vide, {size:.1f} Mo")


def main():
    from pypdf import PdfReader
    wanted = sys.argv[1:] or list(LANGS)
    for lang in wanted:
        if lang not in LANGS:
            sys.exit(f"Langue inconnue : {lang} (attendu : {', '.join(LANGS)})")
        with tempfile.TemporaryDirectory() as tmp:
            index = build_singlehtml(lang, Path(tmp))
            body, cover, toc = (Path(tmp) / f"{n}.pdf"
                                for n in ("body", "cover", "toc"))
            pages = prepare(index)
            to_pdf(index, body, LANGS[lang])
            numbers = page_numbers(body, pages)
            cover_pdf(cover, lang)
            toc_pdf(pages, numbers, toc, lang)
            pdf = OUT / f"manuel-widecare-{lang}.pdf"
            pdf.parent.mkdir(parents=True, exist_ok=True)
            merge(cover, toc, body, pages, numbers, lang, pdf)
            verify(pdf, sum(len(PdfReader(str(p)).pages)
                            for p in (cover, toc, body)), len(pages))
            print(f"  {pdf}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
