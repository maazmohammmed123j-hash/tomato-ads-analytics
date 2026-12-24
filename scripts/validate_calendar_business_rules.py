
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing city": """
        SELECT COUNT(*) FROM clean_calendar
        WHERE city IS NULL
    """,
    "Missing dates": """
        SELECT COUNT(*) FROM clean_calendar
        WHERE date IS NULL
    """,
    "Missing rainfall values": """
        SELECT COUNT(*) FROM clean_calendar
        WHERE rain_mm IS NULL
    """,
    "Negative rainfall": """
        SELECT COUNT(*) FROM clean_calendar
        WHERE rain_mm < 0
    """,
    "Missing festival flags": """
        SELECT COUNT(*) FROM clean_calendar
        WHERE is_festival IS NULL
    """,
    "Duplicate city-date grain": """
        SELECT COUNT(*) FROM (
            SELECT city, date
            FROM clean_calendar
            GROUP BY city, date
            HAVING COUNT(*) > 1
        )
    """
}

print("\n===== CALENDAR BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:32} {result:>8}  {status}")

print("\n===== CALENDAR SUMMARY =====")

print(con.execute("""
    SELECT
        COUNT(*) AS records,
        COUNT(DISTINCT city) AS cities,
        COUNT(DISTINCT date) AS dates,
        MIN(rain_mm) AS minimum_rain_mm,
        MAX(rain_mm) AS maximum_rain_mm,
        SUM(CASE WHEN is_festival THEN 1 ELSE 0 END)
            AS festival_records
    FROM clean_calendar
""").fetchdf().to_string(index=False))

con.close()

print("\nCalendar business-rule validation completed!")
