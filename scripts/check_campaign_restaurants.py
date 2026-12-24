
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CAMPAIGN-RESTAURANT RELATIONSHIP =====")

print(con.execute("""
    SELECT
        COUNT(*) AS total_campaigns,
        COUNT(r.restaurant_id) AS matched_restaurants,
        COUNT(*) - COUNT(r.restaurant_id) AS unmatched_restaurants
    FROM raw_campaigns c
    LEFT JOIN raw_restaurants r
        ON c.restaurant_id = r.restaurant_id
""").fetchdf().to_string(index=False))

print("\n===== UNMATCHED RESTAURANTS =====")

print(con.execute("""
    SELECT c.restaurant_id, COUNT(*) AS campaign_count
    FROM raw_campaigns c
    LEFT JOIN raw_restaurants r
        ON c.restaurant_id = r.restaurant_id
    WHERE r.restaurant_id IS NULL
    GROUP BY c.restaurant_id
""").fetchdf().to_string(index=False))

con.close()
print("\nCampaign-restaurant investigation completed!")
