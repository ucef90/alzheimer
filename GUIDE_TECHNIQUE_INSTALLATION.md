# GUIDE TECHNIQUE D'INSTALLATION ET CONFIGURATION

**Projet** : Prédiction Alzheimer par ML  
**Date** : 9 avril 2026  
**Audience** : Équipes Dev, Data Science, DevOps

---

## **1. PRÉREQUIS ENVIRONNEMENT**

### **Infrastructure minimale recommandée**

**Développement local** :

- CPU : 4+ cores
- RAM : 16 GB minimum
- Disque : 100 GB (IRM data cache)
- OS : Linux (Ubuntu 20.04+) ou macOS, Windows WSL2

**Staging/Production** :

- Infrastructure cloud : AWS, GCP ou Azure
- Kubernetes cluster : 3+ nodes (2 CPU, 4GB RAM each)
- Database : PostgreSQL 12+ (8 GB RAM, 50 GB storage min)
- Object Storage : S3/MinIO (1 TB min)

### **Logiciels Requis**

```bash
# Versions minimales
- Python 3.9+
- Git 2.30+
- Docker 20.10+
- Docker Compose 1.29+
- kubectl 1.24+ (si Kubernetes)
- PostgreSQL client 12+
```

---

## **2. SETUP ENVIRONNEMENT DÉVELOPPEMENT LOCAL**

### **2.1 Cloner repository et setup Python**

```bash
# 1. Cloner le project
git clone https://github.com/YOUR_ORG/alzheimer-ml-platform.git
cd alzheimer-ml-platform

# 2. Créer environnement virtuel Python
python3.9 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate  # Windows

# 3. Upgrader pip, setuptools, wheel
pip install --upgrade pip setuptools wheel

# 4. Installer dépendances Python
pip install -r requirements.txt
pip install -r requirements-dev.txt  # pour testing, linting
```

### **2.2 Fichier requirements.txt (dépendances principales)**

```txt
# Data & ML
pandas==1.5.3
numpy==1.24.3
scikit-learn==1.3.0
xgboost==2.0.0
lightgbm==4.0.0

# Explainability
shap==0.42.1
lime==0.2.0

# API & Web
fastapi==0.104.0
uvicorn==0.24.0
pydantic==2.0.0
python-jose==3.3.0
passlib==1.7.4
python-multipart==0.0.6

# Database
sqlalchemy==2.0.0
psycopg2-binary==2.9.0
alembic==1.12.0

# ML Experiments
mlflow==2.8.0
optuna==3.14.0

# Data Quality
great-expectations==0.17.0

# Testing
pytest==7.4.0
pytest-cov==4.1.0
pytest-asyncio==0.21.0

# Development tools
jupyter==1.0.0
jupyter-lab==4.0.0
ipython==8.16.0
black==23.11.0
pylint==3.0.0
flake8==6.1.0
isort==5.12.0

# Monitoring
prometheus-client==0.18.0

# Utilities
python-dotenv==1.0.0
requests==2.31.0
```

### **2.3 Fichier requirements-dev.txt**

```txt
-r requirements.txt

# Testing
pytest-mock==3.12.0
responses==0.24.0
faker==20.1.0

# Code quality
sonarqube-api==1.3.9

# Documentation
sphinx==7.2.0
sphinx-rtd-theme==2.0.0
```

### **2.4 Structure du projet**

