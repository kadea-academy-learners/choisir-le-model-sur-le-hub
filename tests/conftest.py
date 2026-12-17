"""Outils partagés par les tests. Ne pas modifier."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

RACINE = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def _vers_objet(donnees: dict) -> SimpleNamespace:
    """Transforme une fiche JSON en objet semblable à huggingface_hub.ModelInfo."""
    d = dict(donnees)
    d.pop("_note", None)
    d["card_data"] = SimpleNamespace(**d["card_data"]) if d.get("card_data") else None
    d["safetensors"] = SimpleNamespace(**d["safetensors"]) if d.get("safetensors") else None
    d["siblings"] = [SimpleNamespace(**s) for s in d.get("siblings") or []]
    return SimpleNamespace(**d)


def charger_fiche(nom: str) -> SimpleNamespace:
    return _vers_objet(json.loads((FIXTURES / f"{nom}.json").read_text(encoding="utf-8")))


class FauxHub:
    """Remplace HfApi : renvoie des fiches figées et mémorise les appels."""

    def __init__(self, fiches=None, resultats_recherche=None):
        self.fiches = {f.id: f for f in (fiches or [])}
        self.resultats_recherche = resultats_recherche or []
        self.appels = []

    def model_info(self, repo_id, **kwargs):
        self.appels.append(("model_info", repo_id, kwargs))
        return self.fiches[repo_id]

    def list_models(self, **kwargs):
        self.appels.append(("list_models", None, kwargs))
        limite = kwargs.get("limit")
        ids = self.resultats_recherche if limite is None else self.resultats_recherche[:limite]
        return iter([SimpleNamespace(id=i) for i in ids])


@pytest.fixture
def fiches():
    return {
        nom: charger_fiche(nom)
        for nom in ["sentiment-fr-mini", "sentiment-multi-nc", "sentiment-sharde", "sans-licence"]
    }
