
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CAMPAIGN QUALITY CHECKS =====")

checks = {
    "Duplicate campaign IDs": """
        SELECT COUNT(*) - COUNT(DISTINCT campaign_id)
        FROM raw_campaigns
    """,
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE campaign_id IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE restaurant_id IS NULL
    """,
    "Missing start dates": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE start_date IS NULL
    """,
    "Missing end dates": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE end_date IS NULL
    """,
    "End date before start date": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE end_date < start_date
    """,
    "Negative CPC bids": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE cpc_bid_inr < 0
    """,
    "Non-positive daily budgets": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE daily_budget_inr <= 0
    """,
    "Missing objectives": """
        SELECT COUNT(*) FROM raw_campaigns
        WHERE objective IS NULL
    """
}

for label, query in checks.items():
    count = con.execute(query).fetchone()[0]
    print(f"{label}: {count:,}")

print("\n===== CAMPAIGN OBJECTIVES =====")

print(con.execute("""
    SELECT objective, COUNT(*) AS campaign_count
    FROM raw_campaigns
    GROUP BY objective
    ORDER BY objective
""").fetchdf().to_string(index=False))

print("\n===== CAMPAIGN DATE RANGE =====")

print(con.execute("""
    SELECT
        MIN(start_date) AS earliest_start,
        MAX(end_date) AS latest_end,
        AVG(cpc_bid_inr) AS average_cpc_bid,
        AVG(daily_budget_inr) AS average_daily_budget
    FROM raw_campaigns
""").fetchdf().to_string(index=False))

con.close()
print("\nCampaign quality investigation completed!")
