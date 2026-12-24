
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing campaign IDs": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE campaign_id IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE restaurant_id IS NULL
    """,
    "Missing start dates": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE start_date IS NULL
    """,
    "Missing end dates": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE end_date IS NULL
    """,
    "Invalid campaign date ranges": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE start_date > end_date
    """,
    "Negative CPC bids": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE cpc_bid_inr < 0
    """,
    "Non-positive daily budgets": """
        SELECT COUNT(*) FROM clean_campaigns
        WHERE daily_budget_inr <= 0
    """
}

print("\n===== CAMPAIGN BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:35} {result:>8}  {status}")

print("\n===== CAMPAIGN OBJECTIVE DISTRIBUTION =====")

print(con.execute("""
    SELECT objective, COUNT(*) AS total_campaigns
    FROM clean_campaigns
    GROUP BY objective
    ORDER BY objective
""").fetchdf().to_string(index=False))

con.close()

print("\nCampaign business-rule validation completed!")
