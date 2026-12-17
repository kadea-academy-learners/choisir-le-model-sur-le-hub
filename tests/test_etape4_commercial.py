"""ÉTAPE 4 : la licence autorise-t-elle un usage commercial ?"""

import pytest

from hub_explorer import usage_commercial_autorise


@pytest.mark.parametrize("licence", ["apache-2.0", "mit", "bsd-3-clause", "cc-by-4.0", "openrail"])
def test_licences_permissives(licence):
    assert usage_commercial_autorise(licence) is True


@pytest.mark.parametrize("licence", ["Apache-2.0", "  MIT  "])
def test_majuscules_et_espaces(licence):
    assert usage_commercial_autorise(licence) is True


@pytest.mark.parametrize(
    "licence", ["cc-by-nc-4.0", "cc-by-nc-sa-4.0", "inconnue", "other", "llama3", "", None]
)
def test_licences_refusees_par_prudence(licence):
    assert usage_commercial_autorise(licence) is False
