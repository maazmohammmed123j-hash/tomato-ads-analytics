
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

tables = [
    "raw_orders",
    "raw_restaurants",
    "raw_calendar",
    "raw_sessions"
]

for table in tables:
    print(f"\n===== {table.upper()} =====")

    result = con.execute(f"""
        SELECT city, COUNT(*) AS row_count
        FROM {table}
        GROUP BY city
        ORDER BY city
    """).fetchdf()

    print(result.to_string(index=False))

con.close()
print("\nCity investigation completed!")
