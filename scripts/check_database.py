
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "data" / "warehouse" / "tomato_ads.duckdb"

con = duckdb.connect(str(DB), read_only=True)

print("\nDATABASE VERIFICATION")
print("=====================")

tables = con.execute("SHOW TABLES").fetchall()

for table in tables:
    name = table[0]

    count = con.execute(
        f"SELECT COUNT(*) FROM {name}"
    ).fetchone()[0]

    print(f"{name}: {count:,} rows")

con.close()

print("\nVerification completed successfully!")
