
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== ORDER DUPLICATE INVESTIGATION =====")

total = con.execute("""
    SELECT COUNT(*) FROM raw_orders
""").fetchone()[0]

unique_ids = con.execute("""
    SELECT COUNT(DISTINCT order_id)
    FROM raw_orders
""").fetchone()[0]

duplicate_ids = con.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT order_id
        FROM raw_orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
    )
""").fetchone()[0]

extra_rows = total - unique_ids

print(f"Total order rows: {total:,}")
print(f"Unique order IDs: {unique_ids:,}")
print(f"IDs appearing more than once: {duplicate_ids:,}")
print(f"Extra rows beyond first occurrence: {extra_rows:,}")

print("\n===== SAMPLE DUPLICATE ORDER IDs =====")

samples = con.execute("""
    SELECT order_id, COUNT(*) AS occurrences
    FROM raw_orders
    GROUP BY order_id
    HAVING COUNT(*) > 1
    ORDER BY occurrences DESC, order_id
    LIMIT 10
""").fetchdf()

print(samples.to_string(index=False))

con.close()
