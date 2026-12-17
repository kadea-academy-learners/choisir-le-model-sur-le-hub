"""ÉTAPE 8 : la note de sélection est rédigée et argumentée."""

import json
import re

import pytest

from conftest import RACINE

TITRES = [
    "## 1. Besoin du client",
    "## 2. Candidats étudiés",
    "## 3. Recommandation",
    "## 4. Limites et risques",
]
MOTS_MINIMUM = 300


@pytest.fixture(scope="module")
def note():
    texte = (RACINE / "NOTE_SELECTION.md").read_text(encoding="utf-8")
    assert "À COMPLÉTER" not in texte, "Il reste des « À COMPLÉTER » dans la note"
    return texte


@pytest.fixture(scope="module")
def candidats():
    return json.loads((RACINE / "selection.json").read_text(encoding="utf-8"))["candidats"]


def _section(texte, titre):
    debut = texte.index(titre) + len(titre)
    suite = texte.find("\n## ", debut)
    return texte[debut: suite if suite != -1 else len(texte)]


def test_titres_presents(note):
    for titre in TITRES:
        assert titre in note, f"Titre manquant : {titre}"


def test_longueur(note):
    sans_commentaires = re.sub(r"<!--.*?-->", "", note, flags=re.S)
    mots = re.findall(r"\w+", sans_commentaires)
    assert len(mots) >= MOTS_MINIMUM, f"{len(mots)} mots, {MOTS_MINIMUM} attendus au minimum"


def test_tableau_comparatif(note):
    lignes = [l for l in _section(note, TITRES[1]).splitlines() if l.strip().startswith("|")]
    assert len(lignes) >= 5, "Le tableau doit avoir un en-tête et une ligne par modèle"


def test_les_trois_modeles_sont_cites(note, candidats):
    for c in candidats:
        assert c["id"] in note, f"{c['id']} n'est pas cité dans la note"


def test_modele_retenu_dans_la_recommandation(note, candidats):
    retenu = next(c["id"] for c in candidats if c["retenu"])
    assert retenu in _section(note, TITRES[2]), "Le modèle retenu doit être nommé dans la partie 3"
