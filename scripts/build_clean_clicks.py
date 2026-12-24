
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_ad_clicks AS
SELECT
    c.*,
    r.city,
    CASE
        WHEN CAST(c.click_ts AS DATE)
             BETWEEN CAST(cam.start_date AS DATE)
             AND CAST(cam.end_date AS DATE)
        THEN TRUE
        ELSE FALSE
    END AS is_within_campaign_dates
FROM raw_ad_clicks c
LEFT JOIN raw_campaigns cam
    ON c.campaign_id = cam.campaign_id
LEFT JOIN raw_restaurants r
    ON c.restaurant_id = r.restaurant_id
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_clicks,
    COUNT(DISTINCT click_id) AS unique_clicks,
    COUNT(*) FILTER (
        WHERE is_within_campaign_dates = TRUE
    ) AS valid_period_clicks,
    COUNT(*) FILTER (
        WHERE is_within_campaign_dates = FALSE
    ) AS outside_period_clicks,
    COUNT(*) FILTER (
        WHERE city IS NULL
    ) AS missing_city
FROM clean_ad_clicks
""").fetchdf()

print("\n===== CLEAN AD CLICKS =====")
print(result.to_string(index=False))

con.close()

print("\nClean clicks table created successfully!")
