import duckdb
import pandas as pd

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
city_days AS (
    SELECT
        d.city,
        d.full_date,
        COALESCE(g.daily_gmv, 0) AS daily_gmv,
        CASE
            WHEN d.city IN (
                'Bengaluru', 'Hyderabad', 'Pune', 'Chennai'
            )
            THEN 'Treatment'
            ELSE 'Control'
        END AS city_group,
        DATE_DIFF(
            'week',
            DATE '2026-06-01',
            d.full_date
        ) AS event_week
    FROM dim_city_date d
    LEFT JOIN daily_gmv g
        ON d.city = g.city
        AND d.full_date = g.order_date
    WHERE d.full_date BETWEEN
        DATE '2026-04-06' AND DATE '2026-07-26'
)
SELECT
    event_week,
    city_group,
    AVG(daily_gmv) AS avg_daily_gmv
FROM city_days
GROUP BY event_week, city_group
ORDER BY event_week, city_group
"""

df = con.execute(query).df()
con.close()

pivot = df.pivot(
    index="event_week",
    columns="city_group",
    values="avg_daily_gmv"
)

pivot["gap"] = pivot["Treatment"] - pivot["Control"]

print("\n===== EVENT STUDY: WEEKLY GMV =====")
print(pivot.round(2).to_string())

print("\nEvent-study calculation completed.")