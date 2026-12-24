
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== IMPRESSION DATE VALIDATION =====")

print("\n1. Impression date range")

print(con.execute("""
    SELECT
        MIN(date) AS first_impression_date,
        MAX(date) AS last_impression_date,
        COUNT(*) AS total_records,
        COUNT(DISTINCT campaign_id) AS campaigns
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

print("\n2. Impressions outside campaign dates")

print(con.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(*) FILTER (
            WHERE CAST(i.date AS DATE)
                BETWEEN CAST(c.start_date AS DATE)
                AND CAST(c.end_date AS DATE)
        ) AS records_within_dates,
        COUNT(*) FILTER (
            WHERE CAST(i.date AS DATE) < CAST(c.start_date AS DATE)
        ) AS records_before_start,
        COUNT(*) FILTER (
            WHERE CAST(i.date AS DATE) > CAST(c.end_date AS DATE)
        ) AS records_after_end
    FROM raw_ad_impressions i
    JOIN raw_campaigns c
        ON i.campaign_id = c.campaign_id
""").fetchdf().to_string(index=False))

print("\n3. Sample records outside campaign dates")

print(con.execute("""
    SELECT
        i.campaign_id,
        i.date,
        i.impressions,
        c.start_date,
        c.end_date
    FROM raw_ad_impressions i
    JOIN raw_campaigns c
        ON i.campaign_id = c.campaign_id
    WHERE CAST(i.date AS DATE) < CAST(c.start_date AS DATE)
       OR CAST(i.date AS DATE) > CAST(c.end_date AS DATE)
    LIMIT 10
""").fetchdf().to_string(index=False))

print("\n4. Duplicate campaign-date records")

print(con.execute("""
    SELECT
        campaign_id,
        date,
        COUNT(*) AS record_count
    FROM raw_ad_impressions
    GROUP BY campaign_id, date
    HAVING COUNT(*) > 1
    LIMIT 20
""").fetchdf().to_string(index=False))

con.close()

print("\nImpression date investigation completed!")
