"""ÉTAPE 2 : taille réelle des poids téléchargés."""

from hub_explorer import taille_poids_octets


def test_un_seul_format_est_compte(fiches):
    # safetensors, bin, h5 et onnx sont présents : seul le .safetensors compte.
    assert taille_poids_octets(fiches["sentiment-fr-mini"]) == 270_000_000


def test_repli_sur_les_fichiers_bin(fiches):
    assert taille_poids_octets(fiches["sentiment-multi-nc"]) == 2_460_000_000


def test_poids_decoupes_en_plusieurs_morceaux(fiches):
    assert taille_poids_octets(fiches["sentiment-sharde"]) == 5_000_000_000


def test_tailles_inconnues(fiches):
    assert taille_poids_octets(fiches["sans-licence"]) == 0
