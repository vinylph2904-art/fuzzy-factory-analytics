# Metric dictionary

| Metric | Definition |
|---|---|
| Gross Revenue | Sum of order prices before refunds. At product grain, sum item prices for the selected items. |
| Total Sessions | Distinct website sessions in the selected period. |
| Total Orders | Distinct orders in the selected period. |
| Session-to-Order CVR | Distinct orders divided by distinct sessions. The comparable YTD source diagnostic separately uses purchasing sessions divided by sessions. |
| AOV | Gross Revenue divided by distinct orders. |
| Revenue per Session | Attributed Gross Revenue divided by distinct sessions. |
| Gross Profit | Gross Revenue less COGS, before refunds. |
| Gross Margin | Gross Profit divided by Gross Revenue, before refunds. |
| Revenue Growth Contribution | Shapley allocation of the FY2013-to-FY2014 change in Sessions × CVR × AOV. |
| Incremental Sessions | Sessions in FY2014 less Sessions in FY2013 for the selected channel or campaign. |
| Session Growth Contribution | Selected incremental sessions divided by total incremental sessions. |
| Ordered Funnel Stage | A session reaches a downstream stage only when its qualifying pageview occurs after the previous stage; pageview ID resolves timestamp ties. |
| Product → Cart | Sessions reaching Cart after the first qualifying Product event divided by sessions at that Product stage. |
| Cross-Sell Attach Rate | Orders with at least one secondary item divided by distinct orders. |
| Secondary Items per Order | Secondary items divided by distinct orders. |
| Items per Order | Distinct order items divided by distinct orders. |
| Average Revenue per Item | Item-level Gross Revenue divided by distinct order items. |
| Item Refund Rate | Distinct refunded items divided by items sold, grouped by the original item sale cohort. |
| Revenue Refund Rate | Refund dollars divided by Gross Revenue for the original sale cohort. |
| Standardized Device CVR | Weighted average of device-specific channel CVRs using the pooled FY2014 session mix. |
| Scenario Incremental Orders | Incremental Cart sessions at the selected Product → Cart target multiplied by observed Cart → Order conversion. |
| Scenario Incremental Gross Revenue | Scenario Incremental Orders multiplied by observed gross AOV. It is scenario sizing, not a forecast. |

Paid Search uses the `gsearch` and `bsearch` UTM sources. Paid Social uses `socialbook`. Untagged sessions with a known search referrer are Organic Search. Untagged sessions without a referrer are Direct / Unknown. Remaining values are classified as Other.

The source contains alternative funnel implementations and time windows. The active analysis uses the ordered funnel and complete calendar years FY2013 and FY2014 unless a section is explicitly labelled as a comparable YTD diagnostic.
