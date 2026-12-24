
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM clean_ad_impressions
        WHERE campaign_id IS NULL
    """,
    "Missing impression dates": """
    SELECT COUNT(*) FROM clean_ad_impressions
    WHERE date IS NULL
""",
    "Negative served impressions": """
        SELECT COUNT(*) FROM clean_ad_impressions
        WHERE impressions < 0
    """,
    "Negative viewable impressions": """
        SELECT COUNT(*) FROM clean_ad_impressions
        WHERE viewable_impressions < 0
    """,
    "Viewable greater than served": """
        SELECT COUNT(*) FROM clean_ad_impressions
        WHERE viewable_impressions > impressions
    """,
    "Outside campaign dates": """
        SELECT COUNT(*) FROM clean_ad_impressions
        WHERE is_within_campaign_dates = FALSE
    """
}

print("\n===== IMPRESSION BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:35} {result:>8}  {status}")

print("\n===== IMPRESSION SUMMARY =====")

print(con.execute("""
    SELECT
        COUNT(*) AS records,
        SUM(impressions) AS served_impressions,
        SUM(viewable_impressions) AS viewable_impressions
    FROM clean_ad_impressions
""").fetchdf().to_string(index=False))

con.close()

print("\nImpression business-rule validation completed!")
