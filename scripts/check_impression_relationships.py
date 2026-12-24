
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== IMPRESSION-CAMPAIGN RELATIONSHIP =====")

print(con.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(c.campaign_id) AS matched_records,
        COUNT(*) - COUNT(c.campaign_id) AS unmatched_records
    FROM raw_ad_impressions i
    LEFT JOIN raw_campaigns c
        ON i.campaign_id = c.campaign_id
""").fetchdf().to_string(index=False))

print("\n===== UNMATCHED CAMPAIGN SAMPLES =====")

print(con.execute("""
    SELECT
        i.campaign_id,
        COUNT(*) AS impression_records
    FROM raw_ad_impressions i
    LEFT JOIN raw_campaigns c
        ON i.campaign_id = c.campaign_id
    WHERE c.campaign_id IS NULL
    GROUP BY i.campaign_id
    ORDER BY impression_records DESC
    LIMIT 10
""").fetchdf().to_string(index=False))

con.close()
print("\nImpression relationship investigation completed!")
