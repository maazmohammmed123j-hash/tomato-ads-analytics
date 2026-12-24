
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing restaurant IDs": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE restaurant_id IS NULL
    """,
    "Missing cities": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE city IS NULL
    """,
    "Missing cuisines": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE cuisine IS NULL
    """,
    "Missing ratings": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE rating IS NULL
    """,
    "Invalid ratings": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE rating < 0 OR rating > 5
    """,
    "Missing average item prices": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE avg_item_price IS NULL
    """,
    "Non-positive average item prices": """
        SELECT COUNT(*) FROM clean_restaurants
        WHERE avg_item_price <= 0
    """,
    "Duplicate restaurant IDs": """
        SELECT COUNT(*) FROM (
            SELECT restaurant_id
            FROM clean_restaurants
            GROUP BY restaurant_id
            HAVING COUNT(*) > 1
        )
    """
}

print("\n===== RESTAURANT BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:38} {result:>8}  {status}")

print("\n===== RESTAURANT SUMMARY =====")

print(con.execute("""
    SELECT
        COUNT(*) AS restaurants,
        COUNT(DISTINCT city) AS cities,
        MIN(rating) AS minimum_rating,
        MAX(rating) AS maximum_rating,
        MIN(avg_item_price) AS minimum_item_price,
        MAX(avg_item_price) AS maximum_item_price
    FROM clean_restaurants
""").fetchdf().to_string(index=False))

con.close()

print("\nRestaurant business-rule validation completed!")
