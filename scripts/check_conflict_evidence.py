
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CITY NAME INVESTIGATION =====")

print(con.execute("""
    SELECT city, COUNT(*) AS order_rows
    FROM raw_orders
    WHERE city IN ('Bangalore', 'Bengaluru')
    GROUP BY city
    ORDER BY city
""").fetchdf().to_string(index=False))

print("\n===== RESTAURANT CITY NAMES =====")

print(con.execute("""
    SELECT city, COUNT(*) AS restaurant_count
    FROM raw_restaurants
    WHERE city IN ('Bangalore', 'Bengaluru')
    GROUP BY city
    ORDER BY city
""").fetchdf().to_string(index=False))

print("\n===== CUSTOMER ID INVESTIGATION =====")

print(con.execute("""
    SELECT customer_id, COUNT(*) AS order_count
    FROM raw_orders
    WHERE customer_id IN ('U216713', 'U713862', 'U805924')
    GROUP BY customer_id
    ORDER BY customer_id
""").fetchdf().to_string(index=False))

print("\n===== CONFLICTING ORDER SUMMARY =====")

print(con.execute("""
    SELECT
        order_id,
        COUNT(*) AS row_count,
        COUNT(DISTINCT customer_id) AS distinct_customer_ids,
        COUNT(DISTINCT city) AS distinct_city_names
    FROM raw_orders
    WHERE order_id IN (
        'O0008197',
        'O0088332',
        'O0258968',
        'O0657796',
        'O0727467'
    )
    GROUP BY order_id
    ORDER BY order_id
""").fetchdf().to_string(index=False))

con.close()
print("\nEvidence investigation completed!")
