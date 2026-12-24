
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

print("\n===== BUILDING CLEAN ORDERS =====")

con.execute("DROP TABLE IF EXISTS clean_orders")

con.execute("""
CREATE TABLE clean_orders AS
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY
                CASE WHEN customer_id IS NOT NULL THEN 0 ELSE 1 END,
                CASE WHEN city = 'Bengaluru' THEN 0 ELSE 1 END
        ) AS row_rank
    FROM raw_orders
)
SELECT
    order_id,
    restaurant_id,
    customer_id,
    CASE

   WHEN city IN ('Bangalore') THEN 'Bengaluru'
    WHEN city = 'Bombay' THEN 'Mumbai'
    WHEN city = 'Calcutta' THEN 'Kolkata'
    WHEN city = 'New Delhi' THEN 'Delhi'
    ELSE city
END AS city,
    order_ts,
    platform,
    app_version,
    payment_method,
    items_value_inr,
    delivery_fee_inr,
    discount_inr,
    status
FROM ranked
WHERE row_rank = 1
""")

total = con.execute(
    "SELECT COUNT(*) FROM clean_orders"
).fetchone()[0]

unique_ids = con.execute(
    "SELECT COUNT(DISTINCT order_id) FROM clean_orders"
).fetchone()[0]

print(f"Clean orders rows: {total:,}")
print(f"Unique order IDs: {unique_ids:,}")
print(f"Duplicate IDs remaining: {total - unique_ids:,}")

print("\n===== CUSTOMER ID CHECK =====")
print(con.execute("""
    SELECT COUNT(*) AS missing_customer_ids
    FROM clean_orders
    WHERE customer_id IS NULL
""").fetchdf().to_string(index=False))

print("\n===== CITY STANDARDIZATION CHECK =====")
print(con.execute("""
    SELECT city, COUNT(*) AS order_count
    FROM clean_orders
    GROUP BY city
    ORDER BY city
""").fetchdf().to_string(index=False))

con.close()
print("\nClean orders table created!")
