-- ============================================================
-- TOMATO ADS - STAGE 5: BUSINESS ANALYSIS
-- 15 Business Questions
-- Database: DuckDB
-- ============================================================


-- ============================================================
-- Q1: Total delivered GMV over six months
-- ============================================================

SELECT
    ROUND(SUM(delivered_gmv_inr), 2) AS total_delivered_gmv_inr
FROM fact_orders
WHERE status = 'delivered';


-- ============================================================
-- Q2: Restaurants that ran Boost at least once
-- ============================================================

SELECT
    COUNT(DISTINCT restaurant_id) AS restaurants_with_boost
FROM dim_campaigns;


-- ============================================================
-- Q3: Overall Boost Click-Through Rate (CTR)
-- CTR = Valid clicks / Valid impressions * 100
-- ============================================================

WITH click_totals AS (
    SELECT COUNT(*) AS total_valid_clicks
    FROM fact_ad_clicks
    WHERE is_within_campaign_dates = TRUE
),
impression_totals AS (
    SELECT SUM(impressions) AS total_valid_impressions
    FROM fact_ad_impressions
    WHERE is_within_campaign_dates = TRUE
)
SELECT
    c.total_valid_clicks,
    i.total_valid_impressions,
    ROUND(
        c.total_valid_clicks * 100.0
        / NULLIF(i.total_valid_impressions, 0),
        2
    ) AS overall_ctr_percentage
FROM click_totals c
CROSS JOIN impression_totals i;


-- ============================================================
-- Q4: Percentage of valid Boost clicks that led to a
-- delivered order within 7 days
-- A click is counted once if it has at least one matching order.
-- ============================================================

WITH converted_clicks AS (
    SELECT DISTINCT
        c.click_id
    FROM fact_ad_clicks c
    JOIN fact_orders o
        ON c.customer_id = o.customer_id
       AND c.restaurant_id = o.restaurant_id
       AND o.order_ts > c.click_ts
       AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
    WHERE c.is_within_campaign_dates = TRUE
      AND c.customer_id IS NOT NULL
      AND o.status = 'delivered'
),
click_totals AS (
    SELECT COUNT(*) AS total_valid_clicks
    FROM fact_ad_clicks
    WHERE is_within_campaign_dates = TRUE
)
SELECT
    t.total_valid_clicks,
    COUNT(DISTINCT c.click_id) AS converted_clicks,
    ROUND(
        COUNT(DISTINCT c.click_id) * 100.0
        / NULLIF(t.total_valid_clicks, 0),
        2
    ) AS click_to_order_percentage
FROM click_totals t
LEFT JOIN converted_clicks c ON TRUE
GROUP BY t.total_valid_clicks;


-- ============================================================
-- Q5: Total valid Boost advertising spend
-- ============================================================

SELECT
    ROUND(SUM(ad_spend_inr), 2) AS total_valid_ad_spend_inr
FROM fact_ad_clicks
WHERE is_within_campaign_dates = TRUE;


-- ============================================================
-- Q6: Preliminary Boost ROAS
-- Uses last eligible click within the 7-day attribution window.
-- ROAS = Attributed delivered GMV / Valid ad spend.
-- This is attributed ROAS, NOT incremental ROAS.
-- ============================================================

WITH candidate_attributions AS (
    SELECT
        o.order_id,
        o.delivered_gmv_inr,
        c.click_id,
        c.click_ts,
        ROW_NUMBER() OVER (
            PARTITION BY o.order_id
            ORDER BY c.click_ts DESC, c.click_id DESC
        ) AS attribution_rank
    FROM fact_orders o
    JOIN fact_ad_clicks c
        ON o.customer_id = c.customer_id
       AND o.restaurant_id = c.restaurant_id
       AND c.click_ts < o.order_ts
       AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
    WHERE o.status = 'delivered'
      AND o.customer_id IS NOT NULL
      AND c.is_within_campaign_dates = TRUE
),
attributed_orders AS (
    SELECT
        order_id,
        delivered_gmv_inr
    FROM candidate_attributions
    WHERE attribution_rank = 1
),
ad_spend AS (
    SELECT SUM(ad_spend_inr) AS total_ad_spend_inr
    FROM fact_ad_clicks
    WHERE is_within_campaign_dates = TRUE
)
SELECT
    ROUND(COALESCE(SUM(a.delivered_gmv_inr), 0), 2)
        AS attributed_gmv_inr,
    ROUND(s.total_ad_spend_inr, 2)
        AS total_ad_spend_inr,
    ROUND(
        COALESCE(SUM(a.delivered_gmv_inr), 0)
        / NULLIF(s.total_ad_spend_inr, 0),
        2
    ) AS attributed_roas
FROM attributed_orders a
CROSS JOIN ad_spend s
GROUP BY s.total_ad_spend_inr;


-- ============================================================
-- Q7: City with the highest Boost CTR
-- ============================================================

