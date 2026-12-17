"""Explorateur du Hub Hugging Face : lire une fiche modèle et comparer des candidats.

Usage en ligne de commande (une fois les étapes 1 à 6 terminées) :
    python hub_explorer.py <id_modele> [<id_modele> ...]
    python hub_explorer.py --rechercher text-classification fr

Les commentaires ÉTAPE vous indiquent où intervenir. Ne changez ni le nom
ni la signature des fonctions : la correction automatique les appelle.
"""

from __future__ import annotations

import sys

from huggingface_hub import HfApi

# Nombre d'octets occupés par UN paramètre selon son type de données.
OCTETS_PAR_PARAMETRE = {
    "float32": 4,
    "float16": 2,
    "bfloat16": 2,
    "int8": 1,
    "int4": 0.5,
}

# Licences considérées comme compatibles avec un usage commercial dans ce brief.
LICENCES_PERMISSIVES = {
    "apache-2.0",
    "mit",
    "bsd-2-clause",
    "bsd-3-clause",
    "cc-by-4.0",
    "openrail",
}


# ---------------------------------------------------------------------------
# NIVEAU 1 : lire une fiche modèle (fonctions hors ligne)
#
# `info` est l'objet renvoyé par HfApi().model_info(id, files_metadata=True).
# Attributs utiles : info.card_data (peut valoir None), info.card_data.license,
# info.tags (liste de chaînes), info.siblings (liste de fichiers avec
# .rfilename et .size), info.safetensors (peut valoir None, sinon .total).
# Astuce : explorez un vrai objet dans un terminal Python avant de coder.
# ---------------------------------------------------------------------------


def extraire_licence(info) -> str:
    """Renvoie la licence d'un modèle, en minuscules, ou "inconnue".

    ÉTAPE 1 :
    - Cherchez d'abord la licence déclarée dans la carte du modèle (card_data).
    - Si elle est absente, cherchez un tag de la forme "license:xxx".
    - Si rien n'est trouvé, renvoyez "inconnue".
    - Le résultat est toujours en minuscules ("license:MIT" donne "mit").
    """
    raise NotImplementedError("ÉTAPE 1 à compléter")


def taille_poids_octets(info) -> int:
    """Taille, en octets, des poids PyTorch réellement téléchargés par Transformers.

    ÉTAPE 2 :
    - Un dépôt contient souvent les mêmes poids dans plusieurs formats
      (.safetensors, .bin, .h5, .onnx...). On ne télécharge qu'un seul format.
    - Ne gardez que les fichiers à la racine du dépôt (sans "/" dans le nom).
    - S'il existe des fichiers .safetensors, additionnez uniquement ceux-là
      (attention aux modèles découpés en plusieurs morceaux).
    - Sinon, additionnez les fichiers .bin.
    - Une taille inconnue (None) compte pour 0.
    """
    raise NotImplementedError("ÉTAPE 2 à compléter")


def estimer_memoire_go(nb_parametres: int, dtype: str = "float32") -> float:
    """Mémoire nécessaire pour charger les poids, en Go (1 Go = 1024**3 octets).

    ÉTAPE 3 :
    - Utilisez OCTETS_PAR_PARAMETRE.
    - Arrondissez à 2 décimales.
    - Levez ValueError si le type est inconnu ou si nb_parametres est négatif.
    Exemple : 1 milliard de paramètres en float32 donne 3.73.
    """
    raise NotImplementedError("ÉTAPE 3 à compléter")


def usage_commercial_autorise(licence: str) -> bool:
    """True seulement si la licence fait partie de LICENCES_PERMISSIVES.

    ÉTAPE 4 :
    - La comparaison ne tient pas compte des majuscules ni des espaces autour.
    - Par prudence, une licence inconnue ou absente donne False.
    """
    raise NotImplementedError("ÉTAPE 4 à compléter")


# ---------------------------------------------------------------------------
# NIVEAU 2 : interroger le Hub
#
# Le paramètre `api` sert aux tests. Quand il vaut None, créez HfApi().
# ---------------------------------------------------------------------------


def infos_modele(model_id: str, api=None) -> dict:
    """Résumé d'un modèle du Hub.

    ÉTAPE 5 :
    - Appelez api.model_info(model_id, files_metadata=True)
      (sans files_metadata=True, les tailles de fichiers valent None).
    - Renvoyez un dictionnaire avec exactement ces clés :
        "id", "licence", "tache" (pipeline_tag), "telechargements", "likes",
        "nb_parametres" (info.safetensors.total, ou None),
        "taille_poids_go" (taille_poids_octets convertie en Go, 2 décimales),
        "memoire_float32_go" (estimer_memoire_go, ou None si paramètres inconnus),
        "usage_commercial" (bool).
    - Réutilisez vos fonctions du niveau 1.
    """
    raise NotImplementedError("ÉTAPE 5 à compléter")


def rechercher_candidats(tache: str, langue: str, limite: int = 10, api=None) -> list[str]:
    """Identifiants des modèles les plus téléchargés pour une tâche et une langue.

    ÉTAPE 6 :
    - Appelez api.list_models avec pipeline_tag=tache, filter=langue,
      sort="downloads" et limit=limite.
    - Renvoyez la liste des identifiants (attribut .id), au plus `limite`.
    """
    raise NotImplementedError("ÉTAPE 6 à compléter")


# ---------------------------------------------------------------------------
# Ligne de commande (fournie, ne pas modifier)
# ---------------------------------------------------------------------------


def _afficher(resume: dict) -> None:
    for cle, valeur in resume.items():
        print(f"  {cle:<20} {valeur}")


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[0] == "--rechercher":
        for model_id in rechercher_candidats(argv[1], argv[2]):
            print(model_id)
        return 0
    if not argv:
        print(__doc__)
        return 1
    for model_id in argv:
        print(model_id)
        _afficher(infos_modele(model_id))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
