
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== SESSIONS DATA QUALITY =====")

print("\n1. Total rows and missing values")

print(con.execute("""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) - COUNT(city) AS missing_city,
        COUNT(*) - COUNT(date) AS missing_date,
        COUNT(*) - COUNT(platform) AS missing_platform,
        COUNT(*) - COUNT(app_version) AS missing_app_version,
        COUNT(*) - COUNT(sessions) AS missing_sessions
    FROM raw_sessions
""").fetchdf().to_string(index=False))

print("\n2. Duplicate session records")

print(con.execute("""
    SELECT
        city,
        date,
        platform,
        app_version,
        COUNT(*) AS record_count
    FROM raw_sessions
    GROUP BY city, date, platform, app_version
    HAVING COUNT(*) > 1
    ORDER BY record_count DESC
    LIMIT 20
""").fetchdf().to_string(index=False))

print("\n3. Invalid session counts")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE sessions < 0) AS negative_sessions,
        COUNT(*) FILTER (WHERE sessions = 0) AS zero_sessions,
        MIN(sessions) AS minimum_sessions,
        MAX(sessions) AS maximum_sessions
    FROM raw_sessions
""").fetchdf().to_string(index=False))

print("\n4. Session date range")

print(con.execute("""
    SELECT
        MIN(date) AS first_date,
        MAX(date) AS last_date,
        COUNT(DISTINCT city) AS cities,
        COUNT(DISTINCT platform) AS platforms
    FROM raw_sessions
""").fetchdf().to_string(index=False))

con.close()

print("\nSessions quality investigation completed!")
