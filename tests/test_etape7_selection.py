"""ÉTAPE 7 : le fichier selection.json est complet et cohérent."""

import json
import os
import re

import pytest

from conftest import RACINE
from hub_explorer import usage_commercial_autorise

CHEMIN = RACINE / "selection.json"
CLES = {
    "id", "licence", "nb_parametres", "taille_poids_go", "memoire_float32_go",
    "telechargements", "usage_commercial", "points_forts", "points_faibles", "retenu",
}
FORMAT_ID = re.compile(r"^[\w.\-]+/[\w.\-]+$")


@pytest.fixture(scope="module")
def selection():
    texte = CHEMIN.read_text(encoding="utf-8")
    assert "A_COMPLETER" not in texte, "Il reste des « A_COMPLETER » dans selection.json"
    return json.loads(texte)


@pytest.fixture(scope="module")
def candidats(selection):
    return selection["candidats"]


def test_trois_candidats_distincts(candidats):
    assert len(candidats) == 3
    ids = [c["id"] for c in candidats]
    assert len(set(ids)) == 3, "Les trois identifiants doivent être différents"
    for i in ids:
        assert FORMAT_ID.match(i), f"Identifiant invalide : {i} (format attendu : organisation/nom)"


def test_champs_remplis(candidats):
    for c in candidats:
        assert set(c) == CLES, f"Clés attendues pour {c.get('id')} : {sorted(CLES)}"
        assert isinstance(c["taille_poids_go"], (int, float)) and c["taille_poids_go"] > 0
        assert isinstance(c["telechargements"], int) and c["telechargements"] >= 0
        assert c["nb_parametres"] is None or (isinstance(c["nb_parametres"], int) and c["nb_parametres"] > 0)
        assert isinstance(c["usage_commercial"], bool) and isinstance(c["retenu"], bool)
        for champ in ("points_forts", "points_faibles"):
            assert len(c[champ].strip()) >= 20, f"{champ} trop court pour {c['id']}"


def test_coherence_licence_et_usage(candidats):
    for c in candidats:
        assert c["usage_commercial"] == usage_commercial_autorise(c["licence"]), (
            f"usage_commercial ne correspond pas à la licence de {c['id']}"
        )


def test_un_seul_modele_retenu_qui_respecte_les_contraintes(selection, candidats):
    retenus = [c for c in candidats if c["retenu"]]
    assert len(retenus) == 1, "Exactement un modèle doit avoir \"retenu\": true"
    r = retenus[0]
    max_go = selection["contraintes"]["memoire_max_go"]
    assert r["usage_commercial"] is True, "Le modèle retenu doit autoriser un usage commercial"
    assert r["taille_poids_go"] <= max_go, "Les poids du modèle retenu dépassent la mémoire du serveur"
    if r["memoire_float32_go"] is not None:
        assert r["memoire_float32_go"] <= max_go


# --- Vérification sur le vrai Hub (désactivable avec HUB_HORS_LIGNE=1) ----------

def _licence(info):
    card = getattr(info, "card_data", None)
    licence = getattr(card, "license", None) if card is not None else None
    if isinstance(licence, list):
        licence = licence[0] if licence else None
    if licence:
        return str(licence).strip().lower()
    for tag in info.tags or []:
        if tag.lower().startswith("license:"):
            return tag.split(":", 1)[1].strip().lower()
    return "inconnue"


def _taille_go(info):
    fichiers = [s for s in info.siblings or [] if "/" not in s.rfilename]
    st = [s for s in fichiers if s.rfilename.endswith(".safetensors")]
    retenus = st or [s for s in fichiers if s.rfilename.endswith(".bin")]
    return sum(s.size or 0 for s in retenus) / 1024**3


@pytest.mark.skipif(os.environ.get("HUB_HORS_LIGNE") == "1", reason="vérification Hub désactivée")
def test_donnees_conformes_au_hub(selection, candidats):
    from huggingface_hub import HfApi

    api = HfApi()
    for c in candidats:
        info = api.model_info(c["id"], files_metadata=True)
        assert info.pipeline_tag == selection["tache"], f"{c['id']} n'est pas un modèle {selection['tache']}"
        assert c["licence"] == _licence(info), f"Licence de {c['id']} différente de celle du Hub"
        reel = _taille_go(info)
        assert abs(c["taille_poids_go"] - reel) <= max(0.05, 0.05 * reel), (
            f"Taille des poids de {c['id']} : {c['taille_poids_go']} Go déclarés, {reel:.2f} Go sur le Hub"
        )
