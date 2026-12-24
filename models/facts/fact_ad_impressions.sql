-- FACT AD IMPRESSIONS
-- Grain: One campaign per date.
-- Source: clean_ad_impressions

CREATE OR REPLACE TABLE fact_ad_impressions AS

SELECT
    campaign_id,
    restaurant_id,
    CAST(date AS DATE) AS impression_date,
    city,

    impressions,
    viewable_impressions,

    is_within_campaign_dates

FROM clean_ad_impressions;