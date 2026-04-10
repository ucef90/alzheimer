# Projet Alzheimer

## Vue d'ensemble

Ce depot contient un pipeline ML pour un cas Alzheimer avec preprocessing, modelisation, serialisation des artefacts et interface web de pilotage.

Le projet n'est plus limite aux notebooks. Il peut maintenant etre utilise comme une petite application operationnelle pour :

- suivre les performances du dernier modele sauvegarde,
- consulter un tableau de bord des donnees et metriques,
- lancer une prediction unitaire via formulaire,
- lancer des predictions batch via import CSV,
- parcourir le registre des modeles disponibles.

## Structure principale

- `modeling_pipeline.py` : script principal d'entrainement et d'evaluation.
- `scripts/modeling_pipeline.py` : variante du pipeline cote scripts.
- `app.py` : serveur web local de l'interface applicative.
- `alzheimer_app/config.py` : configuration de chemins.
- `alzheimer_app/services.py` : chargement des artefacts, datasets et predictions.
- `web/` : frontend HTML, CSS et JavaScript de l'interface.
- `data_processed/` : jeux de donnees preprocesses.
- `models/` : modeles serialises et metadonnees JSON.
- `notebooks/` : EDA, preprocessing et experimentation.

## Lancement rapide

1. Activer l'environnement virtuel :

```powershell
& ".\.venv\Scripts\Activate.ps1"
```

2. Installer les dependances :

```powershell
python -m pip install -r requirements.txt
```

3. Entrainer ou re-entrainer un modele :

```powershell
python modeling_pipeline.py
```

4. Lancer l'interface :

```powershell
python app.py
```

Ou via le script :

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start_app.ps1
```

## Interface web

L'interface propose 4 zones principales :

- `Pilotage` : resume des KPI, rapport de classification et distribution des classes.
- `Prediction unitaire` : formulaire complet base sur le schema de `X_train.csv`.
- `Prediction batch` : upload CSV puis export des predictions.
- `Registry` : historique des modeles detectes dans `models/`.

## Dependances

Les dependances applicatives sont declarees dans `requirements.txt`.

## Notes

- Le dernier modele disponible est detecte automatiquement depuis les fichiers `*_metadata.json`.
- L'application attend un schema d'entree identique a celui de `data_processed/X_train.csv`.
- Les notebooks restent utiles pour l'analyse, mais ne sont plus necessaires pour l'usage standard de l'application.
