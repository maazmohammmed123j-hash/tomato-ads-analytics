-- DIMENSION CITY DATE
-- Grain: One row per city per calendar date.

CREATE OR REPLACE TABLE dim_city_date AS
SELECT
    city,
    date AS full_date,
    rain_mm,
    is_festival,
    festival_name
FROM clean_calendar
ORDER BY city, full_date;
