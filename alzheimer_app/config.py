from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data_processed"
MODEL_DIR = ROOT / "models"

TRAIN_FEATURES_PATH = DATA_DIR / "X_train.csv"
TEST_FEATURES_PATH = DATA_DIR / "X_test.csv"
TRAIN_TARGET_PATH = DATA_DIR / "y_train.csv"
TEST_TARGET_PATH = DATA_DIR / "y_test.csv"
