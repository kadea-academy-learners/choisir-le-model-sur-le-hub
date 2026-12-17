"""ÉTAPE 1 : extraire la licence d'une fiche modèle."""

from hub_explorer import extraire_licence


def test_licence_lue_dans_la_carte(fiches):
    assert extraire_licence(fiches["sentiment-fr-mini"]) == "apache-2.0"


def test_licence_non_commerciale(fiches):
    assert extraire_licence(fiches["sentiment-multi-nc"]) == "cc-by-nc-4.0"


def test_licence_lue_dans_les_tags_et_mise_en_minuscules(fiches):
    # card_data vaut None : la licence se trouve dans le tag "license:MIT".
    assert extraire_licence(fiches["sentiment-sharde"]) == "mit"


def test_licence_absente(fiches):
    assert extraire_licence(fiches["sans-licence"]) == "inconnue"
