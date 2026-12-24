import os
import duckdb

DB_PATH = "data/warehouse/tomato_ads.duckdb"
OUTPUT_DIR = "data/dashboard"

os.makedirs(OUTPUT_DIR, exist_ok=True)

con = duckdb.connect(DB_PATH, read_only=True)

# 1. Daily delivered GMV
daily_query = """
SELECT
    CAST(order_ts AS DATE) AS order_date,
    ROUND(SUM(delivered_gmv_inr), 2) AS delivered_gmv
FROM fact_orders
WHERE status = 'delivered'
GROUP BY 1
ORDER BY 1
"""

daily = con.execute(daily_query).df()
daily.to_csv(f"{OUTPUT_DIR}/daily_gmv.csv", index=False)

# 2. City-wise advertising performance
city_query = """
SELECT
    city,
    COUNT(*) AS clicks,
    ROUND(SUM(ad_spend_inr), 2) AS ad_spend
FROM fact_ad_clicks
WHERE is_within_campaign_dates = TRUE
GROUP BY city
ORDER BY ad_spend DESC
"""

city = con.execute(city_query).df()
city.to_csv(f"{OUTPUT_DIR}/city_performance.csv", index=False)

# 3. Business KPIs
kpi_query = """
SELECT
    (
        SELECT SUM(delivered_gmv_inr)
        FROM fact_orders
        WHERE status = 'delivered'
    ) AS delivered_gmv,

    (
        SELECT COUNT(DISTINCT restaurant_id)
        FROM dim_campaigns
    ) AS advertisers,

    (
        SELECT SUM(ad_spend_inr)
        FROM fact_ad_clicks
        WHERE is_within_campaign_dates = TRUE
    ) AS ad_spend
"""

kpi = con.execute(kpi_query).df()
kpi.to_csv(f"{OUTPUT_DIR}/business_kpis.csv", index=False)

con.close()

print("Dashboard export completed!")
print(f"Daily GMV rows: {len(daily)}")
print(f"City rows: {len(city)}")
print("KPI file created.")
print("Total delivered GMV:", kpi.iloc[0]["delivered_gmv"])
print("Total advertisers:", kpi.iloc[0]["advertisers"])
print("Total ad spend:", kpi.iloc[0]["ad_spend"])
