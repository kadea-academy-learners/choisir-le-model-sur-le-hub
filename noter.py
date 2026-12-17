"""Calcule la note automatique de la pratique, étape par étape.

Usage : python noter.py
La participation (2 points) est notée par le coach et s'ajoute à ce total.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent

# (numéro, niveau, points, intitulé, fichier de test)
ETAPES = [
    (1, 1, 1, "Extraire la licence", "tests/test_etape1_licence.py"),
    (2, 1, 1, "Taille réelle des poids", "tests/test_etape2_taille.py"),
    (3, 1, 1, "Estimer la mémoire", "tests/test_etape3_memoire.py"),
    (4, 1, 1, "Usage commercial", "tests/test_etape4_commercial.py"),
    (5, 2, 1, "Résumé d'un modèle du Hub", "tests/test_etape5_infos.py"),
    (6, 2, 1, "Rechercher des candidats", "tests/test_etape6_recherche.py"),
    (7, 3, 1, "selection.json complet et cohérent", "tests/test_etape7_selection.py"),
    (8, 3, 1, "Note de sélection argumentée", "tests/test_etape8_note.py"),
]
PARTICIPATION = 2


def lancer(fichier: str) -> bool:
    resultat = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider", fichier],
        cwd=RACINE,
        capture_output=True,
        text=True,
    )
    return resultat.returncode == 0


def appreciation(note_sur_10: int) -> str:
    if note_sur_10 >= 8:
        return "prêt"
    if note_sur_10 >= 5:
        return "à consolider"
    return "non prêt"


def main() -> int:
    lignes = ["| Étape | Niveau | Intitulé | Résultat | Points |", "| --- | --- | --- | --- | --- |"]
    total = 0
    maximum = 0
    niveaux_valides = {1: True, 2: True, 3: True}
    for numero, niveau, points, intitule, fichier in ETAPES:
        ok = lancer(fichier)
        gagnes = points if ok else 0
        total += gagnes
        maximum += points
        niveaux_valides[niveau] &= ok
        lignes.append(f"| {numero} | {niveau} | {intitule} | {'réussie' if ok else 'à reprendre'} | {gagnes}/{points} |")

    niveau_atteint = 0
    for n in (1, 2, 3):
        if niveaux_valides[n]:
            niveau_atteint = n
        else:
            break

    resume = [
        "## Correction automatique",
        "",
        *lignes,
        "",
        f"**Total automatique : {total}/{maximum}.** Niveau atteint : {niveau_atteint}.",
        "",
        f"La participation ({PARTICIPATION} points) est notée par le coach.",
        f"Avec la participation complète : {total + PARTICIPATION}/10 ({appreciation(total + PARTICIPATION)}).",
        f"Sans participation : {total}/10 ({appreciation(total)}).",
    ]
    texte = "\n".join(resume)
    print(texte)
    sortie = os.environ.get("GITHUB_STEP_SUMMARY")
    if sortie:
        with open(sortie, "a", encoding="utf-8") as f:
            f.write(texte + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
