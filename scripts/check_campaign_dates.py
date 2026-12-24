
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CAMPAIGN DATE VALIDATION =====")

print("\n1. Campaign date range")

print(con.execute("""
    SELECT
        MIN(start_date) AS earliest_start,
        MAX(start_date) AS latest_start,
        MIN(end_date) AS earliest_end,
        MAX(end_date) AS latest_end
    FROM raw_campaigns
""").fetchdf().to_string(index=False))

print("\n2. Clicks outside campaign active dates")

print(con.execute("""
    SELECT
        COUNT(*) AS total_clicks,
        COUNT(*) FILTER (
            WHERE CAST(c.click_ts AS DATE)
                BETWEEN CAST(ca.start_date AS DATE)
                AND CAST(ca.end_date AS DATE)
        ) AS clicks_within_dates,
        COUNT(*) FILTER (
            WHERE CAST(c.click_ts AS DATE) < CAST(ca.start_date AS DATE)
        ) AS clicks_before_start,
        COUNT(*) FILTER (
            WHERE CAST(c.click_ts AS DATE) > CAST(ca.end_date AS DATE)
        ) AS clicks_after_end
    FROM raw_ad_clicks c
    JOIN raw_campaigns ca
        ON c.campaign_id = ca.campaign_id
""").fetchdf().to_string(index=False))

print("\n3. Sample clicks outside campaign dates")

print(con.execute("""
    SELECT
        c.click_id,
        c.campaign_id,
        c.click_ts,
        ca.start_date,
        ca.end_date
    FROM raw_ad_clicks c
    JOIN raw_campaigns ca
        ON c.campaign_id = ca.campaign_id
    WHERE CAST(c.click_ts AS DATE) < CAST(ca.start_date AS DATE)
       OR CAST(c.click_ts AS DATE) > CAST(ca.end_date AS DATE)
    LIMIT 10
""").fetchdf().to_string(index=False))

con.close()

print("\nCampaign date investigation completed!")
