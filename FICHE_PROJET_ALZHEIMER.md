# **FICHE PROJET : PLATEFORME DE PRÉDICTION PRÉCOCE DE LA MALADIE D'ALZHEIMER**

---

## **1. TITRE DU PROJET**

**Conception et développement d'une plateforme data pour la prédiction précoce de la maladie d'Alzheimer par Machine Learning**

---

## **2. CONTEXTE**

### 2.1 Contexte médical et démographique

La maladie d'Alzheimer est une pathologie neurodégénérative progressive représentant **60 à 80 % des cas de démence**. Elle affecte :

- Les fonctions cognitives (mémoire, attention, raisonnement)
- L'autonomie fonctionnelle
- La qualité de vie du patient et de ses proches

Avec le **vieillissement de la population mondiale**, l'incidence d'Alzheimer augmente exponentiellement :

- **57 millions** de personnes atteintes dans le monde (2023)
- **130 millions** attendus en 2050
- Coûts sociaux et médicaux majeurs

### 2.2 Enjeux cliniques et médico-sociaux

**Diagnostic actuel (problématique)** :

- Découverte souvent **tardive**, après 65-70 ans
- Repose sur des examens cliniques longs et coûteux
- Les biomarqueurs sont peu accessibles
- À ce stade, les dégâts neurologiques sont déjà importants
- Peu de possibilités thérapeutiques curatives

**Bénéfices attendus d'une détection précoce** :

- Identification des patients à risque avant symptômes cliniques
- Amélioration du suivi médical et des stratégies de prévention
- Prise en charge anticipée (cognitive, médicale, psycho-sociale)
- Optimisation des ressources hospitalières
- Opportunités pour futurs traitements précoces

### 2.3 Contexte technologique et données disponibles

Les établissements de santé possèdent des **données cliniques riches mais sous-exploitées** :

- Antécédents médicaux et familiaux
- Résultats de tests cognitifs (MMSE, tests verbaux, etc.)
- Données d'imagerie cérébrale (IRM avec mesures de volume, épaisseur corticale)
- Marqueurs biologiques (biologiques, génétiques)
- Données démographiques et socio-économiques
- Suivi longitudinal sur plusieurs années

**Opportunité** : Exploiter ces données + Machine Learning => **Modèle prédictif performant**

---

## **3. PROBLÉMATIQUE**

### Question centrale

**« Comment concevoir une plateforme data complète et opérationnelle capable de prédire précocement le risque d'Alzheimer chez un patient, en exploitant l'IA et les données cliniques disponibles, tout en maintenant l'éthique, la transparence et en supportant les médecins dans leurs décisions ? »**

### Enjeux clés

| Enjeu           | Défi                                                            |
| --------------- | --------------------------------------------------------------- |
| **Médical**     | Identification précoce et fiable des patients à risque          |
| **Éthique**     | IA comme outil d'aide, jamais remplaçant du diagnostic clinique |
| **Technique**   | Intégration de données hétérogènes et gestion qualité           |
| **Scalabilité** | Déployer via une plateforme accessible et performante           |
| **Conformité**  | Respect RGPD, anonymisation, sécurité données sensibles         |

---

## **4. OBJECTIFS MÉTIER**

### 4.1 Objectifs primaires

1. **Prédiction clinique** : Développer un algorithme capable de prédire le diagnostic d'Alzheimer avec une précision ≥ 85 %
2. **Aide à la décision médicale** : Mettre à disposition des cliniciens un score de risque quantifié pour chaque patient
3. **Optimisation du diagnostic** : Réduire le temps d'accès au diagnostic de 30 à 50 %
4. **Prévention et anticipation** : Aider à la prise en charge précoce et au suivi des patients à risque
5. **Recherche clinique** : Fournir une plateforme pour valider les facteurs de risque et modèles prédictifs

### 4.2 Objectifs secondaires

- Améliorer la qualité de la prise en charge en institution
- Soutenir l'éducation des patients et proches
- Contribuer à la recherche épidémiologique
- Réduire les coûts de diagnostic par détection précoce

---

## **5. OBJECTIFS TECHNIQUES**

### 5.1 Architecture et infrastructure

- **Pipeline data complet** : ETL, nettoyage, enrichissement, validation qualité
- **Base de données sécurisée** : Stockage centralisé et auditée des données
- **Modèles ML performants** : Entraînement et optimisation de plusieurs architectures
- **API REST sécurisée** : Exposition des prédictions aux applications métier
- **Interface utilisateur** : Dashboard simple et intuitif pour les cliniciens
- **Monitoring et versioning** : Traçabilité, reproductibilité, déploiement versionnés

### 5.2 Exigences de performance

| Critère                          | Cible                |
| -------------------------------- | -------------------- |
| **Précision globale**            | ≥ 85 %               |
| **Sensibilité (vrais positifs)** | ≥ 80 %               |
| **Spécificité (vrais négatifs)** | ≥ 85 %               |
| **Temps de prédiction**          | < 500 ms par patient |
| **Disponibilité API**            | 99.5 % (SLA cible)   |
| **Latence requête API**          | < 1 sec (p95)        |

### 5.3 Exigences non-fonctionnelles

- **Sécurité** : Chiffrement des données, contrôle d'accès, audit trails
- **Conformité RGPD** : Anonymisation, droit à l'oubli, consentement
- **Scalabilité** : Support de 10 000+ patients
- **Maintenabilité** : Code documenté, tests unitaires et intégration ≥ 80 %
- **Explicabilité** : Modèles interprétables (shapley values, feature importance)

---

## **6. DONNÉES EXPLOITÉES**

### 6.1 Source : Base de données ADNI (Alzheimer's Disease Neuroimaging Initiative)

**Fichier principal** : `AED_rows.csv`

### 6.2 Classes de variables disponibles

#### A. **Données démographiques**

