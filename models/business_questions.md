# Tomato Ads — Business Questions

**Project:** Is restaurant advertising actually incremental?

**Dataset period:** 6 April 2026 – 4 October 2026

**Timezone:** IST

## Original Business Questions

### Overall Business Performance
1. What was total GMV over the six months?
2. How many restaurants ran Boost at least once?
9. After launch, is the average order value different at restaurants that ran Boost?
14. How did all-India GMV change in week 21 compared with week 20?

### Advertising Performance
3. What is the overall CTR of Boost?
4. What share of Boost clicks led to an order?
5. What was total ad spend?
6. What is the ROAS of Boost the way sales measures it?
7. Which city has the highest CTR?

### Restaurant Performance
8. Which cuisine converts clicks to orders best?
12. Which restaurant spent the most on Boost, and how much?
13. What share of all ad spend comes from the top 10% of advertisers?

### Geographic Performance
10. Which week had the lowest GMV in Kolkata, and by how much did it fall?

### Order Quality
11. What share of orders were cancelled, and what share failed at payment?

### Customer Attribution
15. How many distinct customers clicked an ad and then ordered from that restaurant?

## Analysis Principles

- Preserve the original raw data.
- Document all cleaning and metric decisions.
- Use delivered orders for delivered GMV.
- Apply a consistent attribution rule.
- Separate attributed ROAS from incremental ROAS.
- Validate joins and aggregation grains to prevent double counting.
- Report assumptions and limitations with the results.

## Answer Tracking

All 15 questions will be answered using SQL queries and documented results during the business analysis stage.