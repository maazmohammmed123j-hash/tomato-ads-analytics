
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== DUPLICATE CLASSIFICATION =====")

# Compare all business fields for repeated order IDs.
summary = con.execute("""
    WITH duplicate_groups AS (
        SELECT
            order_id,
            COUNT(*) AS occurrences,
            COUNT(DISTINCT (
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
            )) AS versions
        FROM raw_orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
    )
    SELECT
        CASE
            WHEN versions = 1 THEN 'Exact duplicates'
            ELSE 'Conflicting duplicates'
        END AS duplicate_type,
        COUNT(*) AS order_id_count
    FROM duplicate_groups
    GROUP BY duplicate_type
    ORDER BY duplicate_type
""").fetchdf()

print(summary.to_string(index=False))

print("\n===== SAMPLE DUPLICATE RECORDS =====")

samples = con.execute("""
    SELECT *
    FROM raw_orders
    WHERE order_id IN (
        SELECT order_id
        FROM raw_orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
        ORDER BY order_id
        LIMIT 3
    )
    ORDER BY order_id, order_ts
""").fetchdf()

print(samples.to_string(index=False))

con.close()

print("\nDuplicate inspection completed!")
