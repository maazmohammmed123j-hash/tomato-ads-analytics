
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== IMPRESSION QUALITY CHECKS =====")

checks = {
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE campaign_id IS NULL
    """,
    "Missing dates": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE date IS NULL
    """,
    "Negative impressions": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE impressions < 0
    """,
    "Negative viewable impressions": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE viewable_impressions < 0
    """,
    "Viewable greater than total impressions": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE viewable_impressions > impressions
    """,
    "Missing impression counts": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE impressions IS NULL
    """,
    "Missing viewable counts": """
        SELECT COUNT(*) FROM raw_ad_impressions
        WHERE viewable_impressions IS NULL
    """
}

for label, query in checks.items():
    count = con.execute(query).fetchone()[0]
    print(f"{label}: {count:,}")

print("\n===== IMPRESSION SUMMARY =====")

print(con.execute("""
    SELECT
        COUNT(*) AS records,
        SUM(impressions) AS total_impressions,
        SUM(viewable_impressions) AS total_viewable,
        MIN(impressions) AS minimum_impressions,
        MAX(impressions) AS maximum_impressions
    FROM raw_ad_impressions
""").fetchdf().to_string(index=False))

con.close()
print("\nImpression quality investigation completed!")
