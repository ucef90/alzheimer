# Projet Alzheimer - Description du projet

## Vue d'ensemble

Ce projet contient un pipeline complet de preprocessing, d'analyse exploratoire et de modélisation pour des données Alzheimer. Il inclut des notebooks, des fichiers de documentation et un module Python pour entraîner et sérialiser un modèle ML.

## Contenu principal

### 1. Fichiers de données

- `AED_rows.csv` : données brutes initiales.
- `data_processed/X_train.csv`, `data_processed/X_test.csv` : jeux de features après preprocessing.
- `data_processed/y_train.csv`, `data_processed/y_test.csv` : cibles associées.
- `data_processed/transformers.pkl` : artefact de transformation enregistré par le pipeline.
- `data_processed/preprocessing_report.png` : rapport visuel du preprocessing.

### 2. Notebooks

#### `notebooks/EDA_alzheimer.ipynb`

Ce notebook contient l'analyse exploratoire des données avant preprocessing. Il comprend :

- description du dataset ADNI,
- statistiques globales sur les variables,
- analyse de la distribution des classes,
- visualisations des relations entre features,
- recommandations pour le preprocessing et la modélisation.

#### `notebooks/Preprocessing_alzheimer.ipynb`

Ce notebook exécute le pipeline de preprocessing complet. Il inclut :

- chargement des données brutes,
- remplacement des codes ADNI spéciaux (-4, -1) par `NaN`,
- filtrage des enregistrements invalides,
- sélection des variables principales,
- imputation des valeurs manquantes,
- encodage des variables catégorielles,
- feature engineering (BMI, BP_Ratio, Pulse_Pressure),
- détection d'outliers,
- normalisation des features,
- séparation train/test stratifiée,
- export des fichiers preprocessés.

#### `notebooks/Modeling_alzheimer.ipynb`

Ce notebook réalise l'étape de modélisation qui suit l'EDA et le preprocessing. Il inclut :

- chargement des données preprocessées dans `data_processed/`,
- construction d'un pipeline Scikit-learn pour preprocessing et modélisation,
- comparaison de plusieurs modèles (LogisticRegression, RandomForest, HistGradientBoosting),
- sélection du meilleur modèle,
- évaluation sur le jeu de test,
- sauvegarde du modèle et des métriques,
- cellule d'inférence finale pour prédire de nouveaux exemples.

### 3. Script de modélisation

#### `scripts/modeling_pipeline.py`

Ce script Python implémente le pipeline ML complet, identique au notebook de modélisation :

- lecture des jeux `X_train`, `X_test`, `y_train`, `y_test`,
- construction d'un préprocesseur avec imputation et scaling pour les variables numériques,
- encodage `OneHotEncoder` pour les colonnes catégorielles,
- création de pipelines ML pour trois modèles :
  - `LogisticRegression`,
  - `RandomForestClassifier`,
  - `HistGradientBoostingClassifier`,
- comparaison des modèles avec validation croisée (score F1),
- sélection du meilleur modèle,
- option de tuning avec `GridSearchCV`,
- entraînement final,
- évaluation du modèle sur le jeu de test (accuracy, precision, recall, F1, ROC AUC),
- sauvegarde du pipeline complet dans `models/` avec metadata JSON.

### 4. Documentation et guides

- `GUIDE_UTILISATION.md` : guide utilisateur du pipeline et des étapes à suivre.
- `GUIDE_TECHNIQUE_INSTALLATION.md` : guide technique avec installation, architecture et scripts.
- `FICHE_PROJET_ALZHEIMER.md` : fiche projet détaillée, objectifs, architecture et roadmap.
- `COMPARISON_AVANT_APRES.md` : comparaison des résultats avant/après preprocessing.
- `PREPROCESSING_AMELIORATIONS.md` : résumé des améliorations apportées au preprocessing.
- `RESUME_AMELIORATIONS.md` / `RESUME_EXECUTIF.md` : synthèses et résumé exécutif du projet.
- `INDEX_ET_NAVIGATION.md` : plan de navigation du projet et inventaire des documents.
- `SUMMARY.py` : script résumé présentant l'état du projet et les métriques clés.

### 5. Autres dossiers

- `.venv/` : environnement virtuel Python (ne pas versionner normalement).
- `.vscode/` : configuration VS Code.
- `models/` : emplacement des modèles sauvegardés par `modeling_pipeline.py`.

## Comment utiliser

1. Activer l'environnement Python :
   ```powershell
   & ".\.venv\Scripts\Activate.ps1"
   ```
2. Exécuter le notebook de preprocessing :
   - `notebooks/Preprocessing_alzheimer.ipynb`
3. Lancer le module de modélisation :
   ```powershell
   python modeling_pipeline.py
   ```
4. Pour tester l'hyperparamétrage :
   ```powershell
   python modeling_pipeline.py --tune
   ```

## Résumé des fichiers clés

- `scripts/modeling_pipeline.py` : modélisation, évaluation, et sauvegarde du modèle.
- `notebooks/EDA_alzheimer.ipynb` : analyse exploratoire.
- `notebooks/Preprocessing_alzheimer.ipynb` : pipeline de preprocessing.
- `notebooks/Modeling_alzheimer.ipynb` : modélisation, comparaison de modèles, évaluation et inference.
- `data_processed/` : données prêtes pour modélisation.
- `models/` : modèles sérialisés et metadata.

## Notes

- Le projet est structuré pour séparer le preprocessing et la modélisation.
- Les notebooks sont dédiés à l'analyse et à la préparation des données.
- Le module Python permet d'entraîner rapidement, comparer et enregistrer le meilleur modèle.
