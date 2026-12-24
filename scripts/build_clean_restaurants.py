
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_restaurants AS
SELECT
    *,
    CASE
        WHEN rating BETWEEN 1 AND 5
         AND avg_item_price > 0
        THEN TRUE
        ELSE FALSE
    END AS is_valid_restaurant_record
FROM raw_restaurants
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_restaurants,
    COUNT(DISTINCT restaurant_id) AS unique_restaurants,
    COUNT(*) FILTER (
        WHERE is_valid_restaurant_record = TRUE
    ) AS valid_records,
    COUNT(*) FILTER (
        WHERE is_valid_restaurant_record = FALSE
    ) AS invalid_records
FROM clean_restaurants
""").fetchdf()

print("\n===== CLEAN RESTAURANTS =====")
print(result.to_string(index=False))

con.close()

print("\nClean restaurants table created successfully!")
