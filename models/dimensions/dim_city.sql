-- DIMENSION CITY
-- Grain: One row per city.
-- Source: clean_restaurants

CREATE OR REPLACE TABLE dim_city AS

SELECT DISTINCT
    city
FROM clean_restaurants
WHERE city IS NOT NULL
ORDER BY city;