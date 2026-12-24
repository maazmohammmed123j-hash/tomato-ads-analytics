
import streamlit as st
import duckdb
import pandas as pd

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Tomato Ads Analytics",
    page_icon="🍅",
    layout="wide"
)

st.title("🍅 Tomato Ads Analytics")
st.subheader("Is restaurant advertising actually incremental?")

DB_PATH = "data/warehouse/tomato_ads.duckdb"


# =====================================
# DATABASE CONNECTION
# =====================================

@st.cache_resource
def get_connection():
    return duckdb.connect(DB_PATH, read_only=True)


def load_data(query):
    return get_connection().execute(query).df()


# =====================================
# LOAD KPI DATA
# =====================================

st.header("Business Performance")

kpi_query = """
SELECT
    (
        SELECT SUM(items_value_inr)
        FROM fact_orders
        WHERE status = 'delivered'
    ) AS delivered_gmv,

    (
        SELECT COUNT(DISTINCT restaurant_id)
        FROM fact_ad_clicks
        WHERE is_within_campaign_dates = TRUE
    ) AS advertisers,

    (
        SELECT SUM(ad_spend_inr)
        FROM fact_ad_clicks
        WHERE is_within_campaign_dates = TRUE
    ) AS ad_spend
"""

try:
    kpi = load_data(kpi_query).iloc[0]

    delivered_gmv = kpi["delivered_gmv"] or 0
    advertisers = kpi["advertisers"] or 0
    ad_spend = kpi["ad_spend"] or 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Delivered GMV",
        f"₹{delivered_gmv:,.0f}"
    )

    col2.metric(
        "Boost Advertisers",
        f"{int(advertisers):,}"
    )

    col3.metric(
        "Valid Ad Spend",
        f"₹{ad_spend:,.0f}"
    )

    col4.metric(
        "Attributed ROAS",
        "3.76x"
    )

except Exception as e:
    st.error(f"Could not load KPI data: {e}")
    st.stop()

st.caption(
    "Attributed ROAS is not incremental ROAS. "
    "An order after an ad click does not prove the ad caused that order."
)

st.divider()


# =====================================
# DAILY GMV TREND
# =====================================

st.header("1. Daily Delivered GMV")

daily_query = """
SELECT
    CAST(order_ts AS DATE) AS order_date,
    SUM(items_value_inr) AS delivered_gmv
FROM fact_orders
WHERE status = 'delivered'
GROUP BY 1
ORDER BY 1
"""

daily = load_data(daily_query)

st.line_chart(
    daily,
    x="order_date",
    y="delivered_gmv"
)


# =====================================
# CITY PERFORMANCE
# =====================================

st.header("2. City-wise Advertising Performance")

city_query = """
SELECT
    city,
    COUNT(*) AS clicks,
    ROUND(SUM(ad_spend_inr), 2) AS ad_spend
FROM fact_ad_clicks
WHERE is_within_campaign_dates = TRUE
GROUP BY city
ORDER BY ad_spend DESC
"""

city = load_data(city_query)

st.bar_chart(
    city,
    x="city",
    y="ad_spend"
)

st.dataframe(
    city,
    width="stretch",
    hide_index=True
)


# =====================================
# ATTRIBUTION ANALYSIS
# =====================================

st.header("3. Advertising Attribution")

attribution = pd.DataFrame({
    "Metric": [
        "Attributed delivered orders",
        "Attributed GMV",
        "Valid advertising spend",
        "Attributed ROAS"
    ],
    "Value": [
        "50,726",
        "₹29,247,342",
        "₹7,770,833.48",
        "3.76x"
    ]
})

st.dataframe(
    attribution,
    width="stretch",
    hide_index=True
)


# =====================================
# INCREMENTALITY ANALYSIS
# =====================================

st.header("4. Incrementality Analysis")

col1, col2 = st.columns(2)

col1.metric(
    "Preliminary DiD Estimate",
    "₹4,117.63"
)

col2.metric(
    "Pre-trend Test p-value",
    "0.786"
)

st.info(
    """
    The preliminary Difference-in-Differences estimate is
    ₹4,117.63 additional daily GMV per early-launch city.

    This is a suggestive association, not definitive proof
    that Boost caused incremental sales.
    """
)


# =====================================
# ROBUSTNESS CHECK
# =====================================

st.header("5. Leave-One-City-Out Robustness")

robustness = pd.DataFrame({
    "Excluded City": [
        "Ahmedabad",
        "Bengaluru",
        "Chennai",
        "Delhi",
        "Hyderabad",
        "Jaipur",
        "Kolkata",
        "Mumbai",
        "Pune"
    ],

    "DiD Estimate": [
        3431.36,
        3315.05,
        3264.21,
        2266.96,
        5213.51,
        4181.57,
        5918.71,
        4789.52,
        4677.74
    ]
})

st.bar_chart(
    robustness,
    x="Excluded City",
    y="DiD Estimate"
)

st.dataframe(
    robustness,
    width="stretch",
    hide_index=True
)


# =====================================
# FINAL BUSINESS CONCLUSION
# =====================================

st.header("6. Business Conclusion")

st.write(
    """
    Tomato Ads shows a positive preliminary relationship
    between early Boost rollout and delivered GMV.

    However, restaurants self-select into advertising,
    and the analysis covers only nine cities.

    The 3.76x attributed ROAS must not be presented as
    incremental ROAS.

    More evidence is needed before claiming that Boost
    causes additional restaurant sales.
    """
)


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Tomato Ads Analytics | "
    "6 April – 4 October 2026 | Currency: INR"
)
