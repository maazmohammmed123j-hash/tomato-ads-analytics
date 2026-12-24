
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_campaigns AS
SELECT
    c.*,
    r.city,
    CASE
        WHEN CAST(c.end_date AS DATE) >= CURRENT_DATE
        THEN TRUE
        ELSE FALSE
    END AS is_currently_active
FROM raw_campaigns c
LEFT JOIN raw_restaurants r
    ON c.restaurant_id = r.restaurant_id
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_campaigns,
    COUNT(DISTINCT campaign_id) AS unique_campaigns,
    COUNT(*) FILTER (
        WHERE city IS NULL
    ) AS missing_city,
    COUNT(*) FILTER (
        WHERE is_currently_active = TRUE
    ) AS currently_active_campaigns
FROM clean_campaigns
""").fetchdf()

print("\n===== CLEAN CAMPAIGNS =====")
print(result.to_string(index=False))

con.close()

print("\nClean campaigns table created successfully!")
