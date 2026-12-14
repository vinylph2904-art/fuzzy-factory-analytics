# Suggested outline for `analysis.ipynb`

This is a presentation guide only. The original notebook remains unchanged.

# 1. Data Overview and Preparation

## 1.1 Data sources and structure

- Load the six source tables.
- Confirm the grain of sessions, pageviews, orders, order items, refunds and products.
- Review the observation period and identify partial months.

## 1.2 Data quality checks

- Inspect data types, timestamps and missing values.
- Review UTM and referrer missingness.
- Check table relationships before aggregating metrics.

## 1.3 Analytical definitions

- Classify acquisition channels.
- Define Gross Revenue, Sessions, CVR, AOV and Revenue per Session.
- Keep Gross Profit before refunds and refund guardrails as separate metrics.

# 2. Overall Business Performance

## 2.1 Monthly performance trends

- Revenue, Gross Profit and COGS.
- Sessions, CVR, AOV and Revenue per Session.
- Identify when FY2014 growth accelerated.

## 2.2 FY2013 versus FY2014

- Compare Sessions, Orders and Gross Revenue.
- Compare CVR, AOV and Revenue per Session.
- Compare Gross Profit and Gross Margin before refunds.

## 2.3 Revenue growth decomposition

- Quantify the contribution of Sessions.
- Quantify the contribution of CVR.
- Quantify the contribution of AOV.

# 3. Acquisition Analysis

## 3.1 Channel performance

- Paid Search, Organic Search, Direct / Unknown and Paid Social.
- Incremental Sessions and contribution to total traffic growth.

## 3.2 Source and campaign performance

- Gsearch versus Bsearch.
- Brand versus Nonbrand.
- Identify the campaigns responsible for Paid Search growth.

## 3.3 Traffic quality

- Compare CVR and Revenue per Session across acquisition sources.
- Check whether growth in traffic diluted conversion quality.
- State the limitations created by missing advertising-spend data.

# 4. Conversion Funnel and Product Analysis

## 4.1 Ordered conversion funnel

- Build the sequence from Landing to Purchase.
- Compare step conversion between FY2013 and FY2014.
- Identify Listing → Product improvement and Product → Cart friction.

## 4.2 Funnel diagnostics

- Compare funnel performance by channel.
- Compare funnel performance by device.
- Review landing-page differences and timing of funnel changes.

## 4.3 Product conversion

- Compare Product → Cart by product.
- Measure the traffic materiality of each product.
- Examine next-page and exit behavior after the product page.
- Identify Mr. Fuzzy as the main product-conversion opportunity.

## 4.4 Product assortment

- Review the Birthday Sugar Panda introduction.
- Review the Mini Bear's role as an add-on before its dedicated product page.
- Separate total engagement growth from possible legacy-product cannibalization.

# 5. Monetization and Basket Analysis

## 5.1 AOV decomposition

- Compare FY2013 and FY2014 AOV.
- Decompose AOV into Items per Order and Average Revenue per Item.

## 5.2 Cross-sell performance

- Measure Cross-Sell Attach Rate.
- Measure secondary items per order.
- Examine the February 2014 step change.

## 5.3 Secondary-product contribution

- Compare secondary-item mix by product.
- Quantify the Mini Bear contribution.
- Connect cross-sell growth to Items per Order and AOV.

# 6. Product Quality Analysis

## 6.1 Refund overview

- Track Item Refund Rate.
- Track Revenue Refund Rate separately from Gross Profit.
- Compare refund behavior by product and original sale cohort.

## 6.2 Mr. Fuzzy refund investigation

- Identify the August–September 2014 spike.
- Compare the spike with adjacent months.
- Assess the combination of conversion opportunity and product-quality risk.

## 6.3 Data limitations

- No refund reason or recovery value.
- No batch, supplier, warehouse or carrier information.
- Root cause requires additional operational data.

# 7. Findings and Recommendations

## 7.1 Key findings

- Sessions were the largest FY2014 Revenue driver.
- Paid Search created most incremental traffic.
- Listing → Product and cross-sell improved CVR and AOV.
- Mr. Fuzzy and Mobile remain the largest conversion opportunities.
- Mr. Fuzzy also carries a concentrated refund risk.

## 7.2 Opportunity sizing

- Model Mr. Fuzzy Product → Cart targets of 45%, 48% and 50%.
- Estimate incremental Cart sessions, Orders and Gross Revenue.
- State the constant Cart → Order and AOV assumptions.
- Label results as scenarios rather than forecasts.

## 7.3 Recommended actions

1. Investigate and control the Mr. Fuzzy refund spike.
2. Test the Mr. Fuzzy product page.
3. Diagnose the Mobile funnel with additional technical events.
4. Add spend data before changing Paid Search budgets.
5. Validate cross-sell and assortment changes with controlled tests.

## 7.4 Measurement requirements

- Campaign spend, impressions and clicks.
- Experiment assignment or holdout groups.
- Refund reason and operational traceability.
- Browser, viewport, load-time and error events.
