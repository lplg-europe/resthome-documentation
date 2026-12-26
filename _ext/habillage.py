# -*- coding: utf-8 -*-
"""habillage — ce que le thème ne fait pas lui-même, dans la langue de la page.

  - les noms des bascules clair / sombre (le thème n'en prend qu'un jeu) ;
  - en français, l'espace insécable devant « ? ! : ; » » % € » et après « « » :
    sans elle, un titre étroit renvoyait le point d'interrogation à la ligne ;
  - en néerlandais, « 's avonds » avec une apostrophe, que les guillemets
    automatiques retournaient en guillemet ouvrant ;
  - la page 404 du site, à la racine publiée (GitHub Pages ne lit que
    celle-là) : dans la langue de l'adresse demandée, sans rien charger d'autre ;
  - la feuille de style du thème, présente même quand aucune page n'a changé ;
  - le manuel PDF de la langue (adresse et poids), pour le pied de page.
"""
import json
import re
from pathlib import Path

from docutils import nodes
from sphinx.transforms import SphinxTransform

PALETTE = {
    "fr": ("Mode sombre", "Mode clair"),
    "nl": ("Donkere modus", "Lichte modus"),
    "en": ("Dark mode", "Light mode"),
}


def palette_names(app, config):
    names = PALETTE.get(config.language or "en", PALETTE["en"])
    for option, name in zip(config.html_theme_options.get("palette") or [], names):
        option["toggle"] = {**option["toggle"], "name": name}


class Typographie(SphinxTransform):
    """Après la traduction (priorité 20) et les guillemets (750)."""

    default_priority = 800
    BEFORE = re.compile(r"(?<=\S) (?=[?!:;»%€])")
    AFTER = re.compile(r"(?<=«) ")
    ELISION = re.compile(r"‘(?=[stn]\b(?!’))", re.I)

    def fix(self, text):
        if self.config.language == "nl":
            return self.ELISION.sub("’", text)
        return self.AFTER.sub("\u00a0", self.BEFORE.sub("\u00a0", text))

    def apply(self, **kwargs):
        if self.config.language not in ("fr", "nl"):
            return
        for text in list(self.document.findall(nodes.Text)):
            parent = text.parent
            if isinstance(parent, (nodes.literal, nodes.FixedTextElement, nodes.raw)):
                continue
            old = text.astext()
            new = self.fix(old)
            if new != old:
                parent.replace(text, nodes.Text(new))


NOT_FOUND = {
    "fr": ("Page introuvable", "Cette adresse ne mène à aucune page de la documentation WideCare. "
           "La page a peut-être été déplacée.", "Aller à l’accueil", "Contacter le support"),
    "nl": ("Pagina niet gevonden", "Dit adres leidt niet naar een pagina van de WideCare-documentatie. "
           "De pagina is misschien verplaatst.", "Naar de startpagina", "Contact met support"),
    "en": ("Page not found", "This address does not lead to any page of the WideCare documentation. "
           "The page may have moved.", "Go to the home page", "Contact support"),
}

