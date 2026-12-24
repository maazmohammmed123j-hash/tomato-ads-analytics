
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CLICK-CAMPAIGN RELATIONSHIP =====")

print(con.execute("""
    SELECT
        COUNT(*) AS total_clicks,
        COUNT(c.campaign_id) AS matched_campaigns,
        COUNT(*) - COUNT(c.campaign_id) AS unmatched_campaigns
    FROM raw_ad_clicks a
    LEFT JOIN raw_campaigns c
        ON a.campaign_id = c.campaign_id
""").fetchdf().to_string(index=False))

print("\n===== CAMPAIGN-RESTAURANT MISMATCHES =====")

print(con.execute("""
    SELECT
        COUNT(*) AS mismatch_count
    FROM raw_ad_clicks a
    JOIN raw_campaigns c
        ON a.campaign_id = c.campaign_id
    WHERE a.restaurant_id <> c.restaurant_id
""").fetchdf().to_string(index=False))

print("\n===== UNMATCHED CAMPAIGN SAMPLES =====")

print(con.execute("""
    SELECT
        a.campaign_id,
        COUNT(*) AS click_count
    FROM raw_ad_clicks a
    LEFT JOIN raw_campaigns c
        ON a.campaign_id = c.campaign_id
    WHERE c.campaign_id IS NULL
    GROUP BY a.campaign_id
    ORDER BY click_count DESC
    LIMIT 10
""").fetchdf().to_string(index=False))

con.close()
print("\nCampaign relationship investigation completed!")
