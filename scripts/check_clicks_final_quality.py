
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== AD CLICKS FINAL QUALITY =====")

print("\n1. Click timestamp range")

print(con.execute("""
    SELECT
        MIN(click_ts) AS first_click,
        MAX(click_ts) AS last_click
    FROM raw_ad_clicks
""").fetchdf().to_string(index=False))

print("\n2. Click cost distribution")

print(con.execute("""
    SELECT
        MIN(cost_inr) AS minimum_cost,
        MAX(cost_inr) AS maximum_cost,
        AVG(cost_inr) AS average_cost,
        SUM(cost_inr) AS total_ad_spend
    FROM raw_ad_clicks
""").fetchdf().to_string(index=False))

print("\n3. Missing customer IDs")

print(con.execute("""
    SELECT
        COUNT(*) AS total_clicks,
        COUNT(*) - COUNT(customer_id) AS missing_customer_ids
    FROM raw_ad_clicks
""").fetchdf().to_string(index=False))

print("\n4. Click platform distribution")

print(con.execute("""
    SELECT platform, COUNT(*) AS click_count
    FROM raw_ad_clicks
    GROUP BY platform
    ORDER BY click_count DESC
""").fetchdf().to_string(index=False))

print("\n5. Click IDs and campaign coverage")

print(con.execute("""
    SELECT
        COUNT(DISTINCT click_id) AS unique_click_ids,
        COUNT(DISTINCT campaign_id) AS campaigns,
        COUNT(DISTINCT restaurant_id) AS restaurants
    FROM raw_ad_clicks
""").fetchdf().to_string(index=False))

con.close()

print("\nAd clicks final quality investigation completed!")
