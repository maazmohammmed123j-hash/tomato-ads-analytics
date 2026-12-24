# Tomato Ads: Incrementality Findings

## 1. Executive Summary

This analysis investigates whether the launch of Tomato's Boost advertising product was associated with an increase in restaurant sales, rather than simply attributing existing orders to advertisements.

A staggered city rollout provides an opportunity to compare four early-launch cities with five cities where Boost launched later.

The preliminary Difference-in-Differences (DiD) estimate is **₹4,117.63 additional daily GMV per early-launch city**.

This is a positive association, not definitive proof that Boost caused the increase.

## 2. Research Design

### Treatment cities
- Bengaluru
- Hyderabad
- Pune
- Chennai

Boost launched on 1 June 2026.

### Control cities
- Ahmedabad
- Delhi
- Jaipur
- Kolkata
- Mumbai

Boost launched in these cities on 27 July 2026.

### DiD analysis period
- Pre-launch: 6 April–31 May 2026.
- Post-launch: 1 June–26 July 2026.
- 56 days in each period.

The analysis uses daily delivered GMV, including zero-order city-days.

## 3. Difference-in-Differences Results

| Group | Pre-launch daily GMV | Post-launch daily GMV |
|---|---:|---:|
| Treatment | ₹263,299.57 | ₹272,214.91 |
| Control | ₹260,581.54 | ₹265,379.25 |

### Changes

- Treatment increase: ₹8,915.34 per day.
- Control increase: ₹4,797.71 per day.
- Preliminary DiD estimate: **₹4,117.63 per treatment city per day**.

The treatment cities experienced a larger increase in daily GMV than the control cities during the comparison period.

This estimate should be interpreted cautiously because rollout occurred at the city level and restaurants independently chose whether to advertise.

## 4. Pre-Trend Diagnostic

The pre-launch treatment-control gap was examined using eight weekly observations.

- Estimated weekly gap slope: ₹434.70.
- R-squared: 0.191.
- Trend p-value: 0.2783.
- 95% confidence interval for slope: −₹457.81 to ₹1,327.20.

The estimated trend was not statistically significant.

The formal event-study joint pre-trend test produced:

- F-statistic: 0.5373.
- p-value: 0.786.

There is no statistically significant evidence of different pre-launch coefficients. However, this does not prove the parallel-trends assumption.

## 5. Formal Event Study

The regression included:
- City fixed effects.
- Calendar-date fixed effects.
- Event-week interactions with treatment status.
- Week -1 as the reference period.

The model used 1,008 city-day observations across nine cities.

R-squared: 0.856.

The largest estimated post-launch coefficient was **₹14,869.96 in Week 5** relative to the reference week.

Post-launch coefficients were positive but varied across weeks. They should not be interpreted as standalone causal effects.

## 6. Robustness Check

A leave-one-city-out analysis tested whether the preliminary DiD estimate depended heavily on one city.

- Full-sample estimate: ₹4,117.62.
- Lowest leave-one-city-out estimate: ₹2,266.96.
- Highest leave-one-city-out estimate: ₹5,918.71.

All nine leave-one-city-out estimates remained positive.

This suggests that the positive estimate was not driven entirely by one city. However, it does not eliminate other sources of bias.

## 7. Advertising Attribution vs Incrementality

The corrected last-click attribution analysis found:

- Attributed delivered orders: 50,726.
- Attributed GMV: ₹29,247,342.
- Valid advertising spend: ₹7,770,833.48.
- Attributed ROAS: 3.76x.

**Important:** Attributed ROAS is not incremental ROAS.

An order occurring after an ad click does not necessarily mean the advertisement created that order. The available analysis does not yet establish the amount of revenue that would not have occurred without Boost.

## 8. Limitations

1. Only nine cities are available, with four treatment and five control cities.
2. Statistical inference using only nine city clusters is unreliable.
3. Restaurants self-select into Boost, creating potential selection bias.
4. The pre-trend tests have limited statistical power.
5. City-level rollout estimates do not isolate the effect on restaurants that purchased Boost.
6. Other city-specific changes may influence GMV.

## 9. Final Business Conclusion

The analysis finds a positive preliminary relationship between early Boost rollout and daily delivered GMV.

The DiD estimate is ₹4,117.63 per treatment city per day, and the leave-one-city-out estimates remain positive.

The pre-trend diagnostics do not detect statistically significant differences, but they cannot establish that the parallel-trends assumption holds.

Therefore, the evidence is **suggestive of a positive GMV association, but insufficient to establish that Boost caused incremental sales**.

Tomato should not use the 3.76x attributed ROAS as proof of incremental advertising return. A stronger evaluation would require more independent rollout groups, better control for restaurant-level selection, and additional evidence about what sales would have occurred without advertising.

---

**Analysis period:** 6 April–26 July 2026
**Project:** Tomato Ads — Is Restaurant Advertising Actually Incremental?
**Currency:** Indian Rupees (INR)
