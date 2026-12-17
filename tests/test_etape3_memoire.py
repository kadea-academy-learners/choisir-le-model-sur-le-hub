"""ÉTAPE 3 : estimer la mémoire nécessaire pour charger un modèle."""

import pytest

from hub_explorer import estimer_memoire_go


@pytest.mark.parametrize(
    "nb_parametres, dtype, attendu",
    [
        (1_000_000_000, "float32", 3.73),
        (1_000_000_000, "float16", 1.86),
        (1_000_000_000, "bfloat16", 1.86),
        (1_000_000_000, "int8", 0.93),
        (1_000_000_000, "int4", 0.47),
        (67_000_000, "float32", 0.25),
        (0, "float32", 0.0),
    ],
)
def test_estimation(nb_parametres, dtype, attendu):
    assert estimer_memoire_go(nb_parametres, dtype) == pytest.approx(attendu, abs=0.001)


def test_float32_par_defaut():
    assert estimer_memoire_go(1_000_000_000) == pytest.approx(3.73, abs=0.001)


def test_type_inconnu():
    with pytest.raises(ValueError):
        estimer_memoire_go(1_000, "float64x")


def test_nombre_negatif():
    with pytest.raises(ValueError):
        estimer_memoire_go(-5)
