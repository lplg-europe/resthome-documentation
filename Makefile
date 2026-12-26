# Resthome documentation — raccourcis de build et de prévisualisation.
#
# PORTABILITÉ : sous Windows, `make` lance cmd.exe, qui n'a ni `test`, ni `rm`,
# ni accolades de regroupement, et dont le codepage n'est pas UTF-8. Aucune
# recette ci-dessous ne fait donc autre chose que LANCER UN PROGRAMME — toute
# la logique (garde, nettoyage, aide) vit dans docs-ops/mk.py, en Python.
#
# Tout passe par le venv du dépôt : aucune dépendance globale.

PY := .venv/Scripts/python.exe
# Sous Linux/macOS le venv range l'interpréteur ailleurs.
ifeq ($(wildcard $(PY)),)
PY := .venv/bin/python
endif
MK := $(PY) docs-ops/mk.py

# N'utilisez PAS le nom LANG : c'est une variable d'environnement standard
# (fr_FR.UTF-8 ici), et make ne l'écrase pas avec un ?=.
PORT      ?= 8010
LIVE_PORT ?= 8011

.DEFAULT_GOAL := help
.PHONY: help build serve preview live check gettext ai-index pdf pdf-nl publish clean

help:
	@$(MK) help --port $(PORT) --live-port $(LIVE_PORT)

build:
	$(PY) build_docs.py

# Le site construit est du HTML statique : un serveur de fichiers suffit, et
# `dirhtml` produit des dossiers avec index.html, que http.server sert bien.
preview:
	$(MK) preview --port $(PORT)

serve: build preview

# sphinx-autobuild rend la SOURCE (anglaise) et la recharge à chaud : pratique
# pour écrire, inutile pour relire une traduction.
live:
	$(MK) live --live-port $(LIVE_PORT)

check:
	$(PY) check_docs.py

gettext:
	$(PY) build_docs.py --gettext

# L'index que l'assistant WideCare AI (module `ai_base`) interroge dans Odoo. Le
# site doit etre construit AVANT : l'index est decoupe dans le HTML publie,
# traductions comprises. A relancer apres chaque publication : sans cela
# l'assistant repond avec une documentation perimee. La copie vers le module
# est demandee ici (--copy-to) ; sans cette option le script n'ecrit que dans
# _publish/doc-index/.
AI_MODULE ?= ../widecare-odoo/widecare/addons/ai_base/data/doc-index
ai-index:
	$(PY) docs-ops/gen_doc_index.py --copy-to "$(AI_MODULE)"

pdf:
	$(PY) build_pdf.py fr

pdf-nl:
	$(PY) build_pdf.py nl

# Le PDF d'abord : le pied de page du site affiche son poids.
publish: check pdf pdf-nl build

# Ne touche pas aux PDF de _publish/ : ils sont longs à refaire (cf. mk.py).
clean:
	$(MK) clean
