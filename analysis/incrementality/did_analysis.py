
import duckdb
import pandas as pd
from scipy.stats import linregress

con = duckdb.connect(
    "data/warehouse/tomato_ads.duckdb",
    read_only=True
)

query = """
WITH daily_gmv AS (
    SELECT
        city,
        order_date,
        SUM(delivered_gmv_inr) AS daily_gmv
    FROM fact_orders
    GROUP BY city, order_date
),

complete_days AS (
    SELECT
        d.city,
        d.full_date,
        COALESCE(g.daily_gmv, 0) AS daily_gmv,
        CASE
            WHEN d.city IN (
                'Bengaluru', 'Hyderabad', 'Pune', 'Chennai'
            ) THEN 'Treatment'
            ELSE 'Control'
        END AS city_group
    FROM dim_city_date d
    LEFT JOIN daily_gmv g
        ON d.city = g.city
        AND d.full_date = g.order_date
    WHERE d.full_date BETWEEN
        DATE '2026-04-06' AND DATE '2026-05-31'
),

weekly AS (
    SELECT
        city,
        city_group,
        DATE_TRUNC('week', full_date) AS week_start,
        AVG(daily_gmv) AS avg_daily_gmv
    FROM complete_days
    GROUP BY city, city_group, week_start
)

SELECT
    week_start,
    city_group,
    AVG(avg_daily_gmv) AS avg_daily_gmv
FROM weekly
GROUP BY week_start, city_group
ORDER BY week_start, city_group
"""

df = con.execute(query).df()
con.close()

pivot = df.pivot(
    index="week_start",
    columns="city_group",
    values="avg_daily_gmv"
)

pivot["gap"] = pivot["Treatment"] - pivot["Control"]

print("\n===== WEEKLY PRE-LAUNCH GAP =====")
print(pivot.round(2).to_string())

trend = linregress(
    range(len(pivot)),
    pivot["gap"]
)

print("\n===== TREND DIAGNOSTIC =====")
print(f"Weekly gap slope: ₹{trend.slope:.2f}")
print(f"R-squared: {trend.rvalue ** 2:.3f}")
print(f"Trend p-value: {trend.pvalue:.4f}")
print(f"95% slope CI: ₹{trend.slope - 2.447 * trend.stderr:.2f} to ₹{trend.slope + 2.447 * trend.stderr:.2f}")
