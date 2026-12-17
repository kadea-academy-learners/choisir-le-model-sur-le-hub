"""ÉTAPE 6 : rechercher des modèles candidats sur le Hub."""

from conftest import FauxHub
from hub_explorer import rechercher_candidats

IDS = [f"org{i}/modele-{i}" for i in range(20)]


def test_renvoie_des_identifiants():
    hub = FauxHub(resultats_recherche=IDS)
    assert rechercher_candidats("text-classification", "fr", limite=5, api=hub) == IDS[:5]


def test_parametres_de_recherche():
    hub = FauxHub(resultats_recherche=IDS)
    rechercher_candidats("text-classification", "fr", limite=3, api=hub)
    (nom, _, kwargs), = hub.appels
    assert nom == "list_models"
    assert kwargs.get("pipeline_tag") == "text-classification"
    assert kwargs.get("filter") == "fr"
    assert kwargs.get("sort") == "downloads"
    assert kwargs.get("limit") == 3


def test_limite_par_defaut():
    hub = FauxHub(resultats_recherche=IDS)
    assert len(rechercher_candidats("text-classification", "fr", api=hub)) == 10
