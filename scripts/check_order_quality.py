
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Negative item values": """
        SELECT COUNT(*) FROM clean_orders
        WHERE items_value_inr < 0
    """,
    "Negative delivery fees": """
        SELECT COUNT(*) FROM clean_orders
        WHERE delivery_fee_inr < 0
    """,
    "Negative discounts": """
        SELECT COUNT(*) FROM clean_orders
        WHERE discount_inr < 0
    """,
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM clean_orders
        WHERE restaurant_id IS NULL
    """,
    "Missing order timestamps": """
        SELECT COUNT(*) FROM clean_orders
        WHERE order_ts IS NULL
    """,
    "Missing order statuses": """
        SELECT COUNT(*) FROM clean_orders
        WHERE status IS NULL
    """,
    "Zero or negative item values": """
        SELECT COUNT(*) FROM clean_orders
        WHERE items_value_inr <= 0
    """
}

print("\n===== ORDER DATA QUALITY CHECKS =====")

for label, query in checks.items():
    count = con.execute(query).fetchone()[0]
    print(f"{label}: {count:,}")

print("\n===== ORDER STATUS CATEGORIES =====")

print(con.execute("""
    SELECT status, COUNT(*) AS order_count
    FROM clean_orders
    GROUP BY status
    ORDER BY status
""").fetchdf().to_string(index=False))

con.close()
print("\nOrder quality investigation completed!")
