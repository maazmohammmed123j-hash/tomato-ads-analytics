
import duckdb
import pandas as pd
import statsmodels.formula.api as smf

DB_PATH = "data/warehouse/tomato_ads.duckdb"

con = duckdb.connect(DB_PATH, read_only=True)

query = """
WITH daily_gmv AS (
    SELECT
        city,
        CAST(order_ts AS DATE) AS full_date,
        SUM(items_value_inr) AS daily_gmv
    FROM fact_orders
    WHERE status = 'delivered'
      AND CAST(order_ts AS DATE)
          BETWEEN DATE '2026-04-06' AND DATE '2026-07-26'
    GROUP BY 1, 2
)
SELECT
    d.city,
    d.full_date,
    COALESCE(g.daily_gmv, 0) AS daily_gmv,
    CASE
        WHEN d.city IN (
            'Bengaluru',
            'Hyderabad',
            'Pune',
            'Chennai'
        ) THEN 1
        ELSE 0
    END AS treatment,
    DATE_DIFF(
        'week',
        DATE '2026-06-01',
        d.full_date
    ) AS event_week
FROM dim_city_date d
LEFT JOIN daily_gmv g
    ON d.city = g.city
   AND d.full_date = g.full_date
WHERE d.full_date
    BETWEEN DATE '2026-04-06' AND DATE '2026-07-26'
ORDER BY d.full_date, d.city
"""

df = con.execute(query).df()
con.close()

# Create safe event-week variable names.
event_variables = {}

for week in range(-8, 8):
    if week == -1:
        continue

    if week < 0:
        variable = f"event_m{abs(week)}"
    else:
        variable = f"event_p{week}"

    event_variables[week] = variable
    df[variable] = (
        (df["event_week"] == week) * df["treatment"]
    ).astype(int)

print("===== DATA CHECK =====")
print("Observations:", len(df))
print("Cities:", df["city"].nunique())
print("Treatment cities:", df.loc[df.treatment == 1, "city"].nunique())
print("Control cities:", df.loc[df.treatment == 0, "city"].nunique())

# Build regression formula.
interaction_terms = " + ".join(event_variables.values())

formula = (
    f"daily_gmv ~ C(city) + C(full_date) + {interaction_terms}"
)

# Fit OLS.
model = smf.ols(formula=formula, data=df).fit()

# Cluster standard errors by city.
cluster_model = model.get_robustcov_results(
    cov_type="cluster",
    groups=df["city"]
)

print("\n===== FORMAL EVENT-STUDY RESULTS =====")
print("Reference week: -1")
print("Fixed effects: City and calendar date")

for week, variable in event_variables.items():
    index = model.model.exog_names.index(variable)

    coefficient = cluster_model.params[index]
    standard_error = cluster_model.bse[index]
    p_value = cluster_model.pvalues[index]

    print(
        f"Week {week:>2}: "
        f"₹{coefficient:,.2f} | "
        f"Cluster SE: ₹{standard_error:,.2f} | "
        f"p-value: {p_value:.4f}"
    )

print("\nWeek -1 (reference): ₹0.00")

# Joint pre-trend test: Weeks -8 through -2.
pre_variables = [
    event_variables[week]
    for week in range(-8, -1)
]

restriction = []

for variable in pre_variables:
    row = [0] * len(model.params)
    row[model.model.exog_names.index(variable)] = 1
    restriction.append(row)

joint_test = cluster_model.wald_test(
    restriction,
    use_f=True,
    scalar=True
)

print("\n===== JOINT PRE-TREND TEST =====")
print("Null hypothesis: All pre-launch coefficients are zero.")
print("F-statistic:", round(float(joint_test.statistic), 4))
print("p-value:", round(float(joint_test.pvalue), 4))

if joint_test.pvalue < 0.05:
    print("Result: Evidence of differences in pre-launch coefficients.")
else:
    print("Result: No statistically significant evidence of differences.")

print("\n===== MODEL INFORMATION =====")
print("Observations:", int(model.nobs))
print("R-squared:", round(model.rsquared, 4))
print("Reference week: -1")
print("Clustered by: City")
print("Number of city clusters:", df["city"].nunique())

print(
    "\nWARNING: Only 9 city clusters. "
    "Cluster-robust p-values and standard errors may be unreliable."
)

print("\nEvent-study analysis completed.")
