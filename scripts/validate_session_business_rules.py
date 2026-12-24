
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

checks = {
    "Missing city": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE city IS NULL
    """,
    "Missing session dates": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE date IS NULL
    """,
    "Missing platforms": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE platform IS NULL
    """,
    "Missing app versions": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE app_version IS NULL
    """,
    "Missing session counts": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE sessions IS NULL
    """,
    "Non-positive sessions": """
        SELECT COUNT(*) FROM clean_sessions
        WHERE sessions <= 0
    """,
    "Duplicate session grain": """
        SELECT COUNT(*) FROM (
            SELECT city, date, platform, app_version
            FROM clean_sessions
            GROUP BY city, date, platform, app_version
            HAVING COUNT(*) > 1
        )
    """
}

print("\n===== SESSION BUSINESS RULE TESTS =====")

for name, query in checks.items():
    result = con.execute(query).fetchone()[0]
    status = "PASS" if result == 0 else "CHECK"
    print(f"{name:32} {result:>8}  {status}")

print("\n===== SESSION SUMMARY =====")

print(con.execute("""
    SELECT
        COUNT(*) AS records,
        SUM(sessions) AS total_sessions,
        COUNT(DISTINCT city) AS cities,
        COUNT(DISTINCT platform) AS platforms
    FROM clean_sessions
""").fetchdf().to_string(index=False))

con.close()

print("\nSession business-rule validation completed!")