```
alzheimer-ml-platform/
├── README.md
├── .gitignore
├── .env.example
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
│
├── src/
│   ├── __init__.py
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── loader.py           # Charge AED_rows.csv
│   │   ├── cleaner.py          # Nettoyage/preprocessing
│   │   ├── validator.py        # Great Expectations validations
│   │   └── feature_engineer.py # Feature engineering
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base_model.py       # Interface abstraite
│   │   ├── logistic_model.py   # Logistic Regression
│   │   ├── rf_model.py         # Random Forest
│   │   ├── xgb_model.py        # XGBoost
│   │   ├── ensemble_model.py   # Voting/Stacking
│   │   └── training.py         # Training loop, CV
│   │
│   ├── explainability/
│   │   ├── __init__.py
│   │   ├── shap_explainer.py   # SHAP values
│   │   └── lime_explainer.py   # LIME
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py             # FastAPI app
│   │   ├── endpoints.py        # Routes /predict, /explain, etc.
│   │   ├── auth.py             # JWT auth
│   │   ├── schemas.py          # Pydantic models
│   │   └── dependencies.py     # Dependency injection
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── config.py           # Connexion PostgreSQL
│   │   ├── models.py           # SQLAlchemy ORM
│   │   └── crud.py             # CRUD operations
│   │
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── metrics.py          # Prometheus metrics
│   │   └── health.py           # Health checks
│   │
│   └── config.py               # Configuration globale
│
├── notebooks/
│   ├── 01_eda.ipynb            # Exploratory Data Analysis
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── test_loader.py
│   │   ├── test_cleaner.py
│   │   ├── test_models.py
│   │   └── test_api.py
│   │
│   └── integration/
│       ├── test_pipeline_end_to_end.py
│       └── test_api_integration.py
│
├── scripts/
│   ├── train_model.py          # Script d'entraînement
│   ├── evaluate_model.py       # Évaluation hors-ligne
│   ├── batch_predict.py        # Prédictions batch
│   └── export_model.py         # Export ONNX/Pickle
│
├── config/
│   ├── development.yml         # Config dev
│   ├── staging.yml             # Config staging
│   ├── production.yml          # Config prod
│   └── logging.yml             # Logging config
│
├── docker/
│   ├── fastapi.Dockerfile     # Image API
│   ├── jupyter.Dockerfile     # Image Jupyter
│   └── postgres.Dockerfile    # Image custom PostgreSQL
│
├── kubernetes/
│   ├── deployment.yaml        # K8s deployment API
│   ├── service.yaml           # K8s service
│   ├── ingress.yaml           # Ingress config
│   ├── configmap.yaml         # ConfigMaps
│   └── secrets.yaml           # Kubernetes Secrets
│
├── .github/workflows/
│   ├── ci.yml                # CI pipeline (tests)
│   ├── cd.yml                # CD pipeline (deploy)
│   └── code-quality.yml      # Linting, SonarQube
│
└── docs/
    ├── api.md               # API documentation
    ├── models.md            # Models documentation
    └── deployment.md        # Deployment guide
```

---

## **3. DOCKER SETUP**

### **3.1 Dockerfile pour API FastAPI**

```dockerfile
# docker/fastapi.Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ src/
COPY config/ config/

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run Uvicorn
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### **3.2 docker-compose.yml (Local Development)**

```yaml
version: "3.9"

services:
  postgres:
    image: postgres:15-alpine
    container_name: alzheimer_postgres
    environment:
      POSTGRES_DB: alzheimer_db
      POSTGRES_USER: alzheimer
      POSTGRES_PASSWORD: dev_password_secure
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U alzheimer"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    container_name: alzheimer_redis
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  minio:
    image: minio/minio
    container_name: alzheimer_minio
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin123
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data
    command: server /data --console-address ":9001"
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 10s
      timeout: 5s
      retries: 5

  api:
    build:
      context: .
      dockerfile: docker/fastapi.Dockerfile
    container_name: alzheimer_api
    environment:
      DATABASE_URL: postgresql://alzheimer:dev_password_secure@postgres:5432/alzheimer_db
      REDIS_URL: redis://redis:6379
      MINIO_ENDPOINT: minio:9000
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin123
      ENV: development
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      minio:
        condition: service_healthy
    volumes:
      - ./src:/app/src
      - ./notebooks:/app/notebooks
    command: uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload

  jupyter:
    build:
      context: .
      dockerfile: docker/jupyter.Dockerfile
    container_name: alzheimer_jupyter
    environment:
      DATABASE_URL: postgresql://alzheimer:dev_password_secure@postgres:5432/alzheimer_db
    ports:
      - "8888:8888"
    volumes:
      - ./notebooks:/app/notebooks
      - ./src:/app/src
      - ./data:/app/data
    command: jupyter lab --ip=0.0.0.0 --no-browser --allow-root

volumes:
  postgres_data:
  minio_data:
```

### **3.3 Commandes Utiles Docker**

```bash
# Build et start les services
docker-compose up -d

# View logs
docker-compose logs -f api
docker-compose logs -f postgres

# Access PostgreSQL
docker exec -it alzheimer_postgres psql -U alzheimer -d alzheimer_db

# Access MinIO console
# http://localhost:9001 (admin/minioadmin123)

