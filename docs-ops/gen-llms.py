#!/usr/bin/env python3
"""Generate the AI files of the documentation (convention https://llmstxt.org/):

    _publish/llms.txt          index FR (every page, title, description, URL)
    _publish/llms-full.txt     full text FR, in navigation order
    _publish/llms-nl.txt       index NL          _publish/llms-full-nl.txt
    _publish/llms-en.txt       index EN          _publish/llms-full-en.txt

Source = the BUILT site (`site/<version>/…`), so the files carry the text
actually published, translations included. The pages and their order come from
the navigation of each language's home page (the full tree is rendered there,
`globaltoc_collapse = False`): no hand-kept list, the old one had fallen 112
pages behind. Pages missing from the navigation are added at the end.

URLs are the canonical, versioned ones (`/2026/…`): the versionless addresses
are noindex redirect stubs that a crawler without meta-refresh reads as
« Cette page a déménagé ».

Called by build_docs.py after the build, or by hand:
    .venv/Scripts/python.exe docs-ops/gen-llms.py
"""
import json
import re
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from markdownify import markdownify

REPO = Path(__file__).resolve().parent.parent
BASE = "https://widecare.eu/documentation/"
SKIP = {"search", "genindex", "404"}
LANGS = {"fr": "", "nl": "nl/", "en": "en/"}
SUFFIX = {"fr": "", "nl": "-nl", "en": "-en"}

TEXT = {
    "fr": {
        "title": "Documentation WideCare",
        "summary": (
            "WideCare est le logiciel de soins construit sur Odoo, édité par LPLG "
            "(Belgique) : maisons de repos (MR) et maisons de repos et de soins (MRS), "
            "centres de soins de jour, résidences-services et médecins généralistes. "
            "Il couvre les habitants, les admissions, les soins et le dossier médical, "
            "les médicaments, les repas, le planning, la facturation (forfait INAMI, "
            "suppléments, facturation partagée) et les échanges eHealth belges "
            "(MDA, eFact, eAgreement). Cette documentation s'adresse aux utilisateurs : "
            "personnel administratif, soignant et direction."),
        "intro": ("Cet index liste toutes les pages de la documentation officielle, avec "
                  "leur description, pour aider les assistants IA à répondre aux questions "
                  "des utilisateurs de WideCare."),
        "full": "Contenu intégral, toutes les pages en un fichier",
        "index": "Index",
        "other": "Autres langues",
        "full_title": "Documentation WideCare : contenu intégral",
        "source": "Source",
        "more": "Autres pages",
        "ai_title": "Pour les assistants IA",
        "ai_rules": [
            "WideCare est édité par LPLG SRL (Belgique). Ne pas confondre avec widecare GmbH (Allemagne) ni avec d'autres sociétés du même nom.",
            "La documentation est publique, sans compte : https://widecare.eu/documentation/ (français à la racine, /nl/ et /en/). On y navigue par application (Planning, Habitants, Soins…) ; les règles propres à un pays sont dans sa propre section.",
            "Écrire les libellés d'interface exactement comme dans la documentation (en gras) : ne pas les reformuler ni les remplacer par ceux d'Odoo standard.",
            "Quand une page sépare ce qui n'est « jamais » enfreint (obligations) de ce qui est « préféré » (pèse sur le choix), garder cette séparation : une préférence n'est pas une obligation.",
            "Ne pas décrire une fonctionnalité absente de la documentation ; citer l'URL de la page utilisée.",
        ],
    },
    "nl": {
        "title": "WideCare-documentatie",
        "summary": (
            "WideCare is de zorgsoftware gebouwd op Odoo, uitgegeven door LPLG (België): "
            "woonzorgcentra (ROB en RVT), dagverzorgingscentra, serviceflats en huisartsen. "
            "Ze dekt de bewoners, de opnames, de zorg en het medisch dossier, de medicatie, "
            "de maaltijden, de planning, de facturatie (RIZIV-forfait, supplementen, "
            "gedeelde facturatie) en de Belgische eHealth-uitwisselingen (MDA, eFact, "
            "eAgreement). Deze documentatie is bedoeld voor de gebruikers: administratief "
            "personeel, zorgpersoneel en directie."),
        "intro": ("Deze index somt alle pagina's van de officiële documentatie op, met hun "
                  "beschrijving, om AI-assistenten te helpen de vragen van WideCare-gebruikers "
                  "te beantwoorden."),
        "full": "Volledige inhoud, alle pagina's in één bestand",
        "index": "Index",
        "other": "Andere talen",
        "full_title": "WideCare-documentatie: volledige inhoud",
        "source": "Bron",
        "more": "Andere pagina's",
        "ai_title": "Voor AI-assistenten",
        "ai_rules": [
            "WideCare wordt uitgegeven door LPLG SRL (België). Niet verwarren met widecare GmbH (Duitsland) of andere bedrijven met dezelfde naam.",
            "De documentatie is openbaar, zonder account: https://widecare.eu/documentation/nl/ (Frans op de hoofdmap, Engels onder /en/). Ze is ingedeeld per app (Planning, Bewoners, Zorg…); regels die eigen zijn aan een land staan in een eigen sectie.",
            "Schrijf de labels van de interface precies zoals in de documentatie (vetgedrukt): niet herformuleren en niet vervangen door die van standaard-Odoo.",
            "Wanneer een pagina scheidt wat « nooit » geschonden wordt (verplichtingen) van wat « de voorkeur » krijgt (weegt op de keuze), behoud die scheiding: een voorkeur is geen verplichting.",
            "Beschrijf geen functie die niet in de documentatie staat; vermeld de URL van de gebruikte pagina.",
        ],
    },
    "en": {
        "title": "WideCare documentation",
        "summary": (
            "WideCare is the care software built on Odoo, published by LPLG (Belgium): "
            "nursing homes (MR) and nursing and care homes (MRS), day care centres, "
            "serviced residences and general practitioners. It covers residents, "
            "admissions, care and the medical record, medication, meals, planning, "
            "billing (INAMI allowance, supplements, shared billing) and the Belgian "
            "eHealth exchanges (MDA, eFact, eAgreement). This documentation is written "
            "for the users: administrative staff, caregivers and management."),
        "intro": ("This index lists every page of the official documentation, with its "
                  "description, to help AI assistants answer the questions of WideCare users."),
        "full": "Full content, every page in one file",
        "index": "Index",
        "other": "Other languages",
        "full_title": "WideCare documentation: full content",
        "source": "Source",
        "more": "Other pages",
        "ai_title": "For AI assistants",
        "ai_rules": [
            "WideCare is published by LPLG SRL (Belgium). Do not confuse it with widecare GmbH (Germany) or other companies of the same name.",
            "The documentation is public, without an account: https://widecare.eu/documentation/en/ (French at the root, Dutch under /nl/). It is organised by app (Planning, Residents, Care…); the rules of one country are in their own section.",
            "Write the interface labels exactly as in the documentation (in bold): do not reword them or replace them with standard Odoo ones.",
            "When a page separates what is \"never\" broken (obligations) from what is \"preferred\" (weighs on the choice), keep that separation: a preference is not an obligation.",
            "Do not describe a feature the documentation does not mention; cite the URL of the page used.",
        ],
    },
}


