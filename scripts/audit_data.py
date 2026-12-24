"""Stage 1: inspect source CSVs without modifying them."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"

EXPECTED = {
    "orders.csv": ["order_id", "restaurant_id", "customer_id", "city", "order_ts",
                   "platform", "app_version", "payment_method", "items_value_inr",
                   "delivery_fee_inr", "discount_inr", "status"],
    "ad_clicks.csv": ["click_id", "restaurant_id", "customer_id", "click_ts",
                      "campaign_id", "cost_inr", "platform"],
    "ad_impressions.csv": ["campaign_id", "date", "impressions", "viewable_impressions"],
    "calendar.csv": ["date", "city", "rain_mm", "is_festival", "festival_name"],
    "campaigns.csv": ["campaign_id", "restaurant_id", "start_date", "end_date",
                      "cpc_bid_inr", "daily_budget_inr", "objective"],
    "restaurants.csv": ["restaurant_id", "name", "city", "cuisine", "rating",
                        "avg_item_price", "onboarded_at"],
    "sessions.csv": ["city", "date", "platform", "app_version", "sessions"],
}

def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    report = {"files": {}, "errors": []}

    for filename, expected_cols in EXPECTED.items():
        path = RAW / filename
        if not path.exists():
            report["errors"].append(f"Missing file: {filename}")
            continue

        header = pd.read_csv(path, nrows=0).columns.tolist()
        missing_cols = sorted(set(expected_cols) - set(header))
        extra_cols = sorted(set(header) - set(expected_cols))

        rows = 0
        nulls = {c: 0 for c in header}
        duplicate_ids = {}
        id_col = {
            "orders.csv": "order_id",
            "ad_clicks.csv": "click_id",
            "campaigns.csv": "campaign_id",
            "restaurants.csv": "restaurant_id",
        }.get(filename)

        seen_ids = set()
        duplicate_count = 0
        for chunk in pd.read_csv(path, chunksize=100_000):
            rows += len(chunk)
            for col in header:
                nulls[col] += int(chunk[col].isna().sum())
            if id_col:
                ids = chunk[id_col].dropna().astype(str)
                duplicate_count += int(ids.duplicated().sum())
                # Cross-chunk duplicate detection
                for value in ids:
                    if value in seen_ids:
                        duplicate_count += 1
                    else:
                        seen_ids.add(value)

        if id_col:
            duplicate_ids[id_col] = duplicate_count

        report["files"][filename] = {
            "rows": rows,
            "columns": header,
            "missing_expected_columns": missing_cols,
            "unexpected_columns": extra_cols,
            "null_counts": nulls,
            "duplicate_id_counts": duplicate_ids,
        }

    out = REPORTS / "data_audit.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"\\nAudit saved to: {out}")

    if report["errors"]:
        raise SystemExit("Audit found missing source files. Fix the folder before continuing.")

if __name__ == "__main__":
    main()
