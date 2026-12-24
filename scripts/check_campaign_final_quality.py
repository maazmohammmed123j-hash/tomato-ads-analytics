
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CAMPAIGN FINAL QUALITY =====")

print("\n1. Missing values")

print(con.execute("""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) - COUNT(campaign_id) AS missing_campaign_id,
        COUNT(*) - COUNT(restaurant_id) AS missing_restaurant_id,
        COUNT(*) - COUNT(start_date) AS missing_start_date,
        COUNT(*) - COUNT(end_date) AS missing_end_date,
        COUNT(*) - COUNT(cpc_bid_inr) AS missing_cpc,
        COUNT(*) - COUNT(daily_budget_inr) AS missing_budget,
        COUNT(*) - COUNT(objective) AS missing_objective
    FROM raw_campaigns
""").fetchdf().to_string(index=False))

print("\n2. Duplicate campaign IDs")

print(con.execute("""
    SELECT campaign_id, COUNT(*) AS record_count
    FROM raw_campaigns
    GROUP BY campaign_id
    HAVING COUNT(*) > 1
""").fetchdf().to_string(index=False))

print("\n3. Campaign budget and CPC validation")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE cpc_bid_inr <= 0) AS invalid_cpc,
        COUNT(*) FILTER (WHERE daily_budget_inr <= 0) AS invalid_budget,
        MIN(cpc_bid_inr) AS min_cpc,
        MAX(cpc_bid_inr) AS max_cpc,
        MIN(daily_budget_inr) AS min_budget,
        MAX(daily_budget_inr) AS max_budget
    FROM raw_campaigns
""").fetchdf().to_string(index=False))

print("\n4. Campaign objective distribution")

print(con.execute("""
    SELECT objective, COUNT(*) AS campaign_count
    FROM raw_campaigns
    GROUP BY objective
    ORDER BY campaign_count DESC
""").fetchdf().to_string(index=False))

con.close()

print("\nCampaign final quality investigation completed!")
