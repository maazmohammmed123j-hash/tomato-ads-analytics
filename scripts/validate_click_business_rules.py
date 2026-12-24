
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing click IDs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE click_id IS NULL
    """,
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE campaign_id IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE restaurant_id IS NULL
    """,
    "Missing click timestamps": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE click_ts IS NULL
    """,
    "Missing click costs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE cost_inr IS NULL
    """,
    "Negative click costs": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE cost_inr < 0
    """,
    "Clicks outside campaign dates": """
        SELECT COUNT(*) FROM clean_ad_clicks
        WHERE is_within_campaign_dates = FALSE
    """
}

print("\n===== AD CLICK BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:35} {result:>8}  {status}")

print("\n===== CLICK PLATFORM DISTRIBUTION =====")

print(con.execute("""
    SELECT platform, COUNT(*) AS total_clicks
    FROM clean_ad_clicks
    GROUP BY platform
    ORDER BY platform
""").fetchdf().to_string(index=False))

con.close()

print("\nAd click business-rule validation completed!")
