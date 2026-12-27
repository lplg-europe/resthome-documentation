#!/usr/bin/env python3
"""Build Sphinx multilingue + multi-version — modèle docs-as-code.

Structure d'URL :  /resthome/documentation/<version>/<préfixe-langue>/<page>
    site/<version>/          ← FR (langue racine de la version)
    site/<version>/nl/       ← NL
    site/<version>/en/       ← EN
    site/<page>/             ← redirection versionless → version canonique (URLs indexées)
    site/{CNAME,robots.txt,sitemap.xml,llms*}   ← racine (neutres)

Nouvelle version : brancher git, bumper `rh_version` (+ rh_versions / rh_canonical_version)
dans conf.py, rebuild. La CI assemble ensuite toutes les versions sous site/.

Usage :
    python build_docs.py              # build des 3 langues de la version courante
    python build_docs.py --gettext    # (re)extrait POT + met à jour les catalogues
"""
import os
import sys
import shutil
import subprocess
import pathlib
import re
from concurrent.futures import ThreadPoolExecutor
from html import escape
from urllib.parse import urljoin

ROOT = pathlib.Path(__file__).resolve().parent

# Version lue depuis conf.py (source unique de vérité).
_ns = {"__file__": str(ROOT / "conf.py")}
exec(compile((ROOT / "conf.py").read_text(encoding="utf-8"), "conf.py", "exec"), _ns)
VERSION = _ns["rh_version"]
CANONICAL = _ns["rh_canonical_version"]

SPHINX = [sys.executable, "-m", "sphinx"]
OUT = ROOT / "site"
VOUT = OUT / VERSION
PUBLISH = ROOT / "_publish"
BASE = "https://widecare.eu/documentation/"
LANG_PREFIX = {"fr": "", "nl": "nl/", "en": "en/"}
BUILDS = [("fr", VOUT), ("nl", VOUT / "nl"), ("en", VOUT / "en")]
EXCLUDE = {"genindex", "search", "404"}

_REDIR = ('<!doctype html><html><head><meta charset="utf-8">'
          '<meta http-equiv="refresh" content="0; url={u}">'
          '<link rel="canonical" href="{u}">'
          '<meta name="robots" content="noindex,follow"><title>Redirection</title>'
          '</head><body>Cette page a déménagé : <a href="{u}">{u}</a></body></html>')


def run(cmd):
    print(">>", " ".join(str(c) for c in cmd))
    if subprocess.run(cmd, cwd=ROOT).returncode:
        sys.exit(1)


def build_languages():
    """Les trois langues côte à côte : chacune a son dossier de sortie, ses
    doctrees et ses .mo. Le compte rendu de chacune sort d'un bloc."""
    cmds = [SPHINX + ["-b", "dirhtml", "-c", ".", "-D", f"language={lang}",
                      "-D", f"html_baseurl={BASE}{VERSION}/{LANG_PREFIX[lang]}",
                      "content", str(out)] for lang, out in BUILDS]
    failed = False
    with ThreadPoolExecutor() as pool:
        for cmd, done in zip(cmds, pool.map(lambda c: subprocess.run(
                c, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                encoding="utf-8", errors="replace"), cmds)):
            print(">>", " ".join(str(c) for c in cmd))
            print(done.stdout, flush=True)
            failed = failed or bool(done.returncode)
    if failed:
        sys.exit(1)


def gettext():
    run(SPHINX + ["-b", "gettext", "-c", ".", "content", "_build/gettext"])
    run([sys.executable, "-m", "sphinx_intl", "update",
         "-p", "_build/gettext", "-l", "fr", "-l", "nl"])
    print("\nCatalogues mis a jour dans locale/.")


def copy_publish():
    if PUBLISH.exists():
        for f in PUBLISH.iterdir():
            if f.is_file():
                shutil.copy2(f, OUT / f.name)
        print(f"Statiques _publish/ copies a la racine.")


def _pages(root):
    """(rel_dir) de chaque page publiable sous root, hors genindex/search/404."""
    for html in sorted(root.rglob("index.html")):
        rel = html.parent.relative_to(root).as_posix()
        rel = "" if rel == "." else rel
        if any(p in EXCLUDE for p in rel.split("/")):
            continue
        yield rel


