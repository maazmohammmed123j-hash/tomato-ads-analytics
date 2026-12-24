-- DIMENSION DATE
-- Grain: One row per calendar date.
-- Source: clean_calendar

CREATE OR REPLACE TABLE dim_date AS

SELECT DISTINCT
    date AS full_date,
    EXTRACT(YEAR FROM date) AS year,
    EXTRACT(MONTH FROM date) AS month,
    MONTHNAME(date) AS month_name,
    EXTRACT(QUARTER FROM date) AS quarter,
    EXTRACT(WEEK FROM date) AS week_number,
    EXTRACT(DOW FROM date) AS day_of_week,
    DAYNAME(date) AS day_name,
    CASE
        WHEN EXTRACT(DOW FROM date) IN (0, 6)
        THEN TRUE
        ELSE FALSE
    END AS is_weekend

FROM clean_calendar
ORDER BY full_date;