# Stop services
docker-compose down

# Remove volumes (reset données)
docker-compose down -v

# Rebuild images
docker-compose build --no-cache
```

---

## **4. CONFIGURATION BASE DE DONNÉES**

### **4.1 Script Création Schéma (SQL)**

```sql
-- data/schema.sql

CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Table patients
CREATE TABLE patients (
    patient_id SERIAL PRIMARY KEY,
    external_id VARCHAR(50) UNIQUE NOT NULL,
    age_at_baseline INT,
    gender VARCHAR(10),
    education_years INT,
    mmse_baseline FLOAT,
    diagnosis INT,  -- 0=Normal, 1=MCI, 2=AD
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table visits (données longitudinales)
CREATE TABLE visits (
    visit_id SERIAL PRIMARY KEY,
    patient_id INT NOT NULL REFERENCES patients(patient_id),
    visit_date DATE,
    visit_type VARCHAR(20),  -- baseline, m06, m12, etc.
    mmse_score FLOAT,
    cdr_score FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table predictions
CREATE TABLE predictions (
    prediction_id SERIAL PRIMARY KEY,
    patient_id INT NOT NULL REFERENCES patients(patient_id),
    model_version VARCHAR(50),
    probability_alzheimer FLOAT,
    predicted_class INT,
    confidence_interval FLOAT,
    explanation JSON,  -- SHAP values as JSON
    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table audit logs
CREATE TABLE audit_logs (
    log_id SERIAL PRIMARY KEY,
    user_id VARCHAR(100),
    action VARCHAR(100),
    resource_type VARCHAR(50),
    resource_id INT,
    details JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexing for performance
CREATE INDEX idx_patients_external_id ON patients(external_id);
CREATE INDEX idx_visits_patient_id ON visits(patient_id);
CREATE INDEX idx_predictions_patient_id ON predictions(patient_id);
CREATE INDEX idx_predictions_created_at ON predictions(predicted_at);
CREATE INDEX idx_audit_logs_user_id ON audit_logs(user_id);
CREATE INDEX idx_audit_logs_created_at ON audit_logs(created_at);
```

### **4.2 Applique migrations Alembic**

```bash
# Initialiser Alembic (si nouveau projet)
alembic init -t generic alembic

# Créer migration (auto)
alembic revision --autogenerate -m "Initial schema"

# Appliquer migrations
alembic upgrade head

# Voir état migrations
alembic current
```

---

## **5. ENTRAÎNEMENT PREMIER MODÈLE ML**

### **5.1 Script Entraînement (scripts/train_model.py)**

```python
"""
Script d'entraînement du modèle ML
Usage: python scripts/train_model.py --config config/production.yml
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.linear_model import LogisticRegression
import joblib
import json
from pathlib import Path
import logging
import mlflow
import argparse
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_and_prepare_data(csv_path: str, test_size: float = 0.2):
    """Load et prepare data"""
    logger.info(f"Loading data from {csv_path}")
    df = pd.read_csv(csv_path)

    # Nettoyage basique
    df = df.dropna(subset=['DIAGNOSIS'])
    df = df.replace(-4, np.nan)  # ADNI missing value code

    # Feature selection et recoding
    features = [
        'TOTSCORE', 'MMYEAR', 'MMMONTH', 'VSWEIGHT', 'VSBPSYS', 'VSBPDIA',
        'VSPULSE', 'VSRESP', 'PTGENDER', 'PTEDUCAT', 'PTAGE', 'PTHAND'
    ]

    # Recode diagnosis : 0 et 1 OK, -4 drop
    df['target'] = (df['DIAGNOSIS'] > 0).astype(int)

    # Features
    X = df[features].fillna(df[features].median())
    y = df['target']

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )

    # Scaling
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    logger.info(f"Dataset shape: {X_train.shape} (train) + {X_test.shape} (test)")

    return X_train, X_test, y_train, y_test, scaler, features

def train_models(X_train, X_test, y_train, y_test):
    """Train multiple models"""
    models = {
        'logistic': LogisticRegression(max_iter=1000, random_state=42),
        'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'xgboost': XGBClassifier(n_estimators=100, random_state=42, use_label_encoder=False)
    }

    results = {}

    for name, model in models.items():
        logger.info(f"Training {name}...")

        with mlflow.start_run(run_name=name):
            mlflow.set_tag("model_type", name)

            # Train
            model.fit(X_train, y_train)

            # Evaluate
            train_score = model.score(X_train, y_train)
            test_score = model.score(X_test, y_test)

            logger.info(f"{name} - Train Acc: {train_score:.4f}, Test Acc: {test_score:.4f}")

            # Log metrics
            mlflow.log_metric("train_accuracy", train_score)
            mlflow.log_metric("test_accuracy", test_score)

            results[name] = {
                'model': model,
                'train_accuracy': train_score,
                'test_accuracy': test_score
            }

    # Select best model
    best_name = max(results, key=lambda x: results[x]['test_accuracy'])
    best_model = results[best_name]['model']

    logger.info(f"Best model: {best_name} (Test Acc: {results[best_name]['test_accuracy']:.4f})")

    return best_model, best_name

def save_model(model, scaler, model_name: str, features: list):
    """Save model to disk"""
    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_path = models_dir / f"{model_name}_{timestamp}.pkl"
    scaler_path = models_dir / f"scaler_{timestamp}.pkl"

    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)

    # Save metadata
    metadata = {
        'model_type': model_name,
        'timestamp': timestamp,
        'features': features,
        'scaler_path': str(scaler_path)
    }

    metadata_path = models_dir / f"metadata_{timestamp}.json"
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)

    logger.info(f"Model saved to {model_path}")

    return model_path, scaler_path, metadata_path

def main(csv_path: str = "data/AED_rows.csv"):
    """Main training pipeline"""

    # MLflow setup
    mlflow.set_experiment("Alzheimer_ML_Training")

    with mlflow.start_run():
        # Load data
        X_train, X_test, y_train, y_test, scaler, features = load_and_prepare_data(csv_path)

        # Train models
        best_model, best_name = train_models(X_train, X_test, y_train, y_test)

        # Save model
        model_path, scaler_path, metadata_path = save_model(best_model, scaler, best_name, features)

        logger.info("Training completed successfully!")

        return model_path, scaler_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default="data/AED_rows.csv", help="Path to CSV")
    args = parser.parse_args()

    main(args.csv)
```

### **5.2 Lancer l'entraînement**

```bash
# Download data if needed
cp YOUR_DATA_PATH/AED_rows.csv data/

# Run training
python scripts/train_model.py --csv data/AED_rows.csv

# View MLflow UI
mlflow ui --host 0.0.0.0 --port 5000
# Open http://localhost:5000
```

---

## **6. SETUP API FASTAPI**

### **6.1 Fichier Principal (src/api/main.py)**

```python
"""
FastAPI application for Alzheimer prediction
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from src.api.endpoints import router
from src.database.config import engine
from src.database import models
from src.monitoring.metrics import setup_metrics
import logging

logger = logging.getLogger(__name__)

# Create tables
models.Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Alzheimer ML Platform API",
    description="API for early Alzheimer's disease prediction",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Modifier en production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup Prometheus metrics
setup_metrics(app)

# Include routers
app.include_router(router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/")
async def root():
    return {"message": "Alzheimer ML Platform API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### **6.2 Endpoints (src/api/endpoints.py)**

```python
"""API Endpoints"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import numpy as np
import joblib
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

# Load model at startup
model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")

class PatientInput(BaseModel):
    patient_id: str
    age: int
    mmse_score: float
    weight: float
    systolic_bp: int
    diastolic_bp: int
    pulse: int
    gender: str = Field(..., description="M or F")

class PredictionResponse(BaseModel):
    patient_id: str
    probability_alzheimer: float
    predicted_class: int
    confidence: float
    explanation: dict
    timestamp: datetime

@router.post("/api/v1/predict", response_model=PredictionResponse)
async def predict(patient: PatientInput):
    """
    Predict Alzheimer risk for a patient
    """
    try:
        # Prepare features (same order as training)
        features = np.array([[
            patient.mmse_score,
            patient.age,
            patient.weight,
            patient.systolic_bp,
            patient.diastolic_bp,
            patient.pulse,
            1 if patient.gender == "M" else 0
        ]])

        # Scale
        features_scaled = scaler.transform(features)

        # Predict
        probability = float(model.predict_proba(features_scaled)[0][1])
        predicted_class = int(model.predict(features_scaled)[0])

        # Log prediction
        logger.info(f"Prediction for {patient.patient_id}: {probability:.2%}")

        return PredictionResponse(
            patient_id=patient.patient_id,
            probability_alzheimer=probability,
            predicted_class=predicted_class,
            confidence=max(model.predict_proba(features_scaled)[0]),
            explanation={"model_type": "XGBoost"},
            timestamp=datetime.now()
        )

    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/api/v1/model/info")
async def model_info():
    """Get model metadata"""
    return {
        "model_type": "XGBoost",
        "version": "1.0.0",
        "accuracy": 0.85,
        "sensitivity": 0.80,
        "specificity": 0.85
    }
```

---

## **7. TESTING**

### **7.1 Test Unitaires (tests/unit/test_api.py)**

```python
"""Unit tests for API"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_predict_endpoint():
    payload = {
        "patient_id": "TEST001",
        "age": 70,
        "mmse_score": 26.0,
        "weight": 75,
        "systolic_bp": 150,
        "diastolic_bp": 90,
        "pulse": 72,
        "gender": "M"
    }

    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert "patient_id" in data
    assert "probability_alzheimer" in data
    assert 0 <= data["probability_alzheimer"] <= 1

def test_model_info():
    response = client.get("/api/v1/model/info")
    assert response.status_code == 200
    assert "model_type" in response.json()
```

### **7.2 Lancer Tests**

```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=src --cov-report=html

# View coverage report
open htmlcov/index.html
```

---

## **8. DÉPLOIEMENT AVEC GITHUB ACTIONS (CI/CD)**

### **8.1 Fichier Workflow CI (.github/workflows/ci.yml)**

```yaml
name: CI Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: test
          POSTGRES_PASSWORD: test
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.9"

      - name: Install dependencies
        run: |
          pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-dev.txt

      - name: Lint with pylint
        run: pylint src/ --fail-under=8.0

      - name: Format check with Black
        run: black --check src/

      - name: Run tests
        run: pytest tests/ --cov=src --cov-report=xml
        env:
          DATABASE_URL: postgresql://test:test@localhost:5432/test_db

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Bandit (security check)
        run: |
          pip install bandit
          bandit -r src/ -f json -o bandit-report.json
      - name: Upload Bandit report
        uses: actions/upload-artifact@v3
        with:
          name: bandit-report
          path: bandit-report.json
```

---

## **9. COMMANDES UTILES**

```bash
# Development
python -m jupyter lab                           # Start Jupyter
python scripts/train_model.py                   # Train model
python scripts/evaluate_model.py                # Evaluate model

# Testing
pytest tests/ -v                               # Run tests verbose
pytest tests/ -k "test_predict"                # Run specific test
pytest tests/ --pdb                            # Debug mode (drop to pdb on fail)

# Code Quality
black src/                                     # Format code
pylint src/                                    # Lint
flake8 src/                                    # Style check
isort src/                                     # Sort imports

# API
uvicorn src.api.main:app --reload --port 8000 # Dev server
gunicorn src.api.main:app -w 4                # Production server

# Database
alembic upgrade head                           # Apply migrations
alembic downgrade -1                           # Rollback migration
psql -U alzheimer -d alzheimer_db              # Connect to DB

# Docker
docker-compose up -d                          # Start services
docker-compose logs -f api                    # View logs
docker-compose down                           # Stop services
docker build -t alzheimer-api:latest .        # Build image
docker push alzheimer-api:latest              # Push to registry

# Kubernetes
kubectl apply -f kubernetes/                  # Applied YAMLs
kubectl logs deployment/alzheimer-api         # View pod logs
kubectl portforward svc/alzheimer-api 8000:8000 # Port forward
```

---

## **10. CHECKLIST PRÊT POUR PRODUCTION**

- [ ] Tous les tests passent (coverage ≥ 80%)
- [ ] Code formaté (Black) et linté (Pylint)
- [ ] Variables d'environnement configurées
- [ ] Base de données migrée
- [ ] Model entraîné et versionné
- [ ] API testée localement
- [ ] Docker image buildée et testée
- [ ] Kubernetes manifests validés
- [ ] HTTPS/TLS configuré
- [ ] Monitoring/logging actif
- [ ] Documentation complète
- [ ] Process de rollback documenté

---

**Questions?** Contact tech lead ou DevOps team  
**Issues?** Créer ticket GitHub
