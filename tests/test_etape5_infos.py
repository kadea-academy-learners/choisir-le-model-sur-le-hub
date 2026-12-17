"""ÉTAPE 5 : résumé d'un modèle obtenu depuis le Hub."""

from conftest import FauxHub
from hub_explorer import infos_modele

CLES = {
    "id", "licence", "tache", "telechargements", "likes",
    "nb_parametres", "taille_poids_go", "memoire_float32_go", "usage_commercial",
}


def test_resume_complet(fiches):
    hub = FauxHub([fiches["sentiment-fr-mini"]])
    resume = infos_modele("kadea-tests/sentiment-fr-mini", api=hub)
    assert set(resume) == CLES
    assert resume == {
        "id": "kadea-tests/sentiment-fr-mini",
        "licence": "apache-2.0",
        "tache": "text-classification",
        "telechargements": 15230,
        "likes": 42,
        "nb_parametres": 67_000_000,
        "taille_poids_go": 0.25,
        "memoire_float32_go": 0.25,
        "usage_commercial": True,
    }


def test_files_metadata_est_demande(fiches):
    hub = FauxHub([fiches["sentiment-fr-mini"]])
    infos_modele("kadea-tests/sentiment-fr-mini", api=hub)
    (nom, repo_id, kwargs), = hub.appels
    assert nom == "model_info" and repo_id == "kadea-tests/sentiment-fr-mini"
    assert kwargs.get("files_metadata") is True


def test_parametres_inconnus(fiches):
    hub = FauxHub([fiches["sentiment-multi-nc"]])
    resume = infos_modele("kadea-tests/sentiment-multi-nc", api=hub)
    assert resume["nb_parametres"] is None
    assert resume["memoire_float32_go"] is None
    assert resume["taille_poids_go"] == 2.29
    assert resume["usage_commercial"] is False
