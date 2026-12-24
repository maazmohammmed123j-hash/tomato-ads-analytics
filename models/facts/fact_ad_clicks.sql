-- FACT AD CLICKS
-- Grain: One row per ad click.
-- Source: clean_ad_clicks

CREATE OR REPLACE TABLE fact_ad_clicks AS

SELECT
    click_id,
    campaign_id,
    restaurant_id,
    customer_id,

    CAST(click_ts AS DATE) AS click_date,
    click_ts,

    city,
    platform,

    cost_inr AS ad_spend_inr,

    is_within_campaign_dates

FROM clean_ad_clicks;