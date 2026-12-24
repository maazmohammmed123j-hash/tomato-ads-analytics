
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_calendar AS
SELECT
    *,
    CASE
        WHEN rain_mm >= 0
         AND (
             (is_festival = TRUE AND festival_name IS NOT NULL)
             OR
             (is_festival = FALSE AND festival_name IS NULL)
         )
        THEN TRUE
        ELSE FALSE
    END AS is_valid_calendar_record
FROM raw_calendar
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_records,
    COUNT(*) FILTER (
        WHERE is_valid_calendar_record = TRUE
    ) AS valid_records,
    COUNT(*) FILTER (
        WHERE is_valid_calendar_record = FALSE
    ) AS invalid_records,
    COUNT(DISTINCT city) AS cities,
    MIN(CAST(date AS DATE)) AS first_date,
    MAX(CAST(date AS DATE)) AS last_date
FROM clean_calendar
""").fetchdf()

print("\n===== CLEAN CALENDAR =====")
print(result.to_string(index=False))

con.close()

print("\nClean calendar table created successfully!")
