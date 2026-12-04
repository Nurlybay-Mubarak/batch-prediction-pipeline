"""Print the input data joined with its predictions."""
import sqlite3

import pandas as pd

from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query(
    """
    SELECT i.*, p.prediction, p.prediction_timestamp
    FROM input_data i
    LEFT JOIN predictions p ON p.id = i.id
    ORDER BY i.id
    """,
    conn,
)
conn.close()

pd.set_option("display.width", 120)
print(df.to_string(index=False))
print(f"\nRows: {len(df)} | predicted: {df['prediction'].notna().sum()} | waiting: {df['prediction'].isna().sum()}")
