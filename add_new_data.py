"""Simulate new incoming data: insert random flowers into input_data.

Usage:
    python add_new_data.py        # adds 5 rows
    python add_new_data.py 10     # adds 10 rows
The next scheduled batch run will pick them up.
"""
import sqlite3
import sys

import numpy as np
from sklearn.datasets import load_iris

from config import DB_PATH

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5

# Real flowers with small random noise, so they look like new measurements
X = load_iris().data
rng = np.random.default_rng()
rows = X[rng.choice(len(X), size=n)] + rng.normal(0, 0.1, size=(n, 4))
rows = np.clip(rows, 0.1, None).round(1)

conn = sqlite3.connect(DB_PATH)
conn.executemany(
    "INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?, ?, ?, ?)",
    [tuple(map(float, r)) for r in rows],
)
conn.commit()
total = conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0]
conn.close()
print(f"Added {n} new rows to input_data (total: {total})")