- Âge, sexe, niveau d'éducation
- Statut marital, langue maternelle
- Site clinique, identifiant patient

#### B. **Diagnostic cible (variable dépendante)**

- **DIAGNOSIS** : Classification en 3 catégories
  - `0` = Cognitively Normal (CN) - Témoin sain
  - `1` = Mild Cognitive Impairment (MCI) - Déclin cognitif léger
  - `-4` = Alzheimer's Disease (AD) / Missing => recodage en problématique

#### C. **Variables cliniques et d'antécédents**

- **Antécédents familiaux** : MOTHdem (démence mère), FATHDEM (démence père)
- **Antécédents médicaux** : MHPSYCH, MH2NEURL, MH3HEAD, MH4CARD, MH5RESP, etc. (~20 variables)
- **Historique** : MH14ALCH, MH15DRUG, MH16SMOK

#### D. **Variables cognitives et neuro-psychologiques**

- **MMSE** (Mini-Mental State Exam)
  - TOTSCORE, TOTAL13
  - Tests partiels : WORD1, WORD2, WORD3, MMWATCH, MMPENCIL, MMREPEAT, MMHAND, etc.
- **Prédicteurs** : Score cognitif composite

#### E. **Variables physiologiques (bilan vital)**

- Poids (VSWEIGHT), hauteur (VSHEIGHT)
- Tension artérielle (VSBPSYS, VSBPDIA)
- Pouls (VSPULSE), fréquence respiratoire (VSRESP)
- Température corporelle (VSTEMP)

#### F. **Données d'imagerie IRM (160+ variables)**

- **Champs magnétiques** : 1.5T et 3T
- **Mesures de volume** : ST101CV, ST102CV, ST103CV, ... (volumes de régions cérébrales)
- **Surface corticale** : Épaisseur corticale par région
- **Asymétrie structurelle** : ST101TA, ST102TA, ...
- **Asymétrie de surface** : ST101SA, ST102SA, ...

#### G. **Données de suivi temporel**

- **PHASE** : Baseline (**bl**), 6 mois (**m06**), 12 mois (**m12**), 24 mois (**m24**), etc.
- **VISCODE** : Code de visite
- **VISDATE** : Date examen
- Suivi longitudinal : Évolution patient au fil du temps

### 6.3 Volume et qualité

- **Volume** : Plusieurs milliers de visites multi-temporelles
- **Complétude** : Certaines variables manquantes (balisées par -4, -1, cellules vides)
- **Données codées** : Mix de variables continues et catégoriques
- **Fiabilité** : Données publiques, préalablement nettoyées par ADNI consortium

---

## **7. PIPELINE DATA ENVISAGÉ**

### 7.1 Architecture générale

```
[Données brutes]
    ↓
[Ingestion & Stockage] → Base de données
    ↓
[Nettoyage & Préparation]
    ↓
[Feature Engineering]
    ↓
[Normalisation & Sélection features]
    ↓
[Train / Test Split]
    ↓
[Entraînement & Validation ML]
    ↓
[Évaluation & Sélection modèle]
    ↓
[Déploiement API]
    ↓
[Monitoring & Réentraînement]
```

### 7.2 Étapes détaillées

#### **Étape 1 : Ingestion et Stockage**

- Chargement `AED_rows.csv` depuis source
- Validation du schéma (colonnes, types de données)
- Stockage en **PostgreSQL** ou **MongoDB**
- Versioning des datasets

#### **Étape 2 : Nettoyage et Préparation**

- **Gestion des valeurs manquantes** :
  - Imputation par médiane/mode (variables continues/catégoriques)
  - Suppression lignes avec > 30% données manquantes
  - Analyse d'imputabilité par variable
- **Détection et traitement des anomalies** :
  - Valeurs aberrantes (ex : âge = -1)
  - Incohérences temporelles
  - Doublons patients/visites
- **Recodage des variables** :
  - DIAGNOSIS : recodage cible (2 classes : Sain vs Alzheimer/MCI)
  - Encode variables catégoriques
  - Normalisation des unités (poids, tension)

#### **Étape 3 : Feature Engineering**

- **Features temporelles** : Évolution MMSE entre visites, pente déclin cognitif
- **Features composites** :
  - Ratio volumes cérébraux (hippocampe/total)
  - Indice IMC à partir poids/hauteur
  - Score agrégé antécédents médicaux
- **Features démographiques** : One-hot encoding (sexe, site), scaling (âge)
- **Sélection features** : Information gain, corrélation avec cible

#### **Étape 4 : Normalisation et Sélection**

- **Normalisation** : StandardScaler (μ=0, σ=1) ou MinMaxScaler
- **Sélection features** :
  - Corrélation > 0.7 avec cible
  - Variance threshold > 0.01
  - Méthodes : SelectKBest, RFE, Lasso
- **Équilibrage classes** : SMOTE si déséquilibre cible

#### **Étape 5 : Train / Test Split**

- **Train 70%** (passé) : Données < date T-6mois
- **Validation 15%** : Données T-6mois à T-3mois
- **Test 15%** (futur) : Données > T-3mois
- **Stratification** : Maintenir ratio classe dans chaque split

#### **Étape 6 : Entraînement ML**

(voir section 8)

#### **Étape 7 : Déploiement et Exposur API**

- Modèle sérialisé (pickle, ONNX)
- Endpoint REST `/predict` acceptant JSON patient
- Retour : Probabilité Alzheimer + explications
- Versioning des modèles

#### **Étape 8 : Monitoring et Maintenance**

- Suivi **drift** modèle (performance, distribution features)
- **Réentraînement** mensuel/trimestriel
- **Audit trail** : traçabilité requêtes, prédictions, feedbacks
- **Alertes** : Performance < seuil

---

## **8. MÉTHODES DE MACHINE LEARNING POSSIBLES**

