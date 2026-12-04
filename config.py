"""Shared settings for the batch prediction pipeline."""
from pathlib import Path

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "pipeline.db"       # SQLite database file
MODEL_PATH = BASE_DIR / "model.joblib"   # trained model (created by train.py)
LOG_PATH = BASE_DIR / "batch.log"

FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
CLASS_NAMES = ["setosa", "versicolor", "virginica"]

SCHEDULE_MINUTES = 5                     # how often the batch job runs
