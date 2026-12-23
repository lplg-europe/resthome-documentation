# Contribuer à la documentation WideCare

Doc **modèle docs-as-code** : source unique en **anglais** dans `content/` (MyST Markdown,
Sphinx), traductions FR/NL par **catalogues gettext** (`locale/`). On écrit et on
relit **une seule langue** ; FR et NL sont générés.

## Cycle de travail

1. Éditer / créer une page dans `content/` (en anglais).
2. `python build_docs.py --gettext` → met à jour les catalogues `locale/{fr,nl}`.
3. Traduire les nouvelles chaînes dans les `.po` (ou via l'outillage de seed).
   En français, une apostrophe collée à du gras, du code ou un lien s'écrit `’`
   (`L’**Annexe 7**`) : une apostrophe droite y devient « ” » au rendu (« L”Annexe 7 »).
4. `python build_docs.py` → construit `site/` (FR racine, `/nl`, `/en`) + statiques + sitemap.
5. Pousser sur `main` → la CI publie sur GitHub Pages (`docs.lplg.eu`).

> La source unique, c'est `content/` (anglais, MyST) + les catalogues de
> traduction `locale/{fr,nl}/LC_MESSAGES/`. L'ancien arbre MkDocs `docs/` a été
> retiré. Les fichiers IA `_publish/llms*.txt` (3 langues) sont régénérés au build depuis
> le site construit par `docs-ops/gen-llms.py` (ne pas les éditer à la main).

## Structure d'une page

- **H1** = le titre de la page — orienté **métier**, pas marketing.
- **Paragraphe d'intro** juste après le H1 : confirme au lecteur qu'il est au bon
  endroit. En parallèle, un bloc `:::{rh-description}` (1 phrase) alimente la
  meta description + le JSON-LD.
- **Premier H2** = configuration / prérequis quand il y en a.
- **H2 suivants** = les actions / fonctionnalités principales ; H3 = sous-détails.
- Bloc `:::{rh-faq}` (liste de définitions Q/R) → schema FAQPage.
- Front-matter `howto_auto: true` si la page est une procédure à étapes numérotées
  (`## 1. …`, `## 2. …`) → schema HowTo automatique.

## Titres

- **Concis** : pas de phrases, pas de questions, pas de « comment… ».
- **Casse de phrase** (sentence case) : majuscule au premier mot et aux noms
  propres uniquement. Convertir les libellés tout en majuscules.
- Éviter les pronoms (« vous / votre ») dans les titres. Les verbes d'action sont OK.

## Ton et voix

- **Présent** pour décrire et instruire ; futur seulement pour un événement différé.
- **Impératif** : « Cliquez sur **Générer** », pas « Vous pouvez cliquer… ».
- Informer, pas vendre : zéro langage marketing.
- **Cohérence** : reprendre le ton et les termes des pages existantes.

## Libellés d'interface

- Écrire les **libellés d'app exactement comme ils apparaissent** (boutons,
  onglets, statuts) — ex. l'onglet **Convention**, les états **Draft / Generated /
  Invoiced / Closed**.
- Termes belges/techniques conservés : INAMI, MDA, eFact, eAgreement, Katz, MR/MRS,
  NISS, AViQ, WalCareNet, codes réponse (931000…), **pseudo-codes** (jamais
  « codes INAMI »), Annexes.
- Règle métier : le **forfait de dépendance = même montant pour toutes les
  catégories Katz** (tarifs AViQ, O incluse) — la catégorie sert à déclarer le profil.

## Listes

- **Numérotée** = séquence où l'ordre compte (procédures). **À puces** = éléments
  non ordonnés (options, champs).
- Point final seulement si l'item est une phrase complète.

## Admonitions

`:::{note}`, `:::{tip}`, `:::{warning}`, `:::{admonition} Titre` + `:class: …`.
Réserver aux mises en garde / astuces utiles, sans en abuser.

## Liens et références

- Ne pas dupliquer : **référencer** une page existante en lien relatif
  `[texte](../section/page.md)`.