def _is_redirect(rel):
    """Stub left by _ext/redirects.py for a moved page (noindex, meta refresh)."""
    html = (VOUT / rel / "index.html").read_text(encoding="utf-8", errors="ignore")
    return 'http-equiv="refresh"' in html[:600]


OG_LOCALE = {"fr": "fr_BE", "nl": "nl_BE", "en": "en_GB"}
IMG_RE = re.compile(r'<img[^>]+src="((?:\.\./)*_images/[^"]+)"[^>]*>')
ALT_RE = re.compile(r'alt="([^"]*)"')


def _git_dates():
    """{repo path: last commit date (YYYY-MM-DD)} from one `git log` pass.
    Empty when git history is missing (shallow clone): lastmod is then left out."""
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--format=%x00%cs", "--name-only"],
                             cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout
    except OSError:
        return {}
    dates, current = {}, None
    for line in out.splitlines():
        if line.startswith("\x00"):
            current = line[1:]
        elif line and current:
            dates.setdefault(line, current)        # newest commit comes first
    return dates


def _page_html(lang, rel):
    root = dict(BUILDS)[lang]
    return (root / rel / "index.html") if rel else (root / "index.html")


def _page_url(lang, rel):
    return BASE + VERSION + "/" + LANG_PREFIX[lang] + (rel + "/" if rel else "")


def _page_images(html, url):
    """[(absolute image URL, alt)] of the screenshots inside the article."""
    body = html.split('<article', 1)[-1].split('</article>', 1)[0]
    seen, out = set(), []
    for m in IMG_RE.finditer(body):
        src = urljoin(url, m.group(1))
        if src not in seen:
            seen.add(src)
            alt = ALT_RE.search(m.group(0))
            out.append((src, alt.group(1) if alt else ""))
    return out


def _lastmod(lang, rel, images, dates, by_name):
    """Newest of: the page source, its translation catalogue, its screenshots."""
    doc = rel or "index"
    srcs = [f"content/{doc}.md", f"content/{doc}/index.md"]
    if lang in ("fr", "nl"):
        srcs += [f"locale/{lang}/LC_MESSAGES/{doc}.po", f"locale/{lang}/LC_MESSAGES/{doc}/index.po"]
    found = [dates[f] for f in srcs if f in dates]
    found += [by_name[n] for n in (src.rsplit("/", 1)[-1] for src, _ in images) if n in by_name]
    return max(found) if found else None


