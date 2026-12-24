
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

tables = [
    ("raw_orders", "order_ts", "city"),
    ("raw_ad_clicks", "click_ts", None),
    ("raw_ad_impressions", "date", None),
    ("raw_campaigns", "start_date", None),
    ("raw_restaurants", "onboarded_at", "city"),
    ("raw_sessions", "date", "city"),
    ("raw_calendar", "date", "city"),
]

print("\n===== SOURCE DATA COVERAGE =====")

for table, date_col, city_col in tables:
    print(f"\n--- {table} ---")

    city_sql = (
        f"COUNT(DISTINCT {city_col}) AS cities,"
        if city_col else ""
    )

    query = f"""
        SELECT
            COUNT(*) AS total_rows,
            MIN(CAST({date_col} AS DATE)) AS first_date,
            MAX(CAST({date_col} AS DATE)) AS last_date,
            {city_sql}
            COUNT(*) AS checked_rows
        FROM {table}
    """

    result = con.execute(query).fetchdf()
    print(result.to_string(index=False))

con.close()

print("\nSource coverage investigation completed!")
