# Formal Event-Study Analysis

## Objective
Estimate how daily delivered GMV in early Boost rollout cities changed relative to control cities around the launch.

## Method
- Treatment cities: Bengaluru, Hyderabad, Pune and Chennai.
- Control cities: Ahmedabad, Delhi, Jaipur, Kolkata and Mumbai.
- Pre-launch period: 6 April–31 May 2026.
- Post-launch period: 1 June–26 July 2026.
- Reference event week: Week -1.
- City fixed effects and calendar-date fixed effects included.
- Standard errors clustered by city.

## Results
- Observations: 1,008 city-day observations.
- Cities: 9.
- R-squared: 0.856.
- Joint pre-trend F-statistic: 0.5373.
- Joint pre-trend p-value: 0.786.

## Interpretation
The joint pre-trend test does not detect statistically significant differences in the pre-launch event-study coefficients.

This is consistent with, but does not establish, the parallel-trends assumption.

Post-launch coefficients are positive but vary across event weeks. The largest estimated coefficient was ₹14,869.96 in Week 5.

## Limitations
- Only nine city clusters are available.
- Cluster-robust statistical inference may be unreliable with so few clusters.
- Restaurants self-select into Boost.
- The analysis estimates city-level rollout differences, not the isolated effect on participating restaurants.
- A non-significant pre-trend test does not prove parallel trends.

## Conclusion
The event study shows positive post-launch differences in several weeks, but the evidence is not sufficient to claim that Boost caused an increase in GMV. Results should be treated as suggestive rather than definitive.
