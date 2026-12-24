
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== AD CLICK QUALITY =====")

checks = {
    "Missing click IDs": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE click_id IS NULL
    """,
    "Duplicate click IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT click_id)
        FROM raw_ad_clicks
    """,
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE campaign_id IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE restaurant_id IS NULL
    """,
    "Missing click timestamps": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE click_ts IS NULL
    """,
    "Negative click costs": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE cost_inr < 0
    """,
    "Missing click costs": """
        SELECT COUNT(*) FROM raw_ad_clicks
        WHERE cost_inr IS NULL
    """
}

for label, query in checks.items():
    count = con.execute(query).fetchone()[0]
    print(f"{label}: {count:,}")

print("\n===== CLICK COST SUMMARY =====")

print(con.execute("""
    SELECT
        MIN(cost_inr) AS minimum_cost,
        MAX(cost_inr) AS maximum_cost,
        AVG(cost_inr) AS average_cost,
        SUM(cost_inr) AS total_ad_spend
    FROM raw_ad_clicks
""").fetchdf().to_string(index=False))

con.close()
print("\nAdvertising quality investigation completed!")
