#  Guide d'Utilisation - Preprocessing Alzheimer

##  Vue d'ensemble

Ce guide explique comment utiliser le pipeline de preprocessing optimisé pour préparer les données pour la modélisation ML.

---

##  Structure du Projet

```
alzheimer/
├── notebooks/
│   └── Preprocessing_alzheimer.ipynb      ← Pipeline principal
├── data_processed/                         ← Outputs
│   ├── X_train.csv                        (12,789 × 19)
│   ├── X_test.csv                         (3,198 × 19)
│   ├── y_train.csv                        (12,789 targets)
│   ├── y_test.csv                         (3,198 targets)
│   ├── transformers.pkl                   (Scaler + Encoders)
│   └── preprocessing_report.png           (Visualisations)
├── AED_rows.csv                           ← Données brutes
├── PREPROCESSING_AMELIORATIONS.md         (Détails améliorations)
└── guide_UTILISATION.md                   (Ce fichier)
```

---

## ️ Exécuter le Pipeline Complet

### Option 1: Notebook Jupyter

```bash
cd notebooks/
jupyter notebook Preprocessing_alzheimer.ipynb
```

Puis exécuter les cellules en séquence (Ctrl+Enter)

### Option 2: Script Python

```python
import subprocess
result = subprocess.run(['jupyter', 'nbconvert',
                        '--to', 'script',
                        'Preprocessing_alzheimer.ipynb'])
python Preprocessing_alzheimer.py
```

---

##  Étapes du Pipeline

### Étape 1: Chargement des Données

```python
# Charge AED_rows.csv (15,987 × 444)
# Affiche: dimensions, mémoire, types de données
```

**Output**: `df_raw`

---

### Étape 2: Remplacement Codes ADNI

```python
# -4 = missing, -1 = not applicable
# Remplacé par NaN pour traitement unifié
# 13,642 codes détectés et remplacés
```

**Output**: `df` (copy avec NaN)

---

### Étape 3: Filtrage Données Valides

```python
# Exclut les records avec DIAGNOSIS manquante
# 0 lignes supprimées
# Distribution finale: Class 0 (39.8%), Class 1 (60.2%)
```

**Output**: `df` (15,987 lignes valides)

---

### Étape 4: Sélection Variables Principales

```python
# Garde colonnes importantes:
# - Cognitive: TOTSCORE, MMSCORE, MMYEAR, MMMONTH
# - Physiological: VSWEIGHT, VSHEIGHT, VSBPSYS, etc.
# - Demographic: PTGENDER, PTEDUCAT, PTHAND, PTMARRY
# - Identifiers: RID, PTID, DIAGNOSIS, PHASE, VISCODE

# Réduction: 444 → 21 colonnes (95.3%)
```

**Output**: `df` (21 colonnes)

---

### Étape 5: Imputation Valeurs Manquantes

```python
# Top variables avec manquantes:
# - VSHEIGHT: 12,433 (77.8%)
# - PTEDUCAT: 12,291 (76.9%)
# - PTHAND: 12,291 (76.9%)
# - PTGENDER: 12,284 (76.8%)

# Stratégie:
# - Numériques: Moyenne (SimpleImputer)
# - Catégoriques: Mode (most_frequent)

# Résultat: 78,667 → 0 manquantes
```

**Output**: `df` (0 valeurs manquantes)

---

### Étape 6: Encodage Catégoriques

```python
# LabelEncoder sur 5 variables:
# - PTGENDER: 3 classes → [0, 1, 2]
# - PTEDUCAT: 18 classes → [0-17]
# - PTHAND: 3 classes → [0, 1, 2]
# - PTMARRY: 7 classes → [0-6]
# - PHASE: 5 classes → [0-4]
```

**Output**: `df` (variables encodées numériquement)

---

### Étape 7: Feature Engineering

```python
# Crée 3 nouvelles features basées sur le domaine médical:

# 1. BMI (Body Mass Index)
BMI = weight / (height/100)^2
Range: [16.5, 767.7]

# 2. BP_Ratio (Blood Pressure Ratio)
BP_Ratio = systolic / diastolic
Range: [0.57, 4.82]

# 3. Pulse_Pressure
Pulse_Pressure = systolic - diastolic
Range: [-55.0, 152.0]
```

**Output**: `df` (24 colonnes)

---

### Étape 8: Détection Outliers

```python
# Méthode IQR (Interquartile Range)
# Q1 = 25e percentile, Q3 = 75e percentile
# Outlier si: value < Q1 - 1.5*IQR ou value > Q3 + 1.5*IQR

# Outliers détectés (conservés):
# - PTMARRY: 3,838 (24.01%)
# - PTGENDER: 3,703 (23.16%)
# - VSHEIGHT: 3,554 (22.23%)

# Décision: Conservés (importance clinique)
```

**Output**: `df` (outliers non supprimés)

---

### Étape 9: Normalisation StandardScaler

```python
# StandardScaler: normalize to mean=0, std=1
# Formule: x_scaled = (x - mean) / std

# Résultat:
# - Mean: -0.000000 ≈ 0 
# - Std: 1.000031 ≈ 1 
# - Range: [-7.83, 12.07]

# 19 features normalisées
# (RID, PTID, DIAGNOSIS exclus)
```