### 8.1 Approches recommandées

#### **1. Régression Logistique (baseline)**

-  **Avantages** : Interprétable, rapide, coefficients directs
-  **Limitations** : Suppose séparation linéaire
- **Cas d'usage** : Modèle de référence, explications simples

#### **2. Random Forest**

-  **Avantages** : Robuste, gère non-linéarité, feature importance, parrallélisable
-  **Limitations** : Moins interprétable, risque surapprentissage
- **Cas d'usage** : Modèle production principal

#### **3. Gradient Boosting (XGBoost, LightGBM)**

-  **Avantages** : Performance élevée, robuste, gestion déséquilibre, SHAP compatible
-  **Limitations** : Hyperparamètres nombreux, temps entraînement
- **Cas d'usage** : Optimisation performance, compétitions

#### **4. Support Vector Machine (SVM)**

-  **Avantages** : Robuste, bon avec dimensionnalité haute
-  **Limitations** : Moins interprétable, hyperparamètres sensibles
- **Cas d'usage** : Alternative complémentaire

#### **5. Deep Learning (Réseau de neurones)**

-  **Avantages** : Capture patterns complexes, NLP/image si multimodale
-  **Limitations** : Données manquantes, risque surapprentissage, black-box
- **Cas d'usage** : Exploration future, données structurées enrichies

#### **6. Ensemble methods**

- **Voting / Stacking** : Combiner Logistic Reg + RF + XGBoost
-  Meilleure robustesse et généralisation

### 8.2 Stratégie d'optimisation

| Étape                      | Technique                                |
| -------------------------- | ---------------------------------------- |
| **Tuning hyperparamètres** | GridSearchCV, RandomizedSearchCV, Optuna |
| **Validation croisée**     | K-fold stratifié (k=5)                   |
| **Équilibrage classe**     | SMOTE, Class weights                     |
| **Regularization**         | L1/L2, Dropout (Deep Learning)           |
| **Sélection features**     | RFE, Feature importance based            |

### 8.3 Interprétabilité et explicabilité

- **SHAP values** : Explications par prédiction individuelle
- **LIME** : Approximation locale interprétable
- **Feature importance** : Contribution chaque variable
- **Partial dependence plots** : Relation feature-prédiction

---

## **9. ARCHITECTURE CIBLE DE LA PLATEFORME DATA**

### 9.1 Vue d'ensemble