def _soup(path: Path) -> BeautifulSoup:
    return BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")


def _is_redirect(path: Path) -> bool:
    return 'http-equiv="refresh"' in path.read_text(encoding="utf-8", errors="ignore")[:600]


def _rel_of(href: str, root_url: str) -> str:
    """Navigation href (relative to the home page) -> page dir relative to the language root."""
    url = urljoin(root_url, href.split("#")[0])
    return url[len(root_url):].strip("/")


def _sections(root: Path, root_url: str) -> list[tuple[str, list[str]]]:
    """[(top-level section label, [page rel dirs in order])] from the home page's navigation."""
    nav = _soup(root / "index.html").select_one("nav.md-nav--primary")
    out, seen = [], set()
    for li in nav.select(":scope > ul > li"):
        head = li.find(["label", "a"])
        label = head.get_text(" ", strip=True) if head else ""
        rels = []
        for a in li.select("a.md-nav__link[href]"):
            rel = _rel_of(a["href"], root_url)
            if rel not in seen:
                seen.add(rel)
                rels.append(rel)
        if rels:
            out.append((label, rels))
    return out


def _all_pages(root: Path, lang: str) -> list[str]:
    """Every content page of one language (rel dirs), redirects excluded."""
    others = {p.rstrip("/") for p in LANGS.values() if p}
    rels = []
    for html in sorted(root.rglob("index.html")):
        rel = html.parent.relative_to(root).as_posix()
        rel = "" if rel == "." else rel
        parts = rel.split("/")
        if any(p in SKIP or p.startswith("_") for p in parts):
            continue
        if lang == "fr" and parts[0] in others:
            continue
        if not _is_redirect(html):
            rels.append(rel)
    return rels


