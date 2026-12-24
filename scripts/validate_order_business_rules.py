
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Unexpected order statuses": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE status NOT IN (
            'delivered',
            'cancelled',
            'payment_failed'
        )
    """,
    "Negative item values": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE items_value_inr < 0
    """,
    "Negative delivery fees": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE delivery_fee_inr < 0
    """,
    "Negative discounts": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE discount_inr < 0
    """,
    "Missing order timestamps": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE order_ts IS NULL
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*)
        FROM clean_orders
        WHERE restaurant_id IS NULL
    """
}

print("\n===== ORDER BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:32} {result:>8}  {status}")

print("\n===== ORDER STATUS DISTRIBUTION =====")

print(con.execute("""
    SELECT status, COUNT(*) AS total_orders
    FROM clean_orders
    GROUP BY status
    ORDER BY status
""").fetchdf().to_string(index=False))

con.close()

print("\nOrder business-rule validation completed!")