```
┌─────────────────────────────────────────────────────────────┐
│                  PLATEFORME D'ALZHEIMER                     │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │ Fichier CSV │  │  HIS Hôpital │  │ API externe │         │
│  │  AED_rows   │  │  données     │  │   (DICOM)   │         │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘          │
│         │                │               │                   │
│         └────────────────┼───────────────┘                   │
│                          ↓                                    │
│         ┌────────────────────────────┐                       │
│         │   DATA INGESTION LAYER     │                       │
│         │  (Python, Airflow/Luigi)   │                       │
│         └────────────┬───────────────┘                       │
│                      ↓                                        │
│    ┌──────────────────────────────────┐                      │
│    │  DATABASE LAYER                  │                      │
│    │  - PostgreSQL (données)           │                      │
│    │  - MinIO/S3 (fichiers IRM)       │                      │
│    │  - Redis (cache)                  │                      │
│    └──────────────┬───────────────────┘                      │
│                   ↓                                           │
│    ┌──────────────────────────────────┐                      │
│    │  PROCESSING & ANALYTICS LAYER    │                      │
│    │  - Jupyter (EDA)                 │                      │
│    │  - Pandas, Scikit-learn          │                      │
│    │  - MLflow (experiments)          │                      │
│    │  - DVC (versioning)              │                      │
│    └──────────────┬───────────────────┘                      │
│                   ↓                                           │
│    ┌──────────────────────────────────┐                      │
│    │  MODEL LAYER                     │                      │
│    │  - Trained models (pkl/ONNX)     │                      │
│    │  - Model registry                │                      │
│    │  - SHAP explainer                │                      │
│    └──────────────┬───────────────────┘                      │
│                   ↓                                           │
│    ┌──────────────────────────────────┐                      │
│    │  API LAYER (FastAPI)             │                      │
│    │  - REST endpoints                │                      │
│    │  - Authentication (JWT)          │                      │
│    │  - Rate limiting                 │                      │
│    │  - Validation input              │                      │
│    └──────────────┬───────────────────┘                      │
│                   ↓                                           │
│    ┌──────────────────────────────────┐                      │
│    │  PRESENTATION LAYER              │                      │
│    │  - Dashboard (Power BI/Dash)     │                      │
│    │  - Web app (React/Vue)           │                      │
│    │  - Mobile app (optional)         │                      │
│    └──────────────────────────────────┘                      │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  CROSS-LAYERING CONCERNS                           │    │
│  │  • Security (TLS, RBAC, RGPD)                      │    │
│  │  • Monitoring (Prometheus, ELK)                    │    │
│  │  • Logging & Audit trails                          │    │
│  │  • CI/CD (GitHub Actions, Docker)                 │    │
│  │  • Infrastructure (Docker, Kubernetes, Cloud)      │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### 9.2 Composants détaillés

#### **A. Data Ingestion & Processing**

- **ETL Orchestration** : Airflow/Luigi (scheduling, retry, monitoring)
- **Data Quality** : Great Expectations (validation schéma, anomalies)
- **Versioning** : DVC pour versioning datasets

#### **B. Storage Layer**

- **PostgreSQL** : Données structurées patients (faits, dimensions)
- **MinIO/AWS S3** : Stockage fichiers IRM (blobs)
- **Redis** : Cache requêtes fréquentes, sessions
- **Data Lake** : Archivage données brutes

#### **C. Analytics & ML**

- **Jupyter Notebooks** : EDA, expérimentations
- **MLflow** : Tracking expériences, model registry
- **Scikit-learn** : Modèles ML classiques
- **SHAP/LIME** : Explicabilité
- **Hyperopt/Optuna** : Tuning hyperparamètres

#### **D. Model & Inference**

- **Model Serialization** : Pickle, ONNX, H2O
- **Model Registry** : Versioning, provenance
- **Batch Prediction** : Prédictions périodiques par lot
- **Real-time Inference** : API pour prédiction en ligne

#### **E. API (REST)**

- **Framework** : FastAPI (async, contratos OpenAPI)
- **Endpoints clés** :
  - `POST /api/v1/predict` : Prébiction patient unique
  - `POST /api/v1/batch-predict` : Lot patients
  - `GET /api/v1/patient/{id}/results` : Historique prédictions
  - `GET /api/v1/model/info` : Infos modèle (version, perf)
  - `GET /api/v1/explain/{prediction_id}` : Explications SHAP
- **Authentication** : JWT tokens
- **Rate limiting** : Throttling API
- **Documentation** : Swagger/OpenAPI auto-générée

#### **F. Presentation & User Interface**

- **Dashboard Clinicien** :
  - Saisie données patient
  - Affichage prédiction (score probabilité %)
  - Explications (features importants, comparaison population)
  - Historique suivi
- **Admin Dashboard** :
  - Monitoring modèle (performance, drift)
  - Gestion utilisateurs, audits
  - Logs système

#### **G. Security & Compliance**

- **Authentification** : SSO/OIDC, 2FA
- **Autorisation** : RBAC (Rôles utilisateurs)
- **Chiffrement** : TLS in-transit, AES-256 at-rest
- **RGPD** : Anonymisation, droit oubli, consentement
- **Audit** : Traçabilité logs, immuabilité audit trail

#### **H. Monitoring & Observability**

- **Métriques** : Prometheus (latency, throughput, errors)
- **Logs** : ELK Stack (Elasticsearch, Logstash, Kibana)
- **Alertes** : Performance degradation, anomalies
- **Model Drift** : Monitoring KPIs (accuracy, calibration)

#### **I. Infrastructure & DevOps**

- **Containerization** : Docker, docker-compose
- **Orchestration** : Kubernetes pour production
- **CI/CD** : GitHub Actions ou GitLab CI
- **Cloud** : AWS/GCP/Azure (scalabilité elastique)
- **Infrastructure-as-Code** : Terraform/Ansible

---

## **10. LIVRABLES ATTENDUS**

### **Phase 1 : Préparation (Mois 1-2)**

- [ ] Rapport d'analyse exploratoire (EDA)
- [ ] Dictionnaire de données complet
- [ ] Architecture technique détaillée et diagrammes
- [ ] Spécifications API (OpenAPI/Swagger)
- [ ] Charte qualité données et DR

### **Phase 2 : Développement (Mois 3-5)**

- [ ] Pipeline ETL production-ready
- [ ] Base de données (schéma SQL, indexation)
- [ ] Modèles ML entraînés et validés (rapport performances)
- [ ] API REST déployée sur serveur test
- [ ] Dashboard prototype (Power BI ou Dash)

### **Phase 3 : Optimisation et Déploiement (Mois 6-7)**

- [ ] Traçabilité explications ML (SHAP reports)
- [ ] Tests de charge et optimisations performance
- [ ] Documentation utilisateur (manuel clinicien)
- [ ] Conformité sécurité (audit, pen-testing)
- [ ] Plan de déploiement production

### **Phase 4 : Validation et Maintenance (Mois 8)**

- [ ] Tests acceptation utilisateurs
- [ ] Formation utilisateurs
- [ ] Déploiement production
- [ ] Monitoring 24/7, alertes
- [ ] Documentation architeture et code

### **Livrables clés documentaires**

1. **Cahier des charges fonctionnel et technique**
2. **Architecture logicielle (schémas) et data**
3. **Rapports de performances ML** (confusion matrix, ROC, AUC, SHAP)
4. **Guides d'utilisation** (cliniciens, admins, développeurs)
5. **Dossier de conformité** (RGPD, sécurité)
6. **Code source** (repo Git avec documentation)
7. **Plan maintenance et roadmap futur**

---

## **11. INDICATEURS DE PERFORMANCE DU PROJET**

### 11.1 Indicateurs techniques (KPIs ML)

| KPI                          | Cible  | Mesure                                        |
| ---------------------------- | ------ | --------------------------------------------- |
| **Précision (Accuracy)**     | ≥ 85 % | (TP+TN)/(TP+TN+FP+FN)                         |
| **Sensibilité (Recall/TPR)** | ≥ 80 % | TP/(TP+FN)                                    |
| **Spécificité (TNR)**        | ≥ 85 % | TN/(TN+FP)                                    |
| **Précision positive (PPV)** | ≥ 80 % | TP/(TP+FP)                                    |
| **F1-Score**                 | ≥ 0.80 | 2×(Precision×Recall)/(Precision+Recall)       |
| **AUC-ROC**                  | ≥ 0.88 | Area under ROC curve                          |
| **Log Loss**                 | ≤ 0.25 | -$\frac{1}{n}\sum (y\log p + (1-y)\log(1-p))$ |

### 11.2 Indicateurs de performance système

| KPI                        | Cible         | Mesure                          |
| -------------------------- | ------------- | ------------------------------- |
| **Latence API (p95)**      | < 1 sec       | Temps réponse prédiction        |
| **Throughput**             | ≥ 100 req/sec | Requêtes par seconde            |
| **Disponibilité (uptime)** | 99.5 %        | Availability SLA                |
| **Temps réponse batch**    | < 5 min       | Pour 1000 patients              |
| **Taille modèle**          | < 100 MB      | Taille fichier modèle sérialisé |

### 11.3 Indicateurs métiers et d'adoption

| KPI                            | Cible  | Mesure                            |
| ------------------------------ | ------ | --------------------------------- |
| **Taux d'utilisation**         | 80 %   | % cliniciens utilisant plateforme |
| **Satisfaction utilisateur**   | ≥ 4/5  | Survey NPS                        |
| **Réduction temps diagnostic** | -30 %  | Comparaison avant/après           |
| **Faux positifs**              | < 15 % | Cas prédiction incorrecte         |
| **Adhésion cliniciens**        | ≥ 70 % | Conformité recommandations modèle |

### 11.4 Indicateurs de qualité et conformité

| KPI                    | Cible  | Mesure                        |
| ---------------------- | ------ | ----------------------------- |
| **Couverture tests**   | ≥ 80 % | Unit + intégration tests      |
| **Documentation**      | 100 %  | Code documenté (docstrings)   |
| **Incidents sécurité** | 0      | Nombre breaches/mois          |
| **Incidents données**  | 0      | Perte/fuite données           |
| **Audit trail**        | 100 %  | Traçabilité toutes opérations |

---

## **12. RISQUES ET LIMITES**

### 12.1 Risques téchniques

| Risque                           | Impact    | Probabilité | Mitigation                             |
| -------------------------------- | --------- | ----------- | -------------------------------------- |
| **Qualité données insuffisante** | Moyen     | Haut        | Profiling données, nettoyage rigoureux |
| **Overfitting modèle**           | Moyen     | Moyen       | Validation croisée, regularization     |
| **Drift modèle en production**   | Haut      | Moyen       | Monitoring continu, réentraînement     |
| **Performance API insuffisante** | Moyen     | Faible      | Tests de charge, optimisations         |
| **Sécurité données patients**    | Très haut | Faible      | Chiffrement, RBAC, audits sécurité     |

### 12.2 Risques métiers

| Risque                           | Impact    | Probabilité | Mitigation                                        |
| -------------------------------- | --------- | ----------- | ------------------------------------------------- |
| **Faible adoption cliniciens**   | Haut      | Moyen       | Formation, interface ergonomique                  |
| **Biais algorithme**             | Très haut | Moyen       | Fairness audit, données équilibrées               |
| **Diagnostic incorrect**         | Très haut | Faible      | Validation rigoureuse, explications SHAP          |
| **Responsabilité légale**        | Très haut | Faible      | Documentation clair "outil aide", RGPD conformité |
| **Résistance organisationnelle** | Moyen     | Moyen       | Implication stakeholders tôt                      |

### 12.3 Limitations inhérentes

#### **A. Limitations données**

- **Biais population** : Dataset ADNI essentiellement population occidentale, caucasienne, âgée
- **Représentation**: Surreprésentation cas Alzheimer légers/MCI vs cas sévères
- **Données manquantes** : Certains patients avec mesures IRM incomplètes
- **Effet centre** : Variabilité entre sites (données collectées multiples hôpitaux)

#### **B. Limitations modèle**

- **Corrélation vs causalité** : ML capture associations, pas mécanismes biologiques
- **Généralisation** : Modèle entraîné sur données n'est pas universel (populations différentes)
- **Explications partielles** : SHAP utiles mais ne capturent pas toute complexité
- **Black-box partiellement** : Deep Learning difficile à expliquer

#### **C. Limitations cliniques**

- **Non-substitution diagnostic** : Outil aide, décision finale clinicien
- **Valeur diagnostique incomplète** : Génomique, biomarqueurs plasma non intégrés initialement
- **Faux positifs** : Patients flaggés "à risque" qui ne développeront jamais Alzheimer
- **Faux négatifs** : Patients pas flaggés qui développeront maladie
- **Temps évolution** : Impossible prédire quand transformation MCI → Alzheimer

#### **D. Limitations réglementaires et éthiques**

- **Consentement** : Données collectées autre contexte (adhésion RGPD future)
- **Transparence** : Obligation expliquer décisions à patients
- **Droit à l'oubli** : Suppression données → réapprendre modèle
- **Assurance responsabilité** : Couverture incidents liées à recommandations fausses

---

## **13. BÉNÉFICES ATTENDUS**

### 13.1 Bénéfices cliniques

 **Pour les patients**

- Diagnostic plus précoce → meilleure prise en charge
- Possibilité mise en place mesures préventives (cognitives, lifestyle)
- Accès traitements émergents potentiellement plus efficaces en phase précoce
- Réassurance pour patients avec inquiétudes cognitives bénignes (résultats négatifs rassurants)

 **Pour les cliniciens**

- Outil aide décision rapide et fiable
- Temps consultation gagné (focus explicitations plutôt que diagnostic pur)
- Objectivation/quantification du risque (pas juste "impression clinicienne")
- Support pour cas diagnostics difficiles/borderline

 **Pour les institutions de santé**

- Optimisation flux patients (priorisation, ressources)
- Amélioration qualité diagnostic et suivi long-terme
- Opportunités recherche clinique et épidémiologique
- Réduction coûts globaux diagnostic par détection précoce

### 13.2 Bénéfices scientifiques et de recherche

 **Connaissance**

- Identification facteurs risque clés (données-driven)
- Validation hypothèses biologiques
- Contribution littérature scientifique (publications)

 **Innovation**

- Plateforme démonstrateur pour IA clinique
- Opportunités partenariats industriels (pharma, tech)
- Base pour futurs modèles multimodaux (génomique, protéomique)

### 13.3 Bénéfices sociétaux et économiques

 **Impact Population**

- Amélioration santé publique (prévention population)
- Réduction fardeau démence et d'aidants
- Meilleure qualité de vie patients/proches

 **Économie**

- Réduction coûts diagnostic (moins examens inutiles)
- Réduction coûts prise charge tard (hospitalisations, soins intensifs)
- Potentiel ROI par prévention et délai progression

---

## **14. CONCLUSION**

### Synthèse stratégique

Le projet de **prédiction précoce d'Alzheimer par Machine Learning** représente une **opportunité significative** de valoriser données cliniques existantes pour améliorer diagnostic et prise en charge.

Combinant **vision métier (clinique)**, **vision data-science** et **vision technique**, la plateforme proposée est :

- **Réalisable** : Architecture éprouvée, technologies matures, données disponibles
- **Impactante** : Potentiel amélioration diagnostic et patient care
- **Éthique** : Transparent, explicable, outil aide pas substitution médecin
- **Scalable** : Déploiement progressif, extensible vers données multimodales futures

### Prochaines étapes

1. **Validation par stakeholders** : Cliniciens, informaticiens, patients
2. **Planification détaillée** : Jalons, budgets, ressources, calendrier
3. **Mise en place gouvernance** : Comité pilotage, comités ethics/sécurité
4. **Démarrage Phase 1** : EDA, architecture, infrastructure

---

# **ANNEXES**

---

## **RÉSUMÉ EXÉCUTIF (1 page)**

### **Projet : Prédiction précoce d'Alzheimer par ML**

**Enjeu** : Maladie Alzheimer diagnostic souvent tardif. Données cliniques disponibles sous-exploitées. Opportunité IA pour détection précoce.

**Objectif** : Développer plateforme data complète + algorithme ML prédisant risque Alzheimer ≥ 85% précision, exposé via API sécurisée. **Outil aide clinicienne, jamais diagnostic remplaçant.**

**Données** : Base ADNI (~6000 patients, données démographiques, cliniques, cognitives, IRM longitudinales).

**Modèles** : Random Forest, XGBoost, Logistic Regression (+ ensemble). Explicabilité SHAP. Validation croisée K-fold.

**Architecture** : ETL (Airflow) → PostgreSQL → Analytics (Jupyter, MLflow) → Models → API FastAPI → Dashboard clinicien.

**Livrables** : Code, modèles, API, documentation, guide utilisateur, audit sécurité.

**Timeline** : 8 mois (Phase EDA, Dev, Optimization, Validation).

**Budget estimé** : €150k-300k (équipe, infrastructure, licences).

**ROI** : Réduction 30% temps diagnostic, meilleure prise en charge précoce, données recherche, démonstrateur IA.

**Risques clés** : Biais données, adoption cliniciens, responsabilité légale → Mitigation via validation rigoureuse assurance conformité.

---

## **PLAN DE MISE EN ŒUVRE DU PROJET**

### **PHASES ET JALONS**

#### **PHASE 0 : Préparation et Cadrage (Semaines 1-3)**

| Tâche                            | Owner        | Durée | Livrables                |
| -------------------------------- | ------------ | ----- | ------------------------ |
| Kickoff + constitution équipe    | PM           | 1 sem | Team charter             |
| Familiarisation données ADNI     | Data Science | 1 sem | EDA rapport préliminaire |
| Architecture design + validation | Tech Lead    | 1 sem | Diagrammes, specs        |
| Setup infrastructure de base     | DevOps       | 1 sem | Dev environment prêt     |

**Milestone 0** : Go/No-go décision

---

#### **PHASE 1 : Analyse et Conception (Mois 1-2)**

| Tâche                                      | Owner            | Durée | Output                                   |
| ------------------------------------------ | ---------------- | ----- | ---------------------------------------- |
| **A1.1 - EDA complète**                    | Data Scientist   | 2 sem | Notebook EDA, rapport qualité données    |
| **A1.2 - Data profiling**                  | Data Engineer    | 1 sem | Schéma données, outliers, missing values |
| **A1.3 - Dictionnaire données**            | Data Analyst     | 1 sem | Documentation métier chaque variable     |
| **A1.4 - Feature engineering exploration** | Data Scientist   | 1 sem | Brainstorm features candidates           |
| **A2.1 - Spéc API détaillées**             | Backend Dev      | 1 sem | OpenAPI/Swagger spec                     |
| **A2.2 - Schema BD design**                | Data Architect   | 1 sem | SQL DDL, indexing strategy               |
| **A2.3 - Architecture security review**    | Security Officer | 1 sem | Security checklist, remédiation plan     |
| **A2.4 - Pilots utilisateurs**             | Clinical PM      | 2 sem | Feedback, user journeys                  |

**Milestone 1**  : Architecture, données qualifiées, spec API

---

#### **PHASE 2 : Développement (Mois 3-5)**

| Tâche                                   | Owner          | Durée | Output                                                 |
| --------------------------------------- | -------------- | ----- | ------------------------------------------------------ |
| **D2.1 - ETL build (data integration)** | Data Engineer  | 3 sem | Airflow DAGs, data quality checks                      |
| **D2.2 - Database setup**               | Database Admin | 1 sem | PostgreSQL schema production-ready                     |
| **D2.3 - ML pipeline development**      | ML Engineer    | 3 sem | Train/test split, feature scaling, model training code |
| **D2.4 - Model training & validation**  | Data Scientist | 4 sem | Models (RF, XGB, LR), tuning, cross-val reports        |
| **D2.5 - API backend development**      | Backend Dev    | 3 sem | FastAPI endpoints, auth, input validation              |
| **D2.6 - Explainability integration**   | ML Engineer    | 1 sem | SHAP computations, LIME integration                    |
| **D2.7 - Unit & integration tests**     | QA Engineer    | 2 sem | Test suite (>80% coverage)                             |
| **D2.8 - Documentation code**           | Tech Lead      | 1 sem | Docstrings, README, architecture docs                  |

**Milestone 2**  : API fonctionnelle, modèles entraînés, tests passants

---

#### **PHASE 3 : Optimisation et Déploiement (Mois 6-7)**

| Tâche                                   | Owner            | Durée | Output                                        |
| --------------------------------------- | ---------------- | ----- | --------------------------------------------- |
| **O3.1 - Performance tuning**           | Backend Dev      | 1 sem | API optimization, caching Redis               |
| **O3.2 - Load testing**                 | QA Engineer      | 1 sem | Performance report, bottlenecks identified    |
| **O3.3 - Security audit & pen-testing** | Security Officer | 2 sem | Audit report, vulnérabilités fixes            |
| **O3.4 - Dashboard development**        | Frontend Dev     | 3 sem | Power BI/Dash prototype, user testing         |
| **O3.5 - RGPD compliance**              | Legal + Privacy  | 1 sem | Privacy impact assessment, consent forms      |
| **O3.6 - Model deployment setup**       | DevOps           | 1 sem | CI/CD pipeline, model registry, Docker images |
| **O3.7 - Monitoring setup**             | DevOps           | 1 sem | Prometheus, logging, alertes                  |
| **O3.8 - Training materials**           | Clinical PM      | 2 sem | Videos, manuals, quick-start guides           |

**Milestone 3**  : Plateforme optimisée, dashboard utilisateur, conformité sécurité

---

#### **PHASE 4 : Validation et Lancement Production (Mois 8)**

| Tâche                                | Owner               | Durée  | Output                                 |
| ------------------------------------ | ------------------- | ------ | -------------------------------------- |
| **V4.1 - UAT (tests acceptation)**   | Clinical Users + QA | 2 sem  | UAT report, sign-off                   |
| **V4.2 - Pilot group training**      | Clinical PM         | 1 sem  | Formation utilisateurs, Q&A            |
| **V4.3 - Production deployment**     | DevOps              | 1 jour | Rollout, monitoring activation         |
| **V4.4 - Go-live support**           | Support Team        | 1 sem  | Hotline, bug fixes urgents             |
| **V4.5 - Handover operations**       | Tech Lead           | 1 sem  | Documentation opérationnelle, runbooks |
| **V4.6 - Post-launch retrospective** | PM                  | 1 jour | Lessons learned, roadmap futur         |

**Milestone 4**  : **Lancement Production**, support opérationnel

---

#### **PHASE 5 : Maintenance et Évolution (Continu)**

- **Monitoring modèle** : Drift detection, réentraînement mensuel
- **Feedback utilisateurs** : Amélioration interface, features
- **Validations cliniques** : Études de concordance, publicationss
- **Roadmap futur** :
  - Intégration génomique / biomarqueurs
  - Prédiction délai transformation MCI→AD
  - Mobile app cliniciens
  - Support langues multiples

---

### **TABLEAU DE GANTT SIMPLIFIÉ**

```
Mois    : 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8
Phase 0 : [---]
Phase 1 :       [--------]
Phase 2 :               [------|--------]
Phase 3 :                       [------|--------]
Phase 4 :                               [---]
Phase 5 :                                   [==============>
```

---

## **FICHE PROPOSITIONS D'OUTILS ET TECHNOLOGIES**

### **Stack Technologique Recommandée**

#### **1. Data Ingestion & Storage**

| Composant              | Outil                      | Justification                                     |
| ---------------------- | -------------------------- | ------------------------------------------------- |
| **ETL Orchestration**  | Apache Airflow             | Scheduling DAGs, retry, monitoring, Python-native |
| **Data Quality**       | Great Expectations         | Profiling, validation schéma, data docs           |
| **Versioning données** | DVC (Data Version Control) | Track datasets, reproducibilité                   |
| **Data Lake**          | AWS S3 / MinIO             | Scalable object storage                           |
| **BD structurées**     | PostgreSQL                 | Open-source, ACID, postgis pour géo-données       |
| **Cache**              | Redis                      | Requêtes fréquentes, sessions                     |

#### **2. Data Processing & Analytics**

| Composant                | Outil                       | Justification                      |
| ------------------------ | --------------------------- | ---------------------------------- |
| **Notebooks**            | Jupyter Lab                 | EDA interactif, documentation live |
| **Données manipulation** | Pandas, Polars              | ETL, transformations, performances |
| **Statistiques**         | NumPy, SciPy                | Calculs scientifiques              |
| **Visualisation**        | Matplotlib, Plotly, Seaborn | EDA plots, interactive dashboards  |
| **GIS (optional)**       | GeoPandas                   | Si données géolocalisation         |

#### **3. Machine Learning & Modeling**

| Composant                 | Outil                    | Justification                                           |
| ------------------------- | ------------------------ | ------------------------------------------------------- |
| **ML classique**          | Scikit-learn             | Random Forest, SVM, Logistic Reg, prédominant industrie |
| **Gradient Boosting**     | XGBoost / LightGBM       | Performances optimales competitions                     |
| **Deep Learning**         | TensorFlow / PyTorch     | Si futur multimodal (images IRM)                        |
| **Hyperparameter Tuning** | Optuna, Hyperopt         | Automated search                                        |
| **Feature Selection**     | Scikit-optimize, MLxtend | RFE, SelectKBest                                        |
| **Imbalance Handling**    | Imbalanced-learn (SMOTE) | Classes déséquilibrées                                  |
| **Experiment Tracking**   | MLflow                   | Vers, metrics, artifacts, model registry                |
| **Explicabilité**         | SHAP, LIME               | Interprétabilité modèles                                |

#### **4. API & Backend**

| Composant               | Outil                      | Justification                                     |
| ----------------------- | -------------------------- | ------------------------------------------------- |
| **Framework REST**      | FastAPI                    | Async, validation (Pydantic), docs auto (Swagger) |
| **Server ASGI**         | Uvicorn                    | Production-ready                                  |
| **Serialization model** | Pickle, ONNX, H2O          | Format export modèles                             |
| **Auth / Security**     | Python-Jose (JWT), Passlib | Token-based auth                                  |
| **Validation**          | Pydantic                   | Input validation schemas                          |
| **Monitoring**          | Prometheus client          | Métriques application                             |

#### **5. Frontend & Dashboards**

| Composant                | Outil                                              | Justification                        |
| ------------------------ | -------------------------------------------------- | ------------------------------------ |
| **Dashboard interactif** | Power BI (Enterprise) OR Plotly Dash (open-source) | Visualisations riches, interactivité |
| **Web app**              | React / Vue.js (optional)                          | UI patient entry, results display    |
| **Mobile**               | React Native (optional Phase 2)                    | Accès cliniciens terrain             |

#### **6. DevOps & Infrastructure**

| Composant                  | Outil                       | Justification                         |
| -------------------------- | --------------------------- | ------------------------------------- |
| **Containerization**       | Docker                      | Environnements reproductibles         |
| **Container Registry**     | Docker Hub / ECR AWS        | Gestion images                        |
| **Orchestration**          | Kubernetes (K8s)            | Production scalability, auto-scaling  |
| **CI/CD**                  | GitHub Actions OR GitLab CI | Automated testing, build, deployments |
| **Infrastructure-as-Code** | Terraform                   | Infra versionnée, reproducible        |
| **Cloud**                  | AWS / GCP / Azure           | Scalabilité, sécurité, compliance     |

#### **7. Monitoring, Logging & Observability**

| Composant                                    | Outil                                       | Justification                      |
| -------------------------------------------- | ------------------------------------------- | ---------------------------------- |
| **Metrics**                                  | Prometheus                                  | Time-series DB, alertes            |
| **Logging**                                  | ELK Stack (Elasticsearch, Logstash, Kibana) | Centralized logs, full-text search |
| **APM (Application Performance Monitoring)** | DataDog / New Relic / OpenTelemetry         | Tracing distribué, perf monitoring |
| **Model Drift Detection**                    | Custom (Evidently AI optional)              | Monitor KPIs modèle                |

#### **8. Testing & Quality**

| Composant               | Outil                   | Justification               |
| ----------------------- | ----------------------- | --------------------------- |
| **Unit Testing**        | Pytest                  | Framework Python standard   |
| **Integration Testing** | Pytest + Docker Compose | Test avec services réels    |
| **Load Testing**        | Locust / K6             | Performance API             |
| **Code Quality**        | SonarQube / Pylint      | Code style, vulnerabilities |
| **Code Coverage**       | Coverage.py             | Rapport couverture tests    |

#### **9. Documentation & Collaboration**

| Composant              | Outil                | Justification                 |
| ---------------------- | -------------------- | ----------------------------- |
| **Code Documentation** | Sphinx / MkDocs      | HTML docs auto-generated      |
| **Version Control**    | Git (GitHub/GitLab)  | Collaboration, history        |
| **Project Management** | Jira / Linear        | Tracking tâches, agile boards |
| **Wiki**               | Confluence / GitBook | Docs project, runbooks        |
| **Communication**      | Slack / Teams        | Team sync                     |

#### **10. Security & Compliance**

| Composant                  | Outil                                 | Justification                  |
| -------------------------- | ------------------------------------- | ------------------------------ |
| **Secrets Management**     | HashiCorp Vault / AWS Secrets Manager | Store API keys, credentials    |
| **SSL/TLS**                | Let's Encrypt / AWS ACM               | HTTPS endpoints                |
| **RBAC**                   | Keycloak / Auth0                      | Identity & Access Management   |
| **Data Encryption**        | AES-256 (Python cryptography)         | At-rest encryption             |
| **Vulnerability Scanning** | OWASP Dependency-Check                | Detect vulnerable dependencies |

---

### **Stack Recommandé Synthétique**

```yaml
Ingestion: Airflow + Great Expectations + PostgreSQL + MinIO
Processing: Jupyter + Pandas + Scikit-learn + MLflow
Modeling: Scikit-learn / XGBoost + SHAP + Optuna
API: FastAPI + Uvicorn + JWT
Frontend: Power BI (ou Dash)
Infrastructure: Docker + Kubernetes + Terraform + AWS
CI/CD: GitHub Actions + SonarQube
Monitoring: Prometheus + ELK + DataDog
Testing: Pytest + Locust
Documentation: Sphinx + GitBook + Confluence
```

---

### **Estimation Budget Infrastructure & Outils**

| Catégorie                     | Solutions                                   | Coût estimé/an        |
| ----------------------------- | ------------------------------------------- | --------------------- |
| **Cloud (AWS)**               | EC2, RDS, S3, K8s                           | €50-100k              |
| **Licences (outils payants)** | Power BI, DataDog, SonarQube                | €20-50k               |
| **Open-source**               | Airflow, Jupyter, PostgreSQL, FastAPI, etc. | Gratuit (DevOps only) |
| **Équipe**                    | Data Scientists, Engineer, DevOps, QA       | €400-600k (salaires)  |
| **TOTAL (1ère année)**        | -                                           | **€150-300k**         |

---

## **PROCHAINES ÉTAPES IMMÉDIATES**

 **Semaine 1-2** :

- [ ] Validation fiche projet par comité de pilotage
- [ ] Constitutions équipes (chef projet, data scientist, eng, devops)
- [ ] Setup repository Git, wiki projet
- [ ] Lancement workstream EDA détaillée

 **Semaine 3-4** :

- [ ] Rapport EDA complet
- [ ] Proof-of-concept modèle simple (Logistic Reg)
- [ ] Architecture détaillée + vald

ation stakeholders

- [ ] Planification Sprint 1

---

**Document préparé par** : [Équipe Data Science & Architecture]  
**Date** : 9 avril 2026  
**Version** : 1.0  
**Statut** :  Prêt pour review comité de pilotage
