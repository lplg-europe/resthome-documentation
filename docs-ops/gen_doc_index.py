#!/usr/bin/env python3
"""Génère l'index documentaire que l'assistant WideCare AI (module `ai_base`) interroge.

Un enregistrement par SECTION (titre de niveau 2), pas par page : c'est l'unité
qui a un sens tout seul, et c'est aussi la seule qui donne une URL citable —
l'ancre du titre. Une page entière serait trop grosse pour être montrée, un
découpage à taille fixe couperait au milieu d'un tableau et ne saurait pas
vers quoi renvoyer.

Source = le SITE CONSTRUIT (comme gen-llms.py), donc le texte réellement
publié, traductions comprises. Les pages sont trouvées en parcourant le site :
aucune liste à tenir à jour ici — celle de l’ancien gen-llms-full.py avait pris trois
sections de retard.

Sortie : site/doc-index/<lang>.json, publié avec le site, et index.json qui dit
sa version : chaque base le relit la nuit (`ai_base`, `_cron_update_index`) et ne
télécharge les textes que si la version a changé. `build_docs.py` le lance.

Le module livre aussi une copie, pour une base neuve ou sans internet ; elle se
rafraîchit de temps en temps par `make ai-index`, sans urgence :
    .venv/Scripts/python.exe docs-ops/gen_doc_index.py --copy-to <dossier du module>
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup, Comment
from markdownify import markdownify

REPO = Path(__file__).resolve().parent.parent
BASE = "https://widecare.eu/documentation/"

# À augmenter si un enregistrement change de forme : un module qui ne connaît pas
# ce format garde l'index qu'il a.
FORMAT = 1

# Pages construites qui ne sont pas du contenu.
SKIP = {"search", "genindex", "404"}
# Sous-dossiers de langue dans site/<version>/ ; le FR est à la racine.
LANGS = {"fr": "", "nl": "nl", "en": "en"}
# Sous ce nombre de caractères, une section n'apporte rien toute seule
# (un titre suivi d'une phrase de liaison) : elle est recollée à la précédente.
MIN_CHARS = 180
# Sections de navigation : une liste de liens, jamais une réponse. Indexées,
# elles gagnaient les recherches — courtes, elles citent tous les mots-clés du
# domaine sans rien expliquer. L'ancre est en anglais quelle que soit la langue
# de la page, donc ce filtre vaut pour les trois catalogues.
NAVIGATION_ANCHORS = {
    "further-reading", "going-further", "what-s-next", "learn-more",
}


def _clean(article) -> None:
    """Retire le bruit : ancres ¶, boutons, gabarits, scripts, commentaires."""
    for sel in ("a.headerlink", ".md-content__button", "template", "script", "style"):
        for el in article.select(sel):
            el.decompose()
    # Les notes d'auteur (« screenshot to add: … ») sont des commentaires HTML :
    # invisibles sur le site, elles entraient telles quelles dans le texte lu
    # par l'assistant, en anglais dans les trois langues.
    for comment in article.find_all(string=lambda text: isinstance(text, Comment)):
        comment.extract()


FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
FRONT_LIST = r"^%s:\s*\[(.*?)\]\s*$"


def _front_matter(slug: str) -> dict:
    """`modules` et `sectors` de la page source : ce que l'écran demande.

    L'assistant ne propose pas à une maison la page d'une application qu'elle
    n'a pas : il lui faut savoir quels modules portent l'écran décrit.
    """
    content = REPO / "content"
    for path in (content / f"{slug}.md", content / slug / "index.md"):
        if slug and path.is_file():
            break
    else:
        path = content / "index.md"
        if slug or not path.is_file():
            return {}
    found = FRONT_MATTER.match(path.read_text(encoding="utf-8"))
    if not found:
        return {}
    out = {}
    for key in ("modules", "sectors"):
        values = re.search(FRONT_LIST % key, found[1], re.M)
        if values:
            out[key] = [v.strip().strip("'\"") for v in values[1].split(",") if v.strip()]
    return out


LINK = re.compile(r"(\]\()([^)\s]+)(\))")


def _text(nodes, url: str) -> str:
    md = markdownify("".join(str(n) for n in nodes), heading_style="ATX", bullets="-")
    # Un extrait est lu LOIN de sa page : « ../../ehealth/efact/ » n'y veut plus
    # rien dire. Les liens sont rendus absolus contre l'URL de la section.
    md = LINK.sub(lambda m: m[1] + urljoin(url, m[2]) + m[3], md)
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


def _pages(root: Path):
    """(slug, chemin) de chaque page de contenu du site construit."""
    for path in sorted(root.rglob("index.html")):
        rel = path.relative_to(root).parent
        slug = "/".join(rel.parts)
        if slug.split("/")[0] in SKIP or "_static" in rel.parts:
            continue
        # Les autres langues sont des sous-dossiers du site FR : on les saute.
        if rel.parts and rel.parts[0] in LANGS.values() and rel.parts[0]:
            continue
        yield slug, path


def _sections(html: str, url: str):
    """Découpe une page en sections de niveau 2, ancre comprise."""
    soup = BeautifulSoup(html, "html.parser")
    article = soup.find("article", class_="md-content__inner")
    if article is None:
        return None, []
    _clean(article)
    h1 = article.find("h1")
    title = h1.get_text(strip=True) if h1 else ""

    out, current, buffer = [], None, []

    def flush():
        if not current and not buffer:
            return
        body = _text(buffer, url)
        if not body:
            return
        heading, anchor = current if current else (title, "")
        out.append({
            "heading": heading,
            "url": url + (f"#{anchor}" if anchor else ""),
            "text": body,
        })

    for node in article.children:
        if getattr(node, "name", None) == "h1":
            continue
        if getattr(node, "name", None) == "h2":
            flush()
            current = (node.get_text(strip=True), node.get("id", ""))
            buffer = []
            continue
        buffer.append(node)
    flush()
    return title, out


def build(site: Path, lang: str, subdir: str, version: str = "") -> list[dict]:
    root = site / subdir if subdir else site
    # L'adresse porte la version : sans elle, le lien passe par une page
    # d'aiguillage qui perd l'ancre, et « Source » ouvrait le haut de la page.
    base = BASE + (f"{version}/" if version else "") + (f"{subdir}/" if subdir else "")
    records = []
    for slug, path in _pages(root):
        url = base + (f"{slug}/" if slug else "")
        title, sections = _sections(path.read_text(encoding="utf-8"), url)
        if not sections:
            continue
        front = _front_matter(slug)
        for section in sections:
            if section["url"].partition("#")[2] in NAVIGATION_ANCHORS:
                continue
            # Une section trop courte n'est pas un sujet : on la recolle.
            if records and records[-1]["page"] == title and len(section["text"]) < MIN_CHARS:
                records[-1]["text"] += "\n\n" + section["heading"] + "\n" + section["text"]
                continue
            records.append({
                "id": f"{lang}:{slug or 'index'}#{section['url'].partition('#')[2]}",
                "lang": lang,
                "page": title,
                "heading": section["heading"],
                "url": section["url"],
                "text": section["text"],
                "modules": front.get("modules", []),
                "sectors": front.get("sectors", []),
            })
    return records


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--copy-to", metavar="DOSSIER",
        help="recopie aussi l'index dans ce dossier (data/doc-index du module ai)")
    args = parser.parse_args()
    ns = {"__file__": str(REPO / "conf.py")}
    exec(compile((REPO / "conf.py").read_text(encoding="utf-8"), "conf.py", "exec"), ns)
    site = REPO / "site" / ns["rh_version"]
    if not site.exists():
        raise SystemExit(f"Site introuvable ({site}). Lance d'abord build_docs.py.")

    out_dir = REPO / "site" / "doc-index"
    out_dir.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(len(LANGS)) as pool:
        jobs = {lang: pool.submit(build, site, lang, subdir, ns["rh_version"])
                for lang, subdir in LANGS.items()}
        catalogues = {lang: job.result() for lang, job in jobs.items()}
    files = {}
    for lang, records in catalogues.items():
        if not records:
            raise SystemExit(f"Index vide en {lang} : le site n'est pas construit dans cette langue.")
        out = out_dir / f"{lang}.json"
        # En octets : sous Windows, write_text changerait les fins de ligne, donc l'empreinte.
        content = json.dumps(records, ensure_ascii=False, indent=1).encode("utf-8")
        out.write_bytes(content)
        files[lang] = hashlib.sha256(content).hexdigest()
        chars = sum(len(r["text"]) for r in records)
        pages = len({r["id"].partition("#")[0] for r in records})
        print(
            f"{lang} : {len(records)} sections, {pages} pages, {chars} caracteres, "
            f"{len(content) // 1024} Ko -> {out.relative_to(REPO)}"
        )
    (out_dir / "index.json").write_text(json.dumps({
        "format": FORMAT,
        "version": hashlib.sha256("".join(files.values()).encode()).hexdigest(),
        "published": date.today().isoformat(),
        "files": files,
    }, indent=1), encoding="utf-8")

    # Un script de construction n'écrit dans un autre dépôt que si on le lui
    # demande : c'est l'objet de --copy-to.
    if args.copy_to:
        target = Path(args.copy_to)
        if not target.is_dir():
            raise SystemExit(
                f"Dossier du module introuvable ({target}) : index laisse dans "
                f"{out_dir.relative_to(REPO)}")
        for name in ("index", *LANGS):
            shutil.copyfile(out_dir / f"{name}.json", target / f"{name}.json")
        print(f"Index copie dans {target}")


if __name__ == "__main__":
    main()