- ⚠️ **Ancres cross-langue interdites** : `page.md#une-ancre` casse en FR/NL (MyST
  régénère l'ancre depuis le titre traduit). Lier au niveau **page**, ou utiliser
  une cible explicite + `{ref}`.
- **Renommer / supprimer une page** → ajouter la redirection dans `redirects.txt`
  (`ancien nouveau`). On ne perd jamais une URL indexée.

## Images et captures

- **Captures tutoriels annotées** pour chaque étape d'une fonctionnalité :
  bandeau « Étape N » + titre, encadrés sur ce qu'il faut voir, notes
  numérotées (titre + 1 phrase) **dans les marges**, chacune reliée à l'endroit
  par une **flèche** dont la pointe touche l'encadré. Rien ne recouvre l'écran.
- **Une image par bloc.** Un écran de plusieurs blocs (tableau de bord, longue
  fiche) a une vue d'ensemble, puis une capture par bloc dont parle le texte,
  placée juste après le paragraphe qui le décrit. Une page sans image est une
  page à compléter : les lecteurs regardent d'abord les captures.
- **Les mots des notes sont ceux de l'écran**, dans la langue de l'image ; les
  numéros suivent l'ordre de lecture, les étapes l'ordre de la page.
- **Un clic agrandit l'image** (`_static/rh-zoom.js`) : ne pas grossir l'écran
  pour le rendre lisible, le garder entier et net.
- **Nettes** : capturées à DPR 2 (téléphone : DPR 3, viewport 440 px) depuis le
  vrai écran, jamais une capture JPEG agrandie ; WebP qualité 90.
- **Couleurs WideCare douces** : bleu #0F43FF en traits fins et voile léger,
  jaune #FBBC05 seulement pour la pastille « Étape », fond #F6F8FD, notes sur
  carte blanche. Pas d'aplat bleu ni de couleur franche ; jamais de rouge.
- **Une image par langue** : `nom.fr.webp`, `nom.nl.webp`, `nom.webp` (EN) ;
  Sphinx choisit seul (`figure_language_filename` dans `conf.py`). La page
  référence `nom.webp`.
- **Texte alt** = une phrase décrivant l'action, non répétitive.
- Fichiers en **minuscules-avec-traits-d'union**, rangés sous `content/assets/…`.
- Placeholder tant que la capture manque : `<!-- screenshot to add: … -->`.
- **Outil** : `../widecare-docs/docs-ops/capture-annotated.py` rejoue les
  captures dans les trois langues ; chacune est décrite en quelques lignes dans
  `capture_scenes.py` (écran, encadrés, notes). Mode d'emploi :
  `README-captures.md`, au même endroit. Le dessin (bandeau, encadrés, flèches,
  notes) est fait par `docs-ops/tutorial_shot.py`. Aucun mot de passe n'est
  saisi : la session est créée côté serveur, sur la base de travail locale.
- **Personne de réel** : l'outil remplace les noms de la base par des noms
  inventés et floute les numéros nationaux ; regarder quand même chaque image.

## Pays : pages communes et espaces pays

La documentation sert **plusieurs pays** sur **un seul site** : une URL par page
et par langue, quel que soit le pays (pas de page dupliquée par pays).

- **Pages communes** (tout ce qui n'est pas sous un espace pays) : valables
  partout, en termes neutres — « dependency category », « national
  identification number », « the resident's health insurer », « the care
  allowance paid by the health insurer ». Jamais de Katz, NISS, INAMI, MR/MRS,
  eFact, MDA, AViQ, CPAS… dans une page commune.
- **Espaces pays** : `content/belgique/`, `content/france/`,
  `content/luxembourg/`. Tout ce qui vient des règles d'un pays y vit, avec les
  termes du pays (ceux listés plus haut sous « Libellés d'interface »).
- **Renvoi depuis une page commune** : un encadré par sujet, qui ne s'affiche
  que pour le pays choisi :

  ```
  :::{admonition} In Belgium
  :class: rh-country rh-country-be

  What Belgium adds here, in one or two sentences: see [The Katz assessment](../belgique/katz.md).
  :::
  ```

- **Sélecteur de pays** (en-tête) : `_ext/countries.py` + `_static/rh-country.js`.
  La barre latérale ne montre que les groupes communs et celui du pays choisi ;
  sur une page d'un espace pays, le pays est celui de la page.
- **Ajouter un pays** : une ligne dans `rh_countries` (`conf.py`, `status:
  "soon"` tant que l'espace est vide), son drapeau dans `FLAGS`
  (`_ext/countries.py`), une page `content/<espace>/index.md` et un toctree
  `:caption:` à son nom dans `content/index.md`. Rien d'autre : le drapeau du
  groupe, celui des encadrés et le filtre de la barre latérale sont générés,
  et `check_docs.py` lit la liste des pays dans `conf.py`.
- **Icônes de la barre latérale** : repérées par la première page de chaque
  toctree de `content/index.md` (`rh_nav_group_icons`, `conf.py`), plus par
  leur position — réordonner un toctree ne casse rien.

## Modules documentés : la doc suit le graphe du code

Hiérarchie : **WideCare** (le logiciel) › **secteur** › **pays**, sur UN
seul site. L'en-tête l'affiche ainsi :
« [WideCare] › [Maisons de repos ▾] › [🇧🇪 Belgique ▾] ».

### Secteurs

| Code | Secteur | Pages propres |
| --- | --- | --- |
| `mr` | Maisons de repos (MR, MRS, court séjour) | chambres, forfait, occupation… |
| `csj` | Centres de soins de jour | `belgique/centre-de-jour/` |
| `rs` | Résidences-services | `residences-services/`, `belgique/residences-services*` |
| `gp` | Médecins généralistes | `medecins/`, `belgique/medecins/` |

- Chaque page déclare les secteurs qu'elle concerne :

  ```
  ---
  modules: [healthcare_medical]
  sectors: [mr, csj]
  ---
  ```

  Ce que l'écran fait VRAIMENT dans le secteur, pas les dépendances
  techniques : une résidence-services installe des modules de soins, mais ses
  pages de soins restent `mr, csj`. Page de navigation ou d'aide : les quatre.
- Le **sélecteur de secteur** (en-tête, `rh_sectors` dans `conf.py`) filtre
  la barre latérale, les cartes et les listes de pages ; le choix est
  mémorisé. Sur une page qui ne concerne pas le secteur choisi, le secteur
  devient le premier de la page.
- Un encadré propre à un secteur dans une page commune :

  ```
  :::{admonition} In serviced residences
  :class: rh-sector rh-sector-rs

  What a serviced residence does differently, in one or two sentences.
  :::
  ```

- **Nom du produit** : **WideCare**, dans tous les secteurs. Plus jamais
  « Resthome » : le secteur s'appelle « Maisons de repos » (`check_docs.py`
  refuse « Resthome »). Les noms réels de l'interface restent tels quels (app
  WideCare, WideCareBot).
- **WideCare** mène au **portail** (`content/widecare.md`, hors navigation) :
  une carte par secteur, générée depuis `rh_sectors` par la directive
  `:::{rh-suites}`. Un secteur « soon » (hôpitaux, dentistes…) ouvre le
  portail ; ajouter un secteur = une ligne dans `rh_sectors`, ses pages, et
  son code dans le front-matter des pages communes qui le concernent.

La documentation est une **projection du code** : produit WideCare = socle
(`healthcare_*`) + un **pack de secteur** (dépôt `widecare-industry` :
maison de repos, résidence-services, médecin généraliste) + un **pack pays**
(`l10n_health_<pays>`).

- Chaque page déclare en front-matter les modules dont elle décrit
  l'interface ou le comportement — le module qui DÉFINIT l'écran, pas ceux qui
  en dépendent :

  ```
  ---
  modules: [resthome_day_care, healthcare_accommodation_billing]
  ---
  ```

  `modules: []` seulement pour une page de navigation (accueil, FAQ, glossaire).
- La suite et le pays d'une page ne s'écrivent pas : ils se **calculent** depuis
  `docs-ops/modules.json`, un instantané du graphe (nom, suite, pays,
  application — rien d'autre, ce dépôt est public). Le régénérer après un
  changement de modules :

  ```bash
  python docs-ops/sync-modules.py   # lit par défaut les deux dossiers de modules voisins
  ```

- `check_docs.py` refuse une page sans `modules:`, un module inconnu, et une
  page **mal placée** : page commune qui documente un module lié à un pays,
  page d'espace pays sans module de ce pays.
- `python check_docs.py --coverage` écrit `docs-ops/coverage.md` : par cellule
  suite × pays, les modules qu'aucune page ne documente.

## Contrôle avant push

```bash
python build_docs.py          # doit finir « 0 warning »
python check_docs.py --coverage   # conventions, termes pays, placement vs modules, couverture
```
