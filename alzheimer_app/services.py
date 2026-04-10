from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import pandas as pd

from .config import MODEL_DIR, TEST_FEATURES_PATH, TEST_TARGET_PATH, TRAIN_FEATURES_PATH, TRAIN_TARGET_PATH


@dataclass
class ModelArtifact:
    name: str
    timestamp: str
    model_path: Path
    metadata_path: Path
    metrics: dict[str, Any]


def list_model_artifacts() -> list[ModelArtifact]:
    artifacts: list[ModelArtifact] = []
    for metadata_path in sorted(MODEL_DIR.glob("*_metadata.json"), reverse=True):
        payload = json.loads(metadata_path.read_text(encoding="utf-8"))
        model_path = Path(payload["model_path"])
        artifacts.append(
            ModelArtifact(
                name=payload["name"],
                timestamp=payload["timestamp"],
                model_path=model_path,
                metadata_path=metadata_path,
                metrics=payload.get("metrics", {}),
            )
        )
    return artifacts


def get_latest_artifact() -> ModelArtifact:
    artifacts = list_model_artifacts()
    if not artifacts:
        raise FileNotFoundError("Aucun fichier metadata de modèle trouvé dans le dossier models/.")
    return artifacts[0]


def load_model(model_path: Path | None = None):
    artifact = get_latest_artifact() if model_path is None else None
    resolved_path = model_path or artifact.model_path
    model = joblib.load(resolved_path)
    classifier = getattr(model, "named_steps", {}).get("classifier")
    if classifier is not None and hasattr(classifier, "n_jobs"):
        classifier.n_jobs = 1
    return model


def load_feature_datasets() -> tuple[pd.DataFrame, pd.DataFrame]:
    return pd.read_csv(TRAIN_FEATURES_PATH), pd.read_csv(TEST_FEATURES_PATH)


def load_target_datasets() -> tuple[pd.Series, pd.Series]:
    y_train = pd.read_csv(TRAIN_TARGET_PATH).iloc[:, 0]
    y_test = pd.read_csv(TEST_TARGET_PATH).iloc[:, 0]
    return y_train, y_test


def get_feature_schema() -> list[str]:
    x_train, _ = load_feature_datasets()
    return x_train.columns.tolist()


def build_input_frame(raw_values: dict[str, Any]) -> pd.DataFrame:
    frame = pd.DataFrame([raw_values])
    return frame


def prepare_records(records: pd.DataFrame) -> pd.DataFrame:
    expected_columns = get_feature_schema()
    missing_columns = [column for column in expected_columns if column not in records.columns]
    if missing_columns:
        raise ValueError(f"Colonnes manquantes: {', '.join(missing_columns)}")
    return records[expected_columns].copy()


def predict_records(records: pd.DataFrame) -> pd.DataFrame:
    model = load_model()
    prepared = prepare_records(records)
    predictions = model.predict(prepared)
    result = prepared.copy()
    result["prediction"] = predictions

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(prepared)
        if probabilities.shape[1] > 1:
            result["probability_positive"] = probabilities[:, 1]

    return result


def dataset_overview() -> dict[str, Any]:
    x_train, x_test = load_feature_datasets()
    y_train, y_test = load_target_datasets()
    return {
        "x_train_shape": x_train.shape,
        "x_test_shape": x_test.shape,
        "y_train_distribution": y_train.value_counts().sort_index().to_dict(),
        "y_test_distribution": y_test.value_counts().sort_index().to_dict(),
        "missing_values_train": int(x_train.isna().sum().sum()),
        "missing_values_test": int(x_test.isna().sum().sum()),
    }
