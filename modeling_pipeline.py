from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from pandas.api.types import is_numeric_dtype, is_string_dtype
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data_processed"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)


def load_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    x_train = pd.read_csv(DATA_DIR / "X_train.csv")
    x_test = pd.read_csv(DATA_DIR / "X_test.csv")
    y_train = pd.read_csv(DATA_DIR / "y_train.csv").iloc[:, 0]
    y_test = pd.read_csv(DATA_DIR / "y_test.csv").iloc[:, 0]
    return x_train, x_test, y_train, y_test


def build_preprocessor(x: pd.DataFrame) -> ColumnTransformer:
    categorical_cols = [
        c
        for c in x.columns
        if is_string_dtype(x[c]) or isinstance(x[c].dtype, pd.CategoricalDtype)
    ]
    numerical_cols = [c for c in x.columns if c not in categorical_cols]

    numeric_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    transformers = []
    if numerical_cols:
        transformers.append(("numeric", numeric_pipe, numerical_cols))
    if categorical_cols:
        transformers.append(("categorical", categorical_pipe, categorical_cols))

    return ColumnTransformer(transformers=transformers, remainder="drop")


def build_model_pipelines(preprocessor: ColumnTransformer) -> dict[str, Pipeline]:
    return {
        "logistic_regression": Pipeline(
            steps=[("preprocessor", preprocessor), ("classifier", LogisticRegression(max_iter=1200, random_state=42))]
        ),
        "random_forest": Pipeline(
            steps=[("preprocessor", preprocessor), ("classifier", RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1))]
        ),
        "hist_gradient_boosting": Pipeline(
            steps=[("preprocessor", preprocessor), ("classifier", HistGradientBoostingClassifier(random_state=42))]
        ),
    }


def evaluate_pipeline(model: Pipeline, x_test: pd.DataFrame, y_test: pd.Series) -> dict[str, Any]:
    y_pred = model.predict(x_test)
    y_proba = None
    if hasattr(model, "predict_proba"):
        y_proba = model.predict_proba(x_test)[:, 1]
    elif hasattr(model, "decision_function"):
        y_proba = model.decision_function(x_test)

    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1_score": float(f1_score(y_test, y_pred, zero_division=0)),
    }

    if y_proba is not None and len(np.unique(y_test)) == 2:
        try:
            metrics["roc_auc"] = float(roc_auc_score(y_test, y_proba))
        except ValueError:
            metrics["roc_auc"] = None
    else:
        metrics["roc_auc"] = None

    metrics["classification_report"] = classification_report(y_test, y_pred, zero_division=0)
    return metrics


def compare_models(models: dict[str, Pipeline], x_train: pd.DataFrame, y_train: pd.Series) -> dict[str, dict[str, float]]:
    results = {}
    for name, pipeline in models.items():
        scores = cross_val_score(pipeline, x_train, y_train, cv=5, scoring="f1", n_jobs=-1)
        results[name] = {
            "mean_f1": float(scores.mean()),
            "std_f1": float(scores.std()),
            "n_splits": len(scores),
        }
    return results


def tune_best_model(pipeline: Pipeline, x_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    classifier = pipeline.named_steps["classifier"]
    params = {}

    if isinstance(classifier, LogisticRegression):
        params = {
            "classifier__C": [0.01, 0.1, 1.0, 10.0],
            "classifier__penalty": ["l2"],
        }
    elif isinstance(classifier, RandomForestClassifier):
        params = {
            "classifier__n_estimators": [100, 200, 300],
            "classifier__max_depth": [None, 6, 10],
            "classifier__min_samples_split": [2, 5],
        }
    elif isinstance(classifier, HistGradientBoostingClassifier):
        params = {
            "classifier__learning_rate": [0.01, 0.05, 0.1],
            "classifier__max_iter": [100, 150, 200],
            "classifier__max_depth": [3, 5, None],
        }

    if not params:
        return pipeline

    search = GridSearchCV(
        pipeline,
        param_grid=params,
        cv=3,
        scoring="f1",
        n_jobs=-1,
        verbose=0,
    )
    search.fit(x_train, y_train)
    return search.best_estimator_


def save_model(pipeline: Pipeline, metrics: dict[str, Any], name: str) -> dict[str, str]:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_path = MODEL_DIR / f"{name}_{timestamp}.pkl"
    metadata_path = MODEL_DIR / f"{name}_{timestamp}_metadata.json"

    joblib.dump(pipeline, model_path)
    metadata = {
        "name": name,
        "timestamp": timestamp,
        "model_path": str(model_path),
        "metrics": metrics,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    return {"model_path": str(model_path), "metadata_path": str(metadata_path)}


def load_model(path: Path) -> Pipeline:
    return joblib.load(path)


def print_results(results: dict[str, Any]) -> None:
    for key, value in results.items():
        if key == "classification_report":
            print("\nClassification report:\n", value)
        else:
            print(f"{key}: {value}")


def main(args: argparse.Namespace) -> None:
    x_train, x_test, y_train, y_test = load_data()
    print(f"Chargement des données: X_train={x_train.shape}, X_test={x_test.shape}")

    preprocessor = build_preprocessor(x_train)
    pipelines = build_model_pipelines(preprocessor)

    print("\nComparaison des modèles avec validation croisée...")
    comparison = compare_models(pipelines, x_train, y_train)
    for model_name, stats in comparison.items():
        print(f"  - {model_name}: mean_f1={stats['mean_f1']:.4f}, std_f1={stats['std_f1']:.4f}")

    best_name = max(comparison, key=lambda n: comparison[n]["mean_f1"])
    best_pipeline = pipelines[best_name]
    print(f"\nMeilleur modèle sélectionné: {best_name}")

    if args.tune:
        print("\nRecherche d'hyperparamètres sur le meilleur modèle...")
        best_pipeline = tune_best_model(best_pipeline, x_train, y_train)
        print("Tuning terminé.")

    print("\nEntraînement final du modèle sélectionné...")
    best_pipeline.fit(x_train, y_train)

    print("\nÉvaluation du modèle sur le jeu de test...")
    metrics = evaluate_pipeline(best_pipeline, x_test, y_test)
    print_results(metrics)

    save_paths = save_model(best_pipeline, metrics, best_name)
    print(f"\nModèle sauvegardé: {save_paths['model_path']}")
    print(f"Métriques stockées: {save_paths['metadata_path']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train, evaluate and serialize Alzheimer ML pipeline.")
    parser.add_argument("--tune", action="store_true", help="Lancer une recherche d'hyperparamètres sur le meilleur modèle")
    args = parser.parse_args()
    main(args)
