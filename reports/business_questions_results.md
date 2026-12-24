# Tomato Ads — Business Questions and Results

## Project Overview

This report answers 15 business questions using the Tomato Ads dataset and DuckDB SQL analysis.

- **Analysis period:** 6 April 2026 – 4 October 2026
- **Cities covered:** 9
- **Restaurants running Boost:** 411
- **Analysis method:** SQL queries using a cleaned star-schema data warehouse
- **Currency:** Indian Rupees (INR)

## Business Questions and Findings

### Q1. What was the total GMV over six months?

**Result:** ₹44,02,28,493 (₹44.02 crore).

This represents total delivered GMV during the analysis period.

### Q2. How many restaurants ran Boost at least once?

**Result:** 411 restaurants.

These restaurants had at least one Boost campaign in the campaign data.

### Q3. What was the overall Boost click-through rate (CTR)?

**Result:** 2.29%.

Calculated as valid ad clicks divided by valid served impressions, multiplied by 100.

### Q4. What share of Boost clicks led to an order?

**Result:** 6.40%.

A click is counted as converted when the same customer places a delivered order at the same restaurant within seven days after the click.

### Q5. What was the total valid advertising spend?

**Result:** ₹77,70,833.48.

This includes ad clicks recorded within their campaign dates.

### Q6. What was the ROAS according to attributed sales?

**Result:** 3.76x.

Attributed GMV was ₹2,92,47,342 against advertising spend of ₹77,70,833.48.

This is attributed ROAS, not incremental ROAS. It does not establish that all attributed sales were caused by advertising.

### Q7. Which city had the highest CTR?

**Result:** Ahmedabad, with a CTR of 3.33%.

This was the highest city-level CTR in the SQL results.

### Q8. Which cuisine converted clicks into orders most effectively?

**Result:** Pizza, with a click-to-order conversion rate of 7.26%.

This is based on the same seven-day click-to-order definition used in Q4.

### Q9. Did average order value change after Boost?

- **Before Boost:** ₹583.56.
- **After Boost:** ₹573.48.

The average order value was ₹10.08 lower after Boost. This is a descriptive comparison and does not prove that Boost caused the change.

### Q10. Which week had the lowest GMV in Kolkata, and how much did it fall?

**Result:** Week beginning 24 August 2026.

- Weekly GMV: ₹14,98,844.
- Previous available week's GMV: ₹18,95,020.
- GMV decrease: ₹3,96,176.
- Percentage decrease: 20.91%.

### Q11. What percentage of orders were cancelled or payment-failed?

- Cancelled orders: 32,060 (3.95%).
- Payment-failed orders: 12,900 (1.59%).

Both percentages use total orders as the denominator.

### Q12. Which restaurant spent the most on advertising?

- **Restaurant:** Che Street Food Kitchen 93.
- **Restaurant ID:** RCHE093.
- **City:** Chennai.
- **Total ad spend:** ₹40,734.36.

### Q13. What share of total advertising spend came from the top 10% of advertisers?

**Result:** 19.26%.

The top 10% group contains 42 of the 411 advertisers.

Their combined advertising spend was ₹14,96,564.74.

### Q14. How did all-India GMV change in Week 21 compared with Week 20?

- Week 20 GMV: ₹1,66,00,390.
- Week 21 GMV: ₹1,64,82,236.
- Change: decrease of ₹1,18,154.
- Percentage change: -0.71%.

### Q15. How many distinct customers clicked an ad and then ordered from that restaurant?

**Result:** 39,680 distinct customers.

The SQL analysis matches the customer and restaurant and requires the delivered order to occur after the click within seven days.

## Key Business Insights

1. The platform recorded ₹44.02 crore in delivered GMV during the six-month period.
2. A total of 411 restaurants ran Boost campaigns.
3. Overall CTR was 2.29%, while click-to-order conversion was 6.40%.
4. Pizza had the highest cuisine-level click-to-order conversion rate at 7.26%.
5. Ahmedabad recorded the highest city-level CTR at 3.33%.
6. Attributed ROAS was 3.76x, but attributed sales should not be treated as entirely incremental sales.
7. The top 10% of advertisers contributed 19.26% of total advertising spend.
8. Average order value was lower after Boost in this descriptive comparison.

## Important Methodology and Limitations

- Delivered orders are used for GMV calculations.
- Valid advertising clicks and impressions are used for advertising metrics.
- Click-to-order conversion uses a seven-day window and matches the same customer and restaurant.
- Attributed ROAS is based on the most recent eligible click within the attribution window.
- The AOV comparison is descriptive and does not establish causality.
- The incrementality analysis has only nine city-level clusters.
- Restaurants chose whether to advertise, creating potential selection bias.
- A pre-trend test does not prove that the parallel-trends assumption is satisfied.
- Therefore, the results should not be interpreted as definitive causal proof of advertising impact.

## Conclusion

The analysis provides a structured view of advertising performance, customer conversion, restaurant spending, and GMV trends. Boost campaigns show measurable attributed sales, but further experimentation and stronger causal evaluation are needed to determine how much additional GMV advertising actually generates.