WITH clicks AS (
    SELECT
        city,
        COUNT(*) AS total_clicks
    FROM fact_ad_clicks
    WHERE is_within_campaign_dates = TRUE
    GROUP BY city
),
impressions AS (
    SELECT
        city,
        SUM(impressions) AS total_impressions
    FROM fact_ad_impressions
    WHERE is_within_campaign_dates = TRUE
    GROUP BY city
)
SELECT
    c.city,
    c.total_clicks,
    i.total_impressions,
    ROUND(
        c.total_clicks * 100.0
        / NULLIF(i.total_impressions, 0),
        2
    ) AS ctr_percentage
FROM clicks c
JOIN impressions i
    ON c.city = i.city
ORDER BY ctr_percentage DESC
LIMIT 1;


-- ============================================================
-- Q8: Cuisine with the highest click-to-order rate
-- A converted click has at least one delivered order
-- at the same restaurant within 7 days.
-- ============================================================

WITH converted_clicks AS (
    SELECT DISTINCT
        c.click_id,
        c.restaurant_id
    FROM fact_ad_clicks c
    JOIN fact_orders o
        ON c.customer_id = o.customer_id
       AND c.restaurant_id = o.restaurant_id
       AND o.order_ts > c.click_ts
       AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
    WHERE c.is_within_campaign_dates = TRUE
      AND c.customer_id IS NOT NULL
      AND o.status = 'delivered'
),
cuisine_clicks AS (
    SELECT
        r.cuisine,
        COUNT(DISTINCT c.click_id) AS total_clicks
    FROM fact_ad_clicks c
    JOIN dim_restaurants r
        ON c.restaurant_id = r.restaurant_id
    WHERE c.is_within_campaign_dates = TRUE
    GROUP BY r.cuisine
),
cuisine_conversions AS (
    SELECT
        r.cuisine,
        COUNT(DISTINCT cc.click_id) AS converted_clicks
    FROM converted_clicks cc
    JOIN dim_restaurants r
        ON cc.restaurant_id = r.restaurant_id
    GROUP BY r.cuisine
)
SELECT
    c.cuisine,
    c.total_clicks,
    COALESCE(v.converted_clicks, 0) AS converted_clicks,
    ROUND(
        COALESCE(v.converted_clicks, 0) * 100.0
        / NULLIF(c.total_clicks, 0),
        2
    ) AS conversion_percentage
FROM cuisine_clicks c
LEFT JOIN cuisine_conversions v
    ON c.cuisine = v.cuisine
ORDER BY conversion_percentage DESC;


-- ============================================================
-- Q9: Average Order Value before and after Boost
-- Includes restaurants that ran Boost.
-- Descriptive comparison, not a causal estimate.
-- ============================================================

WITH restaurant_launch AS (
    SELECT
        restaurant_id,
        MIN(start_date) AS first_boost_date
    FROM dim_campaigns
    GROUP BY restaurant_id
),
order_groups AS (
    SELECT
        CASE
            WHEN o.order_date >= r.first_boost_date
                THEN 'After Boost'
            ELSE 'Before Boost'
        END AS period,
        o.delivered_gmv_inr
    FROM fact_orders o
    JOIN restaurant_launch r
        ON o.restaurant_id = r.restaurant_id
    WHERE o.status = 'delivered'
)
SELECT
    period,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(delivered_gmv_inr), 2)
        AS average_order_value_inr
FROM order_groups
GROUP BY period
ORDER BY period;


-- ============================================================
-- Q10: Lowest GMV week in Kolkata
-- Compares the lowest-GMV week with the previous available week.
-- ============================================================

WITH weekly_gmv AS (
    SELECT
        DATE_TRUNC('week', order_date)::DATE AS week_start,
        SUM(delivered_gmv_inr) AS weekly_gmv_inr
    FROM fact_orders
    WHERE city = 'Kolkata'
      AND status = 'delivered'
    GROUP BY 1
),
comparison AS (
    SELECT
        week_start,
        weekly_gmv_inr,
        LAG(weekly_gmv_inr) OVER (
            ORDER BY week_start
        ) AS previous_week_gmv
    FROM weekly_gmv
)
SELECT
    week_start,
    ROUND(weekly_gmv_inr, 2) AS weekly_gmv_inr,
    ROUND(previous_week_gmv, 2) AS previous_week_gmv,
    ROUND(
        previous_week_gmv - weekly_gmv_inr,
        2
    ) AS fall_in_gmv_inr,
    ROUND(
        (previous_week_gmv - weekly_gmv_inr) * 100.0
        / NULLIF(previous_week_gmv, 0),
        2
    ) AS fall_percentage
FROM comparison
ORDER BY weekly_gmv_inr ASC
LIMIT 1;


-- ============================================================
-- Q11: Cancelled and payment-failed order percentage
-- ============================================================

