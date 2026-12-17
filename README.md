# Module 8, jour 2 : choisir un modèle sur le Hub Hugging Face

Mboka Pay veut repérer automatiquement les messages mécontents de ses clients. Votre travail : explorer le Hub,
comparer trois modèles candidats et rédiger une note de sélection argumentée.

## Démarrer

```bash
git clone <url-de-votre-depot>
cd <votre-depot>
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Où intervenir

| Fichier | Étapes | Niveau |
| --- | --- | --- |
| `hub_explorer.py` | 1 à 4 : lire une fiche modèle | 1 |
| `hub_explorer.py` | 5 et 6 : interroger le Hub | 2 |
| `selection.json` | 7 : les trois candidats et le modèle retenu | 3 |
| `NOTE_SELECTION.md` | 8 : la note de sélection | 3 |

Les commentaires `ÉTAPE` dans le code indiquent quoi faire. Ne renommez ni les fonctions ni les fichiers.

## Vérifier votre travail

```bash
python -m pytest tests/test_etape1_licence.py   # une étape
python noter.py                                  # toutes les étapes, avec la note
```

Une fois les étapes 5 et 6 terminées, l'outil fonctionne en ligne de commande :

```bash
python hub_explorer.py --rechercher text-classification fr
python hub_explorer.py <organisation/modele>
```

À chaque `git push`, GitHub Actions relance la correction automatique. La note s'affiche dans l'onglet
**Actions** de votre dépôt, dans le résumé du job. L'étape 7 compare vos données à celles du vrai Hub.

## Évaluation (sur 10)

Participation 2 points (coach), niveau 1 : 4 points, niveau 2 : 2 points, niveau 3 : 2 points.
De 8 à 10 : prêt ; de 5 à 7 : à consolider ; de 0 à 4 : non prêt.