def build_sitemap():
    """One sitemap for the 3 languages, with <lastmod> and the screenshots of each page
    (image sitemap), so search engines re-crawl what changed and index the images.
    Moved pages stay reachable but never go in the sitemap: they are noindex,
    and Search Console flags every submitted noindex URL as an error."""
    dates = _git_dates()
    by_name = {}
    for path, d in dates.items():
        if path.startswith("content/assets/"):
            name = path.rsplit("/", 1)[-1]
            by_name[name] = max(d, by_name.get(name, d))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
             'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    n_url = n_img = 0
    for lang, root in BUILDS:
        others = {p.rstrip("/") for p in LANG_PREFIX.values() if p}
        for rel in _pages(root):
            if lang == "fr" and rel.split("/")[0] in others:
                continue
            html = _page_html(lang, rel).read_text(encoding="utf-8", errors="ignore")
            if 'http-equiv="refresh"' in html[:600]:
                continue
            url = _page_url(lang, rel)
            images = _page_images(html, url)
            entry = [f"  <url><loc>{escape(url)}</loc>"]
            mod = _lastmod(lang, rel, images, dates, by_name)
            if mod:
                entry.append(f"<lastmod>{mod}</lastmod>")
            for src, _alt in images:
                entry.append(f"<image:image><image:loc>{escape(src)}</image:loc></image:image>")
            entry.append("</url>")
            lines.append("".join(entry))
            n_url += 1
            n_img += len(images)
    lines.append("</urlset>\n")
    (OUT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
    for extra in VOUT.rglob("sitemap.xml"):       # sitemaps par-langue du thème
        extra.unlink(missing_ok=True)
    print(f"Sitemap : {n_url} URLs, {n_img} images, lastmod {'oui' if dates else 'non (pas d historique git)'}.")


def add_social_meta():
    """Open Graph / Twitter tags on every page: title, description, canonical URL and
    a preview image (the page's first screenshot, else the WideCare card of the
    language). Shared links and AI answers citing a page then show a real preview."""
    n = 0
    for lang, root in BUILDS:
        others = {p.rstrip("/") for p in LANG_PREFIX.values() if p}
        card = BASE + VERSION + "/" + LANG_PREFIX[lang] + f"_static/og/og-{lang}.png"
        for rel in _pages(root):
            if lang == "fr" and rel.split("/")[0] in others:
                continue
            path = _page_html(lang, rel)
            html = path.read_text(encoding="utf-8")
            if 'http-equiv="refresh"' in html[:600] or 'property="og:title"' in html:
                continue
            url = _page_url(lang, rel)
            title = re.search(r"<title>(.*?)</title>", html, re.S)
            desc = re.search(r'<meta name="description" content="([^"]*)"', html)
            images = _page_images(html, url)
            image, alt = images[0] if images else (card, "WideCare")
            tags = {
                "og:type": "article" if rel else "website",
                "og:site_name": "WideCare",
                "og:locale": OG_LOCALE[lang],
                "og:title": title.group(1).strip() if title else "WideCare",
                "og:description": desc.group(1) if desc else "",
                "og:url": url,
                "og:image": image,
                "og:image:alt": alt,
            }
            meta = "".join(f'<meta property="{k}" content="{v}">' for k, v in tags.items() if v)
            meta += ('<meta name="twitter:card" content="summary_large_image">'
                     f'<meta name="twitter:image" content="{image}">')
            path.write_text(html.replace("</head>", meta + "</head>", 1), encoding="utf-8")
            n += 1
    print(f"Balises d'aperçu (Open Graph) : {n} pages.")


def fix_search_assets():
    """Deux incompatibilités Sphinx 9.1 ↔ thème qui TUENT la recherche :
    1. language_data.js émet `stopwords = new Set(...)` ; le worker du thème
       appelle stopwords.indexOf → TypeError → aucune recherche ne répond.
       On enveloppe : tableau + méthode .has (compatible les deux usages).
    2. translations.js appelle Documentation.addTranslations (doctools.js,
       non chargé par le thème) → ReferenceError. On pose un stub inoffensif.
    Idempotent, appliqué aux _static des 3 langues à chaque build."""
    n = 0
    for p in OUT.rglob("language_data.js"):
        t = p.read_text(encoding="utf-8")
        if "new Set(" in t:
            t = t.replace("const stopwords = new Set(",
                          "const stopwords = ((a) => { a.has = a.includes; return a; })(")
            p.write_text(t, encoding="utf-8")
            n += 1
    for p in OUT.rglob("translations.js"):
        t = p.read_text(encoding="utf-8")
        if not t.startswith("window.Documentation"):
            t = ("window.Documentation = window.Documentation || "
                 "{ addTranslations: function () {} };\n") + t
            p.write_text(t, encoding="utf-8")
            n += 1
    print(f"Assets recherche corriges (stopwords Set->Array, stub doctools) : {n}")


def versionless_redirects():
    """Les anciennes URLs sans version → version canonique (on ne perd rien d'indexé).
    Généré seulement quand on build la version canonique."""
    if VERSION != CANONICAL:
        return
    n = 0
    for rel in _pages(VOUT):
        target = (VERSION + "/" + rel).rstrip("/")
        rel_url = os.path.relpath(target, rel or ".").replace(os.sep, "/") + "/"
        dest = (OUT / rel / "index.html") if rel else (OUT / "index.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(_REDIR.format(u=rel_url), encoding="utf-8")
        n += 1
    print(f"Redirections versionless -> /{VERSION}/ : {n}")


def main():
    if "--gettext" in sys.argv:
        gettext()
        return
    if OUT.exists():
        shutil.rmtree(OUT)
    build_languages()
    # Fichiers IA (llms*.txt, 3 langues) régénérés depuis le SITE construit,
    # AVANT copy_publish qui le recopie à la racine du site.
    run([sys.executable, str(ROOT / "docs-ops" / "gen-llms.py")])
    copy_publish()
    # L'index que l'assistant de chaque base relit la nuit (site/doc-index/).
    run([sys.executable, str(ROOT / "docs-ops" / "gen_doc_index.py")])
    build_sitemap()
    add_social_meta()
    fix_search_assets()
    versionless_redirects()
    print(f"\nSite construit : {OUT}  (version {VERSION} — fr racine, /nl, /en)")


if __name__ == "__main__":
    main()