SELECT
    COUNT(*) AS total_orders,

    SUM(
        CASE WHEN status = 'cancelled'
        THEN 1 ELSE 0 END
    ) AS cancelled_orders,

    ROUND(
        SUM(
            CASE WHEN status = 'cancelled'
            THEN 1 ELSE 0 END
        ) * 100.0 / NULLIF(COUNT(*), 0),
        2
    ) AS cancelled_percentage,

    SUM(
        CASE WHEN status = 'payment_failed'
        THEN 1 ELSE 0 END
    ) AS payment_failed_orders,

    ROUND(
        SUM(
            CASE WHEN status = 'payment_failed'
            THEN 1 ELSE 0 END
        ) * 100.0 / NULLIF(COUNT(*), 0),
        2
    ) AS payment_failed_percentage

FROM fact_orders;


-- ============================================================
-- Q12: Highest-spending restaurant
-- ============================================================

SELECT
    r.restaurant_id,
    r.restaurant_name,
    r.city,
    ROUND(SUM(c.ad_spend_inr), 2)
        AS total_ad_spend_inr
FROM fact_ad_clicks c
JOIN dim_restaurants r
    ON c.restaurant_id = r.restaurant_id
WHERE c.is_within_campaign_dates = TRUE
GROUP BY
    r.restaurant_id,
    r.restaurant_name,
    r.city
ORDER BY total_ad_spend_inr DESC
LIMIT 1;


-- ============================================================
-- Q13: Share of ad spend from top 10% advertisers
-- Advertisers are restaurants with valid ad clicks.
-- ============================================================

WITH restaurant_spend AS (
    SELECT
        restaurant_id,
        SUM(ad_spend_inr) AS total_spend
    FROM fact_ad_clicks
    WHERE is_within_campaign_dates = TRUE
    GROUP BY restaurant_id
),
ranked_spend AS (
    SELECT
        restaurant_id,
        total_spend,
        ROW_NUMBER() OVER (
            ORDER BY total_spend DESC, restaurant_id
        ) AS spend_rank,
        COUNT(*) OVER () AS advertiser_count
    FROM restaurant_spend
)
SELECT
    MAX(advertiser_count) AS total_advertisers,
    CEIL(MAX(advertiser_count) * 0.10)
        AS top_10_percent_count,
    ROUND(
        SUM(
            CASE
                WHEN spend_rank <= CEIL(advertiser_count * 0.10)
                THEN total_spend
                ELSE 0
            END
        ),
        2
    ) AS top_10_percent_spend_inr,
    ROUND(SUM(total_spend), 2)
        AS total_ad_spend_inr,
    ROUND(
        SUM(
            CASE
                WHEN spend_rank <= CEIL(advertiser_count * 0.10)
                THEN total_spend
                ELSE 0
            END
        ) * 100.0 / NULLIF(SUM(total_spend), 0),
        2
    ) AS top_10_percent_spend_share
FROM ranked_spend;


-- ============================================================
-- Q14: All-India GMV change Week 21 vs Week 20
-- Uses the week numbers in dim_date.
-- ============================================================

WITH weekly_gmv AS (
    SELECT
        d.week_number,
        SUM(o.delivered_gmv_inr) AS weekly_gmv
    FROM fact_orders o
    JOIN dim_date d
        ON o.order_date = d.full_date
    WHERE o.status = 'delivered'
    GROUP BY d.week_number
)
SELECT
    ROUND(
        MAX(CASE WHEN week_number = 21 THEN weekly_gmv END),
        2
    ) AS week_21_gmv_inr,

    ROUND(
        MAX(CASE WHEN week_number = 20 THEN weekly_gmv END),
        2
    ) AS week_20_gmv_inr,

    ROUND(
        MAX(CASE WHEN week_number = 21 THEN weekly_gmv END)
        - MAX(CASE WHEN week_number = 20 THEN weekly_gmv END),
        2
    ) AS gmv_change_inr,

    ROUND(
        (
            MAX(CASE WHEN week_number = 21 THEN weekly_gmv END)
            - MAX(CASE WHEN week_number = 20 THEN weekly_gmv END)
        ) * 100.0
        / NULLIF(
            MAX(CASE WHEN week_number = 20 THEN weekly_gmv END),
            0
        ),
        2
    ) AS gmv_change_percentage
FROM weekly_gmv
WHERE week_number IN (20, 21);


-- ============================================================
-- Q15: Distinct customers who clicked and then ordered
-- Same customer, same restaurant, delivered order within 7 days.
-- ============================================================

WITH attributed_customers AS (
    SELECT DISTINCT
        c.customer_id,
        c.restaurant_id
    FROM fact_ad_clicks c
    JOIN fact_orders o
        ON c.customer_id = o.customer_id
       AND c.restaurant_id = o.restaurant_id
       AND o.order_ts > c.click_ts
       AND o.order_ts <= c.click_ts + INTERVAL 7 DAY
    WHERE c.is_within_campaign_dates = TRUE
      AND o.status = 'delivered'
      AND c.customer_id IS NOT NULL
)
SELECT
    COUNT(DISTINCT customer_id)
        AS distinct_customers_who_clicked_and_ordered
FROM attributed_customers;


-- ============================================================
-- END OF STAGE 5 BUSINESS ANALYSIS
-- ============================================================
