
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\n===== CALENDAR DATA QUALITY =====")

print("\n1. Missing values")

print(con.execute("""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(*) - COUNT(date) AS missing_date,
        COUNT(*) - COUNT(city) AS missing_city,
        COUNT(*) - COUNT(rain_mm) AS missing_rain,
        COUNT(*) - COUNT(is_festival) AS missing_festival_flag,
        COUNT(*) - COUNT(festival_name) AS missing_festival_name
    FROM raw_calendar
""").fetchdf().to_string(index=False))

print("\n2. Duplicate city-date records")

print(con.execute("""
    SELECT city, date, COUNT(*) AS record_count
    FROM raw_calendar
    GROUP BY city, date
    HAVING COUNT(*) > 1
    ORDER BY record_count DESC
""").fetchdf().to_string(index=False))

print("\n3. Invalid rainfall values")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (WHERE rain_mm < 0) AS negative_rainfall,
        MIN(rain_mm) AS minimum_rainfall,
        MAX(rain_mm) AS maximum_rainfall
    FROM raw_calendar
""").fetchdf().to_string(index=False))

print("\n4. Festival consistency")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (
            WHERE is_festival = TRUE AND festival_name IS NULL
        ) AS festival_without_name,
        COUNT(*) FILTER (
            WHERE is_festival = FALSE AND festival_name IS NOT NULL
        ) AS name_without_festival
    FROM raw_calendar
""").fetchdf().to_string(index=False))

print("\n5. Date and city coverage")

print(con.execute("""
    SELECT
        MIN(date) AS first_date,
        MAX(date) AS last_date,
        COUNT(DISTINCT city) AS cities,
        COUNT(DISTINCT date) AS distinct_dates
    FROM raw_calendar
""").fetchdf().to_string(index=False))

con.close()

print("\nCalendar quality investigation completed!")