NOT_FOUND_HTML = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>%(title)s - WideCare</title>
<style>
:root{color-scheme:light dark;--fond:#fff;--titre:#0B1F4D;--texte:#4A5568;--bord:#DBE6FB;--logo:#0B1F4D}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:var(--fond);color:var(--texte);
font:1rem/1.6 Karla,"Helvetica Neue",Arial,sans-serif}
header{padding:.75rem 1rem;border-bottom:1px solid var(--bord)}
header a{display:inline-block}header svg{display:block;width:auto;height:2rem}
.sombre{display:none!important}
main{width:100%%;max-width:36rem;margin:auto;padding:2.5rem 1.25rem}
h1{margin:0 0 1rem;color:var(--titre);font:600 2rem/1.2 Outfit,"Helvetica Neue",Arial,sans-serif}
h1::after{content:"";display:block;width:44px;height:4px;margin-top:.9rem;border-radius:2px;background:#16C5D4}
p{margin:0 0 1.5rem}
nav{display:flex;flex-wrap:wrap;gap:.75rem}
nav a{padding:.6rem 1.1rem;border:1px solid var(--bord);border-radius:10px;color:var(--titre);font-weight:700;text-decoration:none}
nav a:first-child{border-color:#0F43FF;background:#0F43FF;color:#fff}
nav a:hover{border-color:#1F70FC}
a:focus-visible{outline:3px solid #1F70FC;outline-offset:2px}
@media(prefers-color-scheme:dark){:root{--fond:#0a1430;--titre:#eef2fb;--texte:#c4cde0;--bord:#22355f}
.clair{display:none!important}.sombre{display:block!important}}
</style>
</head>
<body>
<header><a id="logo" href="%(base)s" aria-label="WideCare"><span class="clair">%(logo)s</span><span class="sombre">%(logo_blanc)s</span></a></header>
<main>
<h1 id="titre">%(title)s</h1>
<p id="texte">%(text)s</p>
<nav><a id="accueil" href="%(base)s">%(home)s</a><a id="support" href="%(base)ssupport/">%(support)s</a></nav>
</main>
<script>
(function(){var T=%(texts)s,P=%(prefixes)s,p=location.pathname,l="fr";
for(var c in P){if(P[c]&&p.indexOf("/"+P[c])>=0){l=c}}
var b=(p.indexOf("/documentation/")===0?"/documentation/":"/")+"%(version)s/"+P[l],t=T[l];
function s(i,x){document.getElementById(i).textContent=x}
document.documentElement.lang=l;document.title=t[0]+" - WideCare";
s("titre",t[0]);s("texte",t[1]);s("accueil",t[2]);s("support",t[3]);
document.getElementById("logo").href=document.getElementById("accueil").href=b;
document.getElementById("support").href=b+"support/"})();
</script>
</body>
</html>
"""


def not_found_page(app, exception):
    """Écrite par le seul build de la langue servie à la racine, dans un
    dossier au nom de la version : <site>/<version>/ → <site>/404.html."""
    cfg = app.config
    out = Path(app.outdir)
    if (exception is not None or app.builder.name != "dirhtml"
            or cfg.language != cfg.rh_default_language or out.name != cfg.rh_version):
        return
    logos = Path(app.confdir) / "_static" / "logos"
    title, text, home, support = NOT_FOUND[cfg.rh_default_language]
    (out.parent / "404.html").write_text(NOT_FOUND_HTML % {
        "title": title, "text": text, "home": home, "support": support,
        "base": cfg.rh_site_base + cfg.rh_version + "/", "version": cfg.rh_version,
        "logo": (logos / "widecare-horizontal-positif.svg").read_text(encoding="utf-8"),
        "logo_blanc": (logos / "widecare-horizontal-blanc.svg").read_text(encoding="utf-8"),
        "texts": json.dumps(NOT_FOUND, ensure_ascii=False),
        "prefixes": json.dumps(cfg.rh_languages),
    }, encoding="utf-8")


def always_read_one(app, env, added, changed, removed):
    """Le thème n'assemble ses CSS et JS que si Sphinx relit au moins une page
    (env-check-consistency). Quand seul un gabarit changeait, tout le site
    ressortait sans feuille de style : on relit donc toujours l'accueil."""
    return [app.config.root_doc] if app.builder.format == "html" else []


def manual_pdf(app, pagename, templatename, context, doctree):
    """`rh_manual` : le manuel de _publish/ (build_pdf.py) dans la langue de la
    page. Absent s'il n'existe pas : le pied de page n'a alors pas de bouton."""
    lang = app.config.language or "en"
    pdf = Path(app.confdir) / "_publish" / f"manuel-widecare-{lang}.pdf"
    if not pdf.exists():
        return
    # Le manuel est à la racine publiée, au-dessus de /<version>/[<langue>/].
    up = "../" if lang == "fr" else "../../"
    context["rh_manual"] = {
        "url": context.get("content_root", "./") + up + pdf.name,
        "mb": round(pdf.stat().st_size / 1e6),
    }


def setup(app):
    app.connect("config-inited", palette_names)
    app.connect("env-get-outdated", always_read_one)
    app.add_transform(Typographie)
    app.connect("html-page-context", manual_pdf)
    app.connect("build-finished", not_found_page)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
