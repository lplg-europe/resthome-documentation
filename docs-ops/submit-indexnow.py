#!/usr/bin/env python3
"""Submit documentation URLs to IndexNow (Bing, Yandex, Seznam, Naver…).

IndexNow tells the engines at once that a page was added or changed, instead of
waiting for the next crawl. Bing's index also feeds ChatGPT search and Copilot.

Run by the deploy workflow after each publication, with only the pages the push
changed; by hand, to submit everything:
    .venv/Scripts/python.exe docs-ops/submit-indexnow.py            # every URL
    .venv/Scripts/python.exe docs-ops/submit-indexnow.py --since SHA # pages changed since SHA

A page is « changed » when its source (content/<page>.md), one of its translation
catalogues (locale/<lang>/LC_MESSAGES/<page>.po) or one of its screenshots changed.
The URL list is read from the published sitemap, so only live pages are sent.

The key file must be online at KEY_LOCATION (it is published from _publish/).
"""
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; WideCareIndexNow/1.0; +https://widecare.eu/)"
HOST = "widecare.eu"
BASE = "https://widecare.eu/documentation/"
KEY = "d9ca9e04132841a2a43b7bd734cd88e8"
KEY_LOCATION = f"{BASE}{KEY}.txt"
SITEMAP = f"{BASE}sitemap.xml"
ENDPOINT = "https://api.indexnow.org/IndexNow"
LANG_PREFIX = {"nl/": "nl", "en/": "en"}


def sitemap() -> list[tuple[str, list[str]]]:
    """[(page URL, [image file names])] of the published sitemap."""
    req = urllib.request.Request(SITEMAP, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        xml = r.read().decode("utf-8")
    out = []
    for block in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
        imgs = [u.rsplit("/", 1)[-1] for u in re.findall(r"<image:loc>([^<]+)</image:loc>", block)]
        out.append((loc, imgs))
    return out


def _lang_doc(url: str) -> tuple[str, str]:
    """Page URL -> (lang, docname) ; docname without .md, « index » for a section root."""
    path = url[len(BASE):].split("/", 1)[1]          # drop the version segment
    lang = "fr"
    for prefix, code in LANG_PREFIX.items():
        if path.startswith(prefix):
            lang, path = code, path[len(prefix):]
    return lang, path.strip("/")


def changed_urls(since: str, pages: list[tuple[str, list[str]]]) -> list[str]:
    files = subprocess.run(["git", "-c", "core.quotepath=off", "diff", "--name-only", since, "HEAD"],
                           cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                           check=True).stdout.split()
    docs_all, docs_lang, images = set(), set(), set()
    for f in files:
        if f.startswith("content/assets/"):
            images.add(f.rsplit("/", 1)[-1])
        elif f.startswith("content/") and f.endswith(".md"):
            docs_all.add(f[len("content/"):-len(".md")])
        else:
            m = re.match(r"locale/(fr|nl)/LC_MESSAGES/(.+)\.po$", f)
            if m:
                docs_lang.add((m.group(1), m.group(2)))
    out = []
    for url, imgs in pages:
        lang, rel = _lang_doc(url)
        docs = {rel or "index", f"{rel}/index"}
        if (docs & docs_all or any((lang, d) in docs_lang for d in docs)
                or images.intersection(imgs)):
            out.append(url)
    return out


def submit(urls: list[str], retry: bool = True) -> bool:
    payload = json.dumps({"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION,
                          "urlList": urls}).encode("utf-8")
    req = urllib.request.Request(ENDPOINT, data=payload, headers={
        "Content-Type": "application/json; charset=utf-8", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"IndexNow -> HTTP {resp.status} ({len(urls)} URLs soumises)")
            return True
    except urllib.error.HTTPError as e:
        # A 403 can come while IndexNow is still verifying the key file: seen on
        # the first submission of 28/11/2026, accepted 30 s later. One retry.
        if e.code == 403 and retry:
            time.sleep(30)
            return submit(urls, retry=False)
        codes = {400: "format invalide", 403: "clé non valide (fichier-clé en ligne ?)",
                 422: "URLs hors du host ou clé non conforme", 429: "trop de requêtes"}
        print(f"IndexNow -> HTTP {e.code} : {codes.get(e.code, e.reason)}")
        return False


def main() -> None:
    pages = sitemap()
    since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else ""
    if since and not set(since) <= {"0"}:            # a first push gives 000…0
        urls = changed_urls(since, pages)
        print(f"{len(urls)} pages modifiées depuis {since[:9]} (sur {len(pages)}).")
    else:
        urls = [u for u, _ in pages]
        print(f"{len(urls)} URLs trouvées dans le sitemap.")
    if not urls:
        return
    ok = True
    for i in range(0, len(urls), 10000):              # IndexNow: 10 000 URLs per request
        ok &= submit(urls[i:i + 10000])
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
