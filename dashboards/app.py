
import streamlit as st
import pandas as pd
from pathlib import Path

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

st.caption(
    "Analysis period: 6 April – 4 October 2026 | "
    "9 Indian cities | Currency: INR"
)

# =====================================
# LOAD CSV DATA
# =====================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "dashboard"


@st.cache_data
def load_csv(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")

    return pd.read_csv(path)


try:
    kpi = load_csv("business_kpis.csv").iloc[0]
    daily = load_csv("daily_gmv.csv")
    city = load_csv("city_performance.csv")

    daily["order_date"] = pd.to_datetime(daily["order_date"])

except Exception as e:
    st.error(f"Could not load dashboard data: {e}")
    st.stop()

# =====================================
# BUSINESS PERFORMANCE
# =====================================

st.header("Business Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Delivered GMV",
    f"₹{kpi['delivered_gmv']:,.0f}"
)

col2.metric(
    "Boost Advertisers",
    f"{int(kpi['advertisers']):,}"
)

col3.metric(
    "Valid Ad Spend",
    f"₹{kpi['ad_spend']:,.0f}"
)

col4.metric(
    "Attributed ROAS",
    "3.76x"
)

st.caption(
    "Attributed ROAS is not incremental ROAS. "
    "An order after an ad click does not prove the ad caused that order."
)

st.divider()

# =====================================
# DAILY GMV TREND
# =====================================

st.header("1. Daily Delivered GMV")

st.line_chart(
    daily,
    x="order_date",
    y="delivered_gmv"
)

# =====================================
# CITY PERFORMANCE
# =====================================

st.header("2. City-wise Advertising Performance")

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

st.info(
    "Attributed GMV is sales associated with eligible ad clicks. "
    "It should not be interpreted as additional sales caused by advertising."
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
# BUSINESS CONCLUSION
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
# METHODOLOGY AND LIMITATIONS
# =====================================

st.header("7. Methodology and Limitations")

st.write(
    """
    - Analysis period: 6 April – 4 October 2026.
    - Coverage: 9 Indian cities.
    - Delivered GMV includes delivered orders.
    - Advertising spend includes valid campaign-period clicks.
    - Attributed ROAS uses eligible last-click attribution.
    - Difference-in-Differences compares early-launch cities
      with later-launch cities.
    - Restaurants self-select into advertising.
    - Only nine city clusters are available.
    - Results should be interpreted cautiously.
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
