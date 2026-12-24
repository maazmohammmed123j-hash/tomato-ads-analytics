# Tomato Ads — Data Quality Decisions

## 1. Raw Data Preservation
All original CSV data is loaded into DuckDB raw tables. Raw tables will not be modified during cleaning.

## 2. Duplicate Orders
Investigation identified:
- 813,135 total order rows.
- 811,935 distinct order IDs.
- 1,200 order IDs appearing more than once.
- 1,195 exact duplicate groups.
- 5 conflicting duplicate groups.

## 3. Exact Duplicates
When all order fields are identical for a repeated order ID, retain one copy in the cleaned orders table.

## 4. Conflicting Duplicates
Five conflicting groups were investigated:
- Two differed only in city spelling: Bangalore and Bengaluru.
- Three differed only because one copy had a missing customer ID.

Decisions:
- Standardize Bangalore to Bengaluru in the cleaned data.
- Where otherwise identical records have one null and one non-null customer ID, retain the non-null ID.
- Retain one row per order ID.
- Document these rules and preserve the raw records.

## 5. Missing Customer IDs
Missing customer IDs are not automatically replaced with invented values. Only the three investigated duplicate groups use the matching non-null ID from the duplicate copy.

Other missing customer IDs remain null.

## 6. Auditability
All cleaning transformations must be reproducible through SQL or Python. Raw records remain available for comparison and auditing.

## 3. City Name Standardization

The raw orders table contains inconsistent city names.

The following mappings are applied in clean_orders:

| Raw city name | Standard city name |
|---|---|
| Bangalore | Bengaluru |
| Bombay | Mumbai |
| Calcutta | Kolkata |
| New Delhi | Delhi |

These mappings are supported by matching restaurant, calendar,
and session city names.

Raw data remains unchanged.

## 4. Sessions Data Quality

- Total records: 4,920
- Missing values: 0
- Duplicate records: 0
- Negative sessions: 0
- Zero sessions: 0

Decision: Retain all session records without modification.

## 5. Calendar Data Quality

- Total records: 1,638
- Missing dates and cities: 0
- Duplicate city-date records: 0
- Negative rainfall: 0
- Festival flag/name inconsistencies: 0

Missing festival names are expected on non-festival days.

Decision: Retain all calendar records without modification.

## 6. Restaurant Data Quality

- Total restaurants: 1,080
- Duplicate restaurant IDs: 0
- Missing values: 0
- Invalid ratings: 0
- Invalid average item prices: 0
- 120 restaurants in each of 9 cities.

Decision: Retain all restaurant records without modification.

## 7. Campaign Date Validation

- Total ad clicks: 804,876
- Clicks before campaign start: 368
- Clicks after campaign end: 0
- Total impression records: 30,821
- Impression records before campaign start: 271
- Impression records after campaign end: 0

Decision:
- Preserve all original click and impression records.
- Flag records outside campaign active dates in clean tables.
- Exclude flagged records from campaign-attributed performance
  metrics unless further investigation establishes a valid explanation.
- For impressions, flag the full campaign-date record.
- Do not modify raw records.