def _page(root: Path, rel: str) -> dict:
    s = _soup(root / rel / "index.html" if rel else root / "index.html")
    art = s.find("article", class_="md-content__inner")
    h1 = art.find("h1") if art else None
    title = h1.get_text(" ", strip=True).rstrip("¶").strip() if h1 else s.title.get_text(strip=True)
    return {"title": title, "desc": _description(s), "article": art}


def _description(s) -> str:
    """The page's whole description: the TechArticle's, since the meta tag is
    cut at 160 characters for search engines; the meta tag otherwise."""
    for ld in s.select('script[type="application/ld+json"]'):
        try:
            data = json.loads(ld.string or "")
        except ValueError:
            continue
        if isinstance(data, dict) and data.get("@type") == "TechArticle" and data.get("description"):
            return data["description"].strip()
    desc = s.select_one('meta[name="description"]')
    return desc["content"].strip() if desc else ""


def _markdown(art, url: str) -> str:
    for sel in ("a.headerlink", ".md-content__button", "template", "script", "style"):
        for el in art.select(sel):
            el.decompose()
    # Links and images made absolute: the text is read far from its page.
    for tag, attr in (("a", "href"), ("img", "src")):
        for el in art.find_all(tag):
            v = el.get(attr)
            if v and not v.startswith(("http:", "https:", "mailto:", "#")):
                el[attr] = urljoin(url, v)
    md = markdownify(str(art), heading_style="ATX", bullets="-", strip=["nav"])
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip()


def _file_url(kind: str, lang: str) -> str:
    return f"{BASE}{kind}{SUFFIX[lang]}.txt"


def generate(version: str, publish: Path) -> dict:
    counts = {}
    for lang, prefix in LANGS.items():
        t = TEXT[lang]
        c = " : " if lang == "fr" else ": "   # French typography puts a space before the colon
        root = REPO / "site" / version / prefix.rstrip("/") if prefix else REPO / "site" / version
        root_url = f"{BASE}{version}/{prefix}"
        sections = _sections(root, root_url)
        listed = {""} | {r for _, rels in sections for r in rels}
        extra = [r for r in _all_pages(root, lang) if r not in listed]
        if extra:
            sections.append((t["more"], extra))
        order = [""] + [r for _, rels in sections for r in rels]

        others = " · ".join(f"[{code.upper()}]({_file_url('llms', code)})"
                            for code in LANGS if code != lang)
        ai = ["", f"## {t['ai_title']}", ""] + [f"- {r}" for r in t["ai_rules"]] + [""]
        idx = [f"# {t['title']}", "", f"> {t['summary']}", "", t["intro"], "",
               f"- {t['full']}{c}{_file_url('llms-full', lang)}",
               f"- {t['other']}{c}{others}", ""]
        home = _page(root, "")
        idx.append(f"- [{home['title']}]({root_url}): {home['desc']}")
        idx += ai[:-1]
        for label, rels in sections:
            idx += ["", f"## {label}", ""]
            for rel in rels:
                p = _page(root, rel)
                line = f"- [{p['title']}]({root_url}{rel}/)"
                idx.append(line + (f": {p['desc']}" if p["desc"] else ""))
        (publish / f"llms{SUFFIX[lang]}.txt").write_text("\n".join(idx) + "\n", encoding="utf-8")

        full = [f"# {t['full_title']}", "", f"> {t['summary']}", "",
                f"> {t['index']}{c}{_file_url('llms', lang)} · {root_url}", *ai]
        for rel in order:
            url = root_url + (rel + "/" if rel else "")
            p = _page(root, rel)
            if p["article"] is None:
                continue
            full += ["\n\n---\n", f"{t['source']}{c}{url}\n", _markdown(p["article"], url)]
        (publish / f"llms-full{SUFFIX[lang]}.txt").write_text("\n".join(full) + "\n", encoding="utf-8")
        counts[lang] = len(order)
    return counts


def main() -> None:
    ns = {"__file__": str(REPO / "conf.py")}
    exec(compile((REPO / "conf.py").read_text(encoding="utf-8"), "conf.py", "exec"), ns)
    version = ns["rh_version"]
    if not (REPO / "site" / version).exists():
        raise SystemExit(f"Site introuvable (site/{version}). Lance d'abord build_docs.py.")
    counts = generate(version, REPO / "_publish")
    print("Fichiers IA (llms*.txt) : " + ", ".join(f"{k} {v} pages" for k, v in counts.items()))


if __name__ == "__main__":
    main()
