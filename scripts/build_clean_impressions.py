
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_ad_impressions AS
SELECT
    i.*,
    cam.restaurant_id,
    r.city,
    CASE
        WHEN CAST(i.date AS DATE)
             BETWEEN CAST(cam.start_date AS DATE)
             AND CAST(cam.end_date AS DATE)
        THEN TRUE
        ELSE FALSE
    END AS is_within_campaign_dates
FROM raw_ad_impressions i
LEFT JOIN raw_campaigns cam
    ON i.campaign_id = cam.campaign_id
LEFT JOIN raw_restaurants r
    ON cam.restaurant_id = r.restaurant_id
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_records,
    COUNT(*) FILTER (
        WHERE is_within_campaign_dates = TRUE
    ) AS valid_period_records,
    COUNT(*) FILTER (
        WHERE is_within_campaign_dates = FALSE
    ) AS outside_period_records,
    COUNT(*) FILTER (
        WHERE restaurant_id IS NULL
    ) AS missing_restaurant,
    COUNT(*) FILTER (
        WHERE city IS NULL
    ) AS missing_city
FROM clean_ad_impressions
""").fetchdf()

print("\n===== CLEAN AD IMPRESSIONS =====")
print(result.to_string(index=False))

con.close()

print("\nClean impressions table created successfully!")
