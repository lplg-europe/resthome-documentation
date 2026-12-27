# Documentation WideCare (publique) — règles du projet

Documentation **utilisateur** de WideCare (LPLG SRL), Sphinx + MyST, thème sphinx-immaterial,
publiée sur https://widecare.eu/documentation/. Conventions détaillées : `CONTRIBUTING.md`.

## Dépôt public

- Ce dépôt est **public** : jamais de doc technique, de code, de nom de client, de secret ni
  de contenu interne. `docs-ops/modules.json` ne garde que nom, suite, pays, application.
- Licence : tous droits réservés (`LICENSE`) ; ce n'est pas de l'open source.

## Langues et contenu

- Source unique **en anglais** dans `content/` (MyST). FR et NL viennent des catalogues
  `locale/{fr,nl}/LC_MESSAGES/*.po` ; on n'écrit pas de page FR/NL à la main.
- FR servi à la racine, `/nl/`, `/en/` ; version courante `rh_version = "2026"` (`conf.py`).
- En français, apostrophe collée à du gras, du code ou un lien : `’` (`L’**Annexe 7**`).
- Libellés d'écran repris **exactement** comme dans l'app (Odoo 19, dépôt `widecare-odoo`).
- Le produit s'appelle **WideCare** ; jamais « Resthome » dans `content/` (`check_docs.py` le
  refuse), le secteur s'appelle « Maisons de repos ».
- Les pages communes s'écrivent en termes neutres : Katz, NISS, INAMI, MR/MRS, eFact, MDA,
  AViQ, CPAS… ne vont que dans un espace pays (`content/belgique/`, et les espaces `rh_countries`
  de `conf.py`) ou, dans une page commune, dans un encadré `:class: rh-country rh-country-be`
  (`check_docs.py` le vérifie).
- Pas d'ancre entre pages (`page.md#ancre` casse en FR/NL) : lier la page, ou `{ref}`.
- Renommer ou supprimer une page = une ligne `ancien nouveau` dans `redirects.txt`.
- Les fichiers `_publish/llms*.txt` sont générés au build par `docs-ops/gen-llms.py` : ne pas
  les éditer.
- Pas de Prettier ni de markdownlint `--fix` sur le contenu : `.prettierignore` n'exclut encore
  que l'ancien dossier `docs/`, pas `content/`.

## Front-matter obligatoire

- `modules: [...]` : le module qui **définit** l'écran (`[]` seulement pour une page de
  navigation). Suite et pays se calculent depuis `docs-ops/modules.json`.
- `sectors: [...]` parmi `mr`, `csj`, `rs`, `gp` (`rh_sectors` dans `conf.py`) : ce que l'écran
  fait vraiment dans le secteur ; page de navigation ou d'aide : les quatre.
- `howto_auto: true` pour une procédure en `## 1. …`, `## 2. …`.
- Après un changement de modules côté code : `python docs-ops/sync-modules.py` (lit par défaut
  `../widecare-odoo/widecare/addons` et `../widecare-odoo/widecare-enterprise`).

## Commandes

Toujours par le venv du dépôt (`.venv/`) ; `make` seul liste les cibles.

- `make build` (`python build_docs.py`) : 3 langues dans `site/`, doit finir « 0 warning ».
- `make check` (`python check_docs.py`) ; la CI lance `python check_docs.py --coverage`, qui
  écrit aussi `docs-ops/coverage.md`.
- `make gettext` (`python build_docs.py --gettext`) : réextrait les POT, met à jour les `.po`.
- `make serve` : build puis aperçu sur http://localhost:8010/ (seul moyen de voir FR/NL).
- `make live` : rechargement à chaud sur :8011, **source anglaise seulement**.
- `.claude/launch.json` : `docs` (8010, site déjà construit) et `docs-live` (8011).
- `make pdf` / `make pdf-nl` (`build_pdf.py`, outils : `requirements-pdf.txt`) : aperçu local du
  manuel. Les PDF ne sont pas dans git, la publication les refait ; `make clean` n'y touche pas.
- Sous Windows, `make` lance cmd.exe : aucune recette ne doit utiliser d'outil POSIX ; la
  logique va dans `docs-ops/mk.py`.

## Avant de dire « fini »

1. `python build_docs.py --gettext`, traduire les nouvelles entrées FR **et** NL.
2. `python build_docs.py` : 0 warning.
3. `python check_docs.py --coverage` : 0 problème.

## Captures

- Captures de tutoriel annotées, une par langue : `nom.fr.webp`, `nom.nl.webp`, `nom.webp` (EN),
  sous `content/assets/screenshots/…` ; la page référence `nom.webp`
  (`figure_language_filename`).
- Outil : `docs-ops/tutorial_shot.py` (Playwright du venv), DPR 2, téléphone DPR 3 / 440 px.
  Session admin créée côté serveur sur une base de test locale : ne jamais taper de mot de passe.
- Couleurs : bleu #0F43FF en traits fins, jaune #FBBC05 pour la pastille « Étape » seulement,
  jamais de rouge ; rien ne recouvre l'écran.

## Déploiement

- Branche unique `main`. Push sur `main` → `.github/workflows/build.yml` : manuels PDF FR et NL
  (bouton du pied de page, `_ext/habillage.py`), check, build, GitHub Pages (`docs.lplg.eu`), puis IndexNow (`docs-ops/submit-indexnow.py`). Les PR vers `main`
  passent le check et le build, sans déploiement.
- `widecare.eu/documentation/` est servi par le Traefik de node-1 depuis `docs.lplg.eu` ; les
  anciennes adresses `www.lplg.eu/resthome/documentation/…` renvoient en 301 (Worker Cloudflare
  `resthome-doc-proxy`).

## Pièges connus

- La section « Structure » du `README.md` décrit encore l'ancien arbre MkDocs (`docs/`,
  `mkdocs.yml`) : il est retiré, se fier à `CONTRIBUTING.md`.
- L'assistant WideCare AI lit `site/doc-index/` (`docs-ops/gen_doc_index.py`, lancé par
  `build_docs.py`), publié avec le site : chaque base le relit la nuit (`ai_base`,
  `_cron_update_index`), rien à faire après une publication. Changer la forme d'un enregistrement
  = augmenter `FORMAT`, sinon les modules déjà installés lisent des données fausses.
- `make ai-index` (site construit avant) ne rafraîchit que la copie livrée dans `ai_base`, pour une
  base neuve ou sans internet. L'index porte les `modules` de chaque page : l'assistant ne propose
  pas la page d'un module que la base n'a pas, d'où l'importance d'un front-matter juste.

## Dépôts voisins

- `widecare-odoo` : le code documenté (modules, libellés, l’assistant `ai_base`).
- `widecare-industry` : packs de secteur (maison de repos, centre de jour, résidence-services,
  médecin généraliste).
- `widecare-docs` : documentation interne de WideCare ; son `docs-ops/` contient la source du
  Worker Cloudflare `resthome-doc-proxy`.
