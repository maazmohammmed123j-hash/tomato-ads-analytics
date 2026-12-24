-- FACT SESSIONS
-- Grain: One city, date, platform and app version.
-- Source: clean_sessions

CREATE OR REPLACE TABLE fact_sessions AS

SELECT
    city,
    CAST(date AS DATE) AS session_date,
    platform,
    app_version,
    sessions,
    is_valid_session_record

FROM clean_sessions;