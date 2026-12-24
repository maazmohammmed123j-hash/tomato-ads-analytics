
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Duplicate order IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT order_id)
        FROM clean_orders
    """,
    "Duplicate click IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT click_id)
        FROM clean_ad_clicks
    """,
    "Duplicate campaign IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT campaign_id)
        FROM clean_campaigns
    """,
    "Duplicate restaurant IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT restaurant_id)
        FROM clean_restaurants
    """,
    "Missing order IDs": """
        SELECT COUNT(*) FROM clean_orders
        WHERE order_id IS NULL
    """,
    "Missing click IDs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE click_id IS NULL
    """,
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE campaign_id IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE restaurant_id IS NULL
    """
}

print("\n===== CLEAN TABLE KEY TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:30} {result:>8}  {status}")

con.close()

print("\nKey validation completed!")
