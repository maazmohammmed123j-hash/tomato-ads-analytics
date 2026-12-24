
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB))

con.execute("""
CREATE OR REPLACE TABLE clean_sessions AS
SELECT
    *,
    CASE
        WHEN sessions > 0 THEN TRUE
        ELSE FALSE
    END AS is_valid_session_record
FROM raw_sessions
""")

result = con.execute("""
SELECT
    COUNT(*) AS total_records,
    COUNT(*) FILTER (
        WHERE is_valid_session_record = TRUE
    ) AS valid_records,
    COUNT(*) FILTER (
        WHERE is_valid_session_record = FALSE
    ) AS invalid_records,
    COUNT(DISTINCT city) AS cities,
    MIN(CAST(date AS DATE)) AS first_date,
    MAX(CAST(date AS DATE)) AS last_date
FROM clean_sessions
""").fetchdf()

print("\n===== CLEAN SESSIONS =====")
print(result.to_string(index=False))

con.close()

print("\nClean sessions table created successfully!")
