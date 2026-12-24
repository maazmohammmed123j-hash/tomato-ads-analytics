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
            WHEN d.city IN ('Bengaluru', 'Hyderabad', 'Pune', 'Chennai')
            THEN 'Treatment'
            ELSE 'Control'
        END AS city_group,
        CASE
            WHEN d.full_date BETWEEN DATE '2026-04-06'
                                 AND DATE '2026-05-31'
            THEN 'Pre'
            ELSE 'Post'
        END AS period
    FROM dim_city_date d
    LEFT JOIN daily_gmv g
        ON d.city = g.city
        AND d.full_date = g.order_date
    WHERE
        d.full_date BETWEEN DATE '2026-04-06'
                        AND DATE '2026-07-26'
)
SELECT
    city,
    city_group,
    period,
    AVG(daily_gmv) AS avg_daily_gmv
FROM city_days
GROUP BY city, city_group, period
ORDER BY city, period
"""

df = con.execute(query).df()
con.close()

wide = df.pivot(
    index=["city", "city_group"],
    columns="period",
    values="avg_daily_gmv"
).reset_index()

wide["change"] = wide["Post"] - wide["Pre"]

def calculate_did(data):
    treatment = data[data["city_group"] == "Treatment"]["change"].mean()
    control = data[data["city_group"] == "Control"]["change"].mean()
    return treatment - control

print("\n===== CITY-LEVEL GMV CHANGES =====")
print(wide.round(2).to_string(index=False))

print("\n===== LEAVE-ONE-CITY-OUT ROBUSTNESS =====")
print(f"Full-sample DiD: ₹{calculate_did(wide):,.2f}")

for city in wide["city"]:
    reduced = wide[wide["city"] != city]
    estimate = calculate_did(reduced)
    print(f"Excluding {city}: ₹{estimate:,.2f}")

print("\nRobustness check completed.")