**Output**: `df` (features normalisées), `scaler` object

---

### Étape 10: Train/Test Split

```python
# Configuration:
# - Test size: 20%
# - Random state: 42 (reproducibilité)
# - Stratify: Oui (préserve proportions)

# Résultats:
# X_train: (12,789, 19)
# X_test: (3,198, 19)
# y_train: (12,789,)
# y_test: (3,198,)

# Distribution préservée:
# - Train: Class 0 (39.8%), Class 1 (60.2%)
# - Test: Class 0 (39.8%), Class 1 (60.2%)
```

**Output**: `X_train, X_test, y_train, y_test`

---

### Étape 11: Export et Sauvegarde

```python
# Fichiers CSV:
X_train.to_csv('data_processed/X_train.csv')
X_test.to_csv('data_processed/X_test.csv')
y_train.to_csv('data_processed/y_train.csv')
y_test.to_csv('data_processed/y_test.csv')

# Transformateurs (pickle):
transformers = {
    'scaler': scaler,
    'label_encoders': label_encoders,
    'feature_names': X.columns.tolist(),
    'target_name': 'DIAGNOSIS'
}
with open('data_processed/transformers.pkl', 'wb') as f:
    pickle.dump(transformers, f)
```

**Output**: 6 fichiers sauvegardés

---

### Étape 12: Visualisations et Rapport

```python
# Génère: preprocessing_report.png
# Contient 4 graphiques:
# 1. Distribution Classes (Train vs Test)
# 2. Top Variables Manquantes
# 3. Proportion Train/Test (80/20)
# 4. Réduction Feature Space (444 → 19)
```

**Output**: `preprocessing_report.png`

---

##  Utiliser les Données Preprocessées

### Charger les Datasets:

```python
import pandas as pd
import pickle

# Charger données
X_train = pd.read_csv('data_processed/X_train.csv')
X_test = pd.read_csv('data_processed/X_test.csv')
y_train = pd.read_csv('data_processed/y_train.csv').squeeze()
y_test = pd.read_csv('data_processed/y_test.csv').squeeze()

# Charger transformateurs
with open('data_processed/transformers.pkl', 'rb') as f:
    transformers = pickle.load(f)
```

### Entraîner un Modèle:

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Créer et entraîner
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Évaluer
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f}")

# Matrice confusion
cm = confusion_matrix(y_test, y_pred)
print(f"Confusion Matrix:\n{cm}")
```

### Appliquer sur Nouvelles Données:

```python
# 1. Charger nouvelles données
new_data = pd.read_csv('new_patients.csv')

# 2. Appliquer mêmes transformations
scaler = transformers['scaler']
label_encoders = transformers['label_encoders']

# Encoder variables catégoriques
for col, encoder in label_encoders.items():
    if col in new_data.columns:
        new_data[col] = encoder.transform(new_data[col].astype(str))

# Normaliser features numériques
feature_names = transformers['feature_names']
new_data_scaled = scaler.transform(new_data[feature_names])

# 3. Prédire
predictions = model.predict(new_data_scaled)
probabilities = model.predict_proba(new_data_scaled)

print(f"Prédictions: {predictions}")
print(f"Probabilités: {probabilities}")
```

---

##  Statistiques Clés

| Métrique            | Valeur        |
| ------------------- | ------------- |
| Total samples       | 15,987        |
| Train samples       | 12,789 (80%)  |
| Test samples        | 3,198 (20%)   |
| Features finales    | 19            |
| Classe 0 (Contrôle) | 6,369 (39.8%) |
| Classe 1 (Patients) | 9,618 (60.2%) |
| Valeurs manquantes  | 0 (imputes)   |
| Outliers conservés  | 18 variables  |
| Features engineered | 3 nouvelles   |

---

##  Troubleshooting

### Erreur: "File not found: AED_rows.csv"

```python
# Solution: Exécuter depuis le dossier alzheimer/
import os
os.chdir('chemin/vers/alzheimer')
```

### Erreur: "Module not found: sklearn"

```bash
pip install scikit-learn pandas numpy matplotlib seaborn
```

### Reproductibilité échouée:

```python
# S'assurer du random_state
np.random.seed(42)
from sklearn.utils import shuffle
df = shuffle(df, random_state=42)
```

### Transformateurs incompatibles:

```python
# Régénérer pickle avec version Python identique
# ou usage de format ONNX (Open Neural Network Exchange) pour portabilité
```

---

##  Ressources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Data Science Best Practices](https://machinelearningmastery.com/)

---

##  Checklist Avant Modélisation

- [ ] Tous les fichiers generés présents
- [ ] X_train shape: (12789, 19)
- [ ] X_test shape: (3198, 19)
- [ ] Pas de valeurs NaN/Inf restantes
- [ ] Distribution classes équilibrée
- [ ] Transformateurs loadables
- [ ] Rapport PNG généré
- [ ] Documentation lue et comprise

---

**Pipeline validé et prêt pour production! **
