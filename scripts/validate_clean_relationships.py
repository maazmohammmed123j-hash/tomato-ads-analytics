
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Orders without restaurant": """
        SELECT COUNT(*)
        FROM clean_orders o
        LEFT JOIN clean_restaurants r
            ON o.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """,

    "Clicks without campaign": """
        SELECT COUNT(*)
        FROM clean_ad_clicks c
        LEFT JOIN clean_campaigns cam
            ON c.campaign_id = cam.campaign_id
        WHERE cam.campaign_id IS NULL
    """,

    "Clicks without restaurant": """
        SELECT COUNT(*)
        FROM clean_ad_clicks c
        LEFT JOIN clean_restaurants r
            ON c.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """,

    "Click campaign-restaurant mismatches": """
        SELECT COUNT(*)
        FROM clean_ad_clicks c
        JOIN clean_campaigns cam
            ON c.campaign_id = cam.campaign_id
        WHERE c.restaurant_id <> cam.restaurant_id
    """,

    "Impressions without campaign": """
        SELECT COUNT(*)
        FROM clean_ad_impressions i
        LEFT JOIN clean_campaigns cam
            ON i.campaign_id = cam.campaign_id
        WHERE cam.campaign_id IS NULL
    """,

    "Campaigns without restaurant": """
        SELECT COUNT(*)
        FROM clean_campaigns cam
        LEFT JOIN clean_restaurants r
            ON cam.restaurant_id = r.restaurant_id
        WHERE r.restaurant_id IS NULL
    """
}

print("\n===== CLEAN TABLE RELATIONSHIP TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:42} {result:>8}  {status}")

con.close()

print("\nRelationship validation completed!")
