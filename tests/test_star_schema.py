import duckdb

DB_PATH = "data/warehouse/tomato_ads.duckdb"

con = duckdb.connect(DB_PATH)

tests = {
    "Unique order IDs": """
        SELECT COUNT(*) = COUNT(DISTINCT order_id)
        FROM fact_orders
    """,

    "Unique click IDs": """
        SELECT COUNT(*) = COUNT(DISTINCT click_id)
        FROM fact_ad_clicks
    """,

    "Unique campaign IDs": """
        SELECT COUNT(*) = COUNT(DISTINCT campaign_id)
        FROM dim_campaigns
    """,

    "Unique restaurant IDs": """
        SELECT COUNT(*) = COUNT(DISTINCT restaurant_id)
        FROM dim_restaurants
    """,

    "No missing order IDs": """
        SELECT COUNT(*) = 0
        FROM fact_orders
        WHERE order_id IS NULL
    """,

    "No missing click IDs": """
        SELECT COUNT(*) = 0
        FROM fact_ad_clicks
        WHERE click_id IS NULL
    """,

    "All orders match restaurants": """
        SELECT COUNT(*) = 0
        FROM fact_orders f
        LEFT JOIN dim_restaurants d
          ON f.restaurant_id = d.restaurant_id
        WHERE d.restaurant_id IS NULL
    """,

    "All clicks match campaigns": """
        SELECT COUNT(*) = 0
        FROM fact_ad_clicks f
        LEFT JOIN dim_campaigns d
          ON f.campaign_id = d.campaign_id
        WHERE d.campaign_id IS NULL
    """,

    "Unique city-date combinations": """
        SELECT COUNT(*) = COUNT(DISTINCT (city, full_date))
        FROM dim_city_date
    """
}

print("\\n===== STAR SCHEMA QUALITY TESTS =====\\n")

passed = 0

for name, query in tests.items():
    result = con.execute(query).fetchone()[0]

    if result:
        print(f"{name}: PASS")
        passed += 1
    else:
        print(f"{name}: FAIL")

print(f"\\nRESULT: {passed}/{len(tests)} tests passed")

con.close()