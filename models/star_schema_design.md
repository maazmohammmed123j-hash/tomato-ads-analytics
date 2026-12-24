
# Tomato Ads — Star Schema Design

## 1. Fact Tables

### fact_orders
Grain: One row per order attempt.

Source: clean_orders

Measures:
- items_value_inr
- delivery_fee_inr
- discount_inr

Dimensions:
- restaurant
- date
- city

### fact_ad_clicks
Grain: One row per ad click.

Source: clean_ad_clicks

Measures:
- cost_inr
- click_count (1 per row)

Dimensions:
- campaign
- restaurant
- date
- city

### fact_ad_impressions
Grain: One row per campaign per date.

Source: clean_ad_impressions

Measures:
- impressions
- viewable_impressions

Dimensions:
- campaign
- restaurant
- date
- city

### fact_sessions
Grain: One row per city, date, platform and app version.

Source: clean_sessions

Measures:
- sessions

Dimensions:
- date
- city
- platform
- app_version

## 2. Dimension Tables

### dim_restaurants
Source: clean_restaurants

Attributes:
- restaurant_id
- city
- cuisine
- rating
- avg_item_price

### dim_campaigns
Source: clean_campaigns

Attributes:
- campaign_id
- restaurant_id
- objective
- start_date
- end_date
- cpc_bid_inr
- daily_budget_inr

### dim_date
Attributes:
- date
- year
- quarter
- month
- week
- day
- day_name

### dim_city
Attributes:
- city

## 3. Modelling Principles

1. Each fact table maintains its original grain.
2. Use primary keys and appropriate foreign keys.
3. Never join raw fact tables without aggregation.
4. Preserve source records and cleaning flags.
5. Use delivered orders for delivered-order GMV.
6. Exclude out-of-campaign-date clicks and impressions from valid campaign-period metrics.
7. Keep raw and clean tables unchanged.
8. Document all metric definitions.

## 4. Database

DuckDB:
data/warehouse/tomato_ads.duckdb
