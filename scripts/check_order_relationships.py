
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== ORDER-RESTAURANT RELATIONSHIP =====")

result = con.execute("""
    SELECT
        COUNT(*) AS total_orders,
        COUNT(r.restaurant_id) AS matched_orders,
        COUNT(*) - COUNT(r.restaurant_id) AS unmatched_orders
    FROM clean_orders o
    LEFT JOIN raw_restaurants r
        ON o.restaurant_id = r.restaurant_id
""").fetchdf()

print(result.to_string(index=False))

print("\n===== UNMATCHED RESTAURANT IDs =====")

print(con.execute("""
    SELECT
        o.restaurant_id,
        COUNT(*) AS order_count
    FROM clean_orders o
    LEFT JOIN raw_restaurants r
        ON o.restaurant_id = r.restaurant_id
    WHERE r.restaurant_id IS NULL
    GROUP BY o.restaurant_id
    ORDER BY order_count DESC
""").fetchdf().to_string(index=False))

con.close()
print("\nRelationship investigation completed!")
