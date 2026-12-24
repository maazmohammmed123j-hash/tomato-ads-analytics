-- DIMENSION CAMPAIGNS
-- Grain: One row per advertising campaign.
-- Source: clean_campaigns

CREATE OR REPLACE TABLE dim_campaigns AS

SELECT
    campaign_id,
    restaurant_id,
    start_date,
    end_date,
    cpc_bid_inr,
    daily_budget_inr,
    objective,
    city,
    is_currently_active

FROM clean_campaigns;