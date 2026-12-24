-- FACT ORDERS
-- Grain: One row per order attempt.
-- Source: clean_orders

CREATE OR REPLACE TABLE fact_orders AS

SELECT
    order_ts,
    order_id,
    restaurant_id,
    CAST(order_ts AS DATE) AS order_date,
    city,
    customer_id,
    platform,
    app_version,
    payment_method,
    status,

    items_value_inr,
    delivery_fee_inr,
    discount_inr,

    -- Revenue from successfully delivered orders only
    CASE
        WHEN status = 'delivered'
        THEN items_value_inr
        ELSE 0
    END AS delivered_gmv_inr,

    -- 1 = delivered, 0 = not delivered
    CASE
        WHEN status = 'delivered' THEN 1
        ELSE 0
    END AS delivered_order_flag

FROM clean_orders;