
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== RESTAURANT DATA QUALITY =====")

print("\n1. Missing values")

print(con.execute("""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) - COUNT(restaurant_id) AS missing_id,
        COUNT(*) - COUNT(name) AS missing_name,
        COUNT(*) - COUNT(city) AS missing_city,
        COUNT(*) - COUNT(cuisine) AS missing_cuisine,
        COUNT(*) - COUNT(rating) AS missing_rating,
        COUNT(*) - COUNT(avg_item_price) AS missing_price,
        COUNT(*) - COUNT(onboarded_at) AS missing_onboarded_date
    FROM raw_restaurants
""").fetchdf().to_string(index=False))

print("\n2. Duplicate restaurant IDs")

print(con.execute("""
    SELECT restaurant_id, COUNT(*) AS record_count
    FROM raw_restaurants
    GROUP BY restaurant_id
    HAVING COUNT(*) > 1
""").fetchdf().to_string(index=False))

print("\n3. Rating validation")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE rating < 0 OR rating > 5)
            AS invalid_ratings,
        MIN(rating) AS minimum_rating,
        MAX(rating) AS maximum_rating
    FROM raw_restaurants
""").fetchdf().to_string(index=False))

print("\n4. Average item price validation")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE avg_item_price <= 0)
            AS invalid_prices,
        MIN(avg_item_price) AS minimum_price,
        MAX(avg_item_price) AS maximum_price
    FROM raw_restaurants
""").fetchdf().to_string(index=False))

print("\n5. Restaurant city coverage")

print(con.execute("""
    SELECT city, COUNT(*) AS restaurant_count
    FROM raw_restaurants
    GROUP BY city
    ORDER BY city
""").fetchdf().to_string(index=False))

print("\n6. Onboarding date range")

print(con.execute("""
    SELECT
        MIN(onboarded_at) AS earliest_onboarding,
        MAX(onboarded_at) AS latest_onboarding
    FROM raw_restaurants
""").fetchdf().to_string(index=False))

con.close()

print("\nRestaurant quality investigation completed!")
