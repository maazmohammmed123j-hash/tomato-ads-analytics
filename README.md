# Tomato Ads Analytics

Analytics project for the Tomato Ads business case.

## Stage 1 — local setup and data audit

1. Create and activate a Python virtual environment.
2. Install dependencies from `requirements.txt`.
3. Extract the supplied dataset ZIP into `data/raw/`.
4. Run `python scripts/audit_data.py`.

The audit writes a JSON report to `reports/data_audit.json`. Do not edit the raw CSV files.

## Dataset files expected in `data/raw/`

- orders.csv
- ad_clicks.csv
- ad_impressions.csv
- calendar.csv
- campaigns.csv
- restaurants.csv
- sessions.csv
- README.md
- metric_spec.md
- questions.md

## Important

Raw data is excluded from Git by `.gitignore`. Commit code, documentation, tests, and safe aggregate outputs only. Verify the data owner's sharing rules before publishing any data.
