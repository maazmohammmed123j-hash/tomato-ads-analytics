
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
WAREHOUSE = ROOT / "data" / "warehouse"
DB = WAREHOUSE / "tomato_ads.duckdb"

WAREHOUSE.mkdir(parents=True, exist_ok=True)

FILES = {
    "raw_orders": "orders.csv",
    "raw_ad_clicks": "ad_clicks.csv",
    "raw_ad_impressions": "ad_impressions.csv",
    "raw_campaigns": "campaigns.csv",
    "raw_restaurants": "restaurants.csv",
    "raw_sessions": "sessions.csv",
    "raw_calendar": "calendar.csv",
}

con = duckdb.connect(str(DB))

try:
    for table, filename in FILES.items():
        csv_path = RAW / filename

        if not csv_path.exists():
            raise FileNotFoundError(f"Missing file: {csv_path}")

        path_for_sql = str(csv_path).replace("'", "''")

        con.execute(f"""
            CREATE OR REPLACE TABLE {table} AS
            SELECT *
            FROM read_csv_auto('{path_for_sql}', header = true)
        """)

        count = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"Loaded {table}: {count:,} rows")

    print("\nDatabase created successfully!")
    print(f"Database location: {DB}")

finally:
    con.close()
