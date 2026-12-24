
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== AD IMPRESSIONS FINAL QUALITY =====")

print("\n1. Impression totals")

print(con.execute("""
    SELECT
        COUNT(*) AS total_records,
        SUM(impressions) AS total_impressions,
        SUM(viewable_impressions) AS total_viewable,
        ROUND(
            SUM(viewable_impressions) * 100.0
            / NULLIF(SUM(impressions), 0), 2
        ) AS viewable_rate_percent
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

print("\n2. Impression count validation")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE impressions <= 0)
            AS invalid_impressions,
        COUNT(*) FILTER (WHERE viewable_impressions < 0)
            AS negative_viewable,
        COUNT(*) FILTER (
            WHERE viewable_impressions > impressions
        ) AS viewable_greater_than_total
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

print("\n3. Daily impression distribution")

print(con.execute("""
    SELECT
        MIN(impressions) AS minimum_daily_impressions,
        MAX(impressions) AS maximum_daily_impressions,
        AVG(impressions) AS average_daily_impressions
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

print("\n4. Campaign coverage")

print(con.execute("""
    SELECT
        COUNT(DISTINCT campaign_id) AS campaigns,
        COUNT(DISTINCT date) AS distinct_dates
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

con.close()

print("\nAd impressions final quality investigation completed!")
