-- DIMENSION RESTAURANTS
-- Grain: One row per restaurant.
-- Source: clean_restaurants

CREATE OR REPLACE TABLE dim_restaurants AS

SELECT
    restaurant_id,
    name AS restaurant_name,
    city,
    cuisine,
    rating,
    avg_item_price,
    onboarded_at,
    is_valid_restaurant_record

FROM clean_restaurants;