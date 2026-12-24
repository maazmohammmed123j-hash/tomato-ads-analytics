
# Tomato Ads — Data Quality Report

## 1. Project Overview

This report documents the source data investigation, cleaning decisions, and validation results for the Tomato Ads analytics project.

Dataset period: 6 April 2026 – 4 October 2026

Coverage:
- 9 cities
- 7 source datasets
- 1,080 restaurants
- 411 advertising campaigns

Database: DuckDB

## 2. Raw Data Volume

| Source Table | Raw Records |
|---|---:|
| Orders | 813,135 |
| Ad Clicks | 804,876 |
| Ad Impressions | 30,821 |
| Campaigns | 411 |
| Restaurants | 1,080 |
| Sessions | 4,920 |
| Calendar | 1,638 |

## 3. Data Cleaning Decisions

### Orders
- Identified 1,200 duplicated order IDs.
- 1,195 were exact duplicates.
- 5 contained conflicting information.
- Resolved duplicates using documented rules.
- Preferred non-null customer IDs where duplicate records conflicted.
- Standardized city names.
- Final clean order records: 811,935.

### City Standardization

| Original Name | Standardized Name |
|---|---|
| Bangalore | Bengaluru |
| Bombay | Mumbai |
| Calcutta | Kolkata |
| New Delhi | Delhi |

### Ad Clicks
- Preserved all 804,876 click records.
- Identified 368 clicks outside campaign dates.
- Added campaign-date validity flag.
- Exclude invalid-period clicks from campaign-attributed performance calculations.

### Ad Impressions
- Preserved all 30,821 records.
- Identified 271 campaign-date records outside campaign dates.
- Added campaign-date validity flag.
- Exclude invalid-period records from valid campaign-period performance calculations.

### Campaigns
- 411 unique campaigns.
- All campaign IDs and restaurant relationships validated.
- Campaign date ranges are valid.
- CPC bids and daily budgets passed validation.

### Restaurants
- 1,080 unique restaurants.
- All 9 cities represented.
- Ratings range from 3.0 to 4.9.
- Average item prices range from ₹144 to ₹539.

### Sessions
- 4,920 records.
- 9 cities and 3 platforms.
- No duplicate city-date-platform-app-version combinations.

### Calendar
- 1,638 records.
- 9 cities and 182 dates.
- Rainfall ranges from 0 to 92.7 mm.
- 20 festival records.
- Missing festival names on non-festival days are expected.

## 4. Business Rule Validation

| Dataset | Checks Passed | Exceptions |
|---|---:|---:|
| Orders | 6 | 0 |
| Ad Clicks | 6 | 368 date exceptions |
| Ad Impressions | 5 | 271 date exceptions |
| Campaigns | 7 | 0 |
| Sessions | 7 | 0 |
| Calendar | 6 | 0 |
| Restaurants | 8 | 0 |

All tested business rules passed except the documented campaign-date exceptions in clicks and impressions.

## 5. Final Clean Table Counts

| Clean Table | Records |
|---|---:|
| clean_orders | 811,935 |
| clean_ad_clicks | 804,876 |
| clean_ad_impressions | 30,821 |
| clean_campaigns | 411 |
| clean_restaurants | 1,080 |
| clean_sessions | 4,920 |
| clean_calendar | 1,638 |

## 6. Relationship Validation

The following relationship checks returned zero errors:

- Orders without restaurants.
- Clicks without campaigns.
- Clicks without restaurants.
- Click campaign-restaurant mismatches.
- Impressions without campaigns.
- Campaigns without restaurants.

Key uniqueness and missing-ID checks also passed.

## 7. Important Analytical Decisions

- Preserve raw source tables.
- Use clean tables for analytical modelling.
- Use delivered orders for delivered-order GMV.
- Keep cancelled and payment-failed orders for operational analysis.
- Exclude out-of-campaign-date clicks and impressions from valid campaign-period metrics.
- Retain missing customer IDs rather than inventing customer identities.
- Use standardized city names consistently.

## 8. Conclusion

The seven source datasets have been investigated, cleaned, and validated using DuckDB.

The clean tables are ready for analytical modelling, subject to the documented campaign-date exceptions and metric-definition decisions.

Next project stage: Build the analytical star schema and fact/dimension models.
