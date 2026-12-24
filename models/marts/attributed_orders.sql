

-- Last-click attribution
-- One delivered order gets its latest eligible ad click.
-- Same customer + same restaurant.
-- Click must happen before the exact order timestamp.
-- Attribution window: 7 days.

CREATE OR REPLACE TABLE attributed_orders AS

WITH eligible_clicks AS (
    SELECT
        o.order_id,
        o.customer_id,
        o.restaurant_id,
        o.order_ts,
        o.order_date,
        o.delivered_gmv_inr,
        c.click_id,
        c.click_ts,
        c.ad_spend_inr,

        ROW_NUMBER() OVER (
            PARTITION BY o.order_id
            ORDER BY c.click_ts DESC, c.click_id DESC
        ) AS click_rank

    FROM fact_orders o

    JOIN fact_ad_clicks c
        ON o.customer_id = c.customer_id
        AND o.restaurant_id = c.restaurant_id
        AND c.click_ts <= o.order_ts
        AND c.click_ts >= o.order_ts - INTERVAL '7 days'

    WHERE
        o.status = 'delivered'
        AND o.customer_id IS NOT NULL
        AND c.customer_id IS NOT NULL
        AND c.is_within_campaign_dates = TRUE
)

SELECT
    order_id,
    customer_id,
    restaurant_id,
    order_ts,
    order_date,
    delivered_gmv_inr,
    click_id AS attributed_click_id,
    click_ts AS attributed_click_ts,
    ad_spend_inr AS attributed_click_spend_inr

FROM eligible_clicks
WHERE click_rank = 1;
