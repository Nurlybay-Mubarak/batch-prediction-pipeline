"""Create the SQLite database with the input_data and predictions tables
and fill input_data with sample Iris flowers."""
import sqlite3

from sklearn.datasets import load_iris

from config import DB_PATH

N_INITIAL_ROWS = 20

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS input_data;

CREATE TABLE input_data (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    sepal_length  REAL NOT NULL,
    sepal_width   REAL NOT NULL,
    petal_length  REAL NOT NULL,
    petal_width   REAL NOT NULL
);

CREATE TABLE predictions (
    id                    INTEGER PRIMARY KEY REFERENCES input_data(id),
    prediction            TEXT NOT NULL,
    prediction_timestamp  TEXT NOT NULL
);
""")

# Take every 7th flower so all three species are represented
X = load_iris().data[::7][:N_INITIAL_ROWS]
cur.executemany(
    "INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?, ?, ?, ?)",
    [tuple(map(float, row)) for row in X],
)
conn.commit()

print(f"Database created: {DB_PATH.name}")
print(f"Inserted {cur.execute('SELECT COUNT(*) FROM input_data').fetchone()[0]} rows into input_data")
conn.close()
