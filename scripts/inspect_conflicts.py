
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== FIVE CONFLICTING ORDER IDs =====")

query = """
WITH conflicts AS (
    SELECT order_id
    FROM raw_orders
    GROUP BY order_id
    HAVING COUNT(DISTINCT (
        restaurant_id,
        customer_id,
        city,
        order_ts,
        platform,
        app_version,
        payment_method,
        items_value_inr,
        delivery_fee_inr,
        discount_inr,
        status
    )) > 1
)
SELECT o.*
FROM raw_orders o
JOIN conflicts c
    ON o.order_id = c.order_id
ORDER BY o.order_id, o.order_ts
"""

result = con.execute(query).fetchdf()

print(result.to_string(index=False))

print("\nTotal conflicting records:", len(result))

con.close()

print("\nConflict investigation completed!")
