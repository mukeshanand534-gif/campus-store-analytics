# Campus store decision brief

**Decision for the store manager**

Choose where to investigate first before spending more on promotion or changing return terms. Compare Books conversion with traffic, then assess how quickly Accessories returns are growing relative to orders.

## Questions

1. Did Books lose orders because fewer people visited, or did a smaller share of visits convert?
2. Do more Accessories orders explain the increase in recorded returns? What evidence would distinguish defects from the timing of returns?
3. Which categories explain the change in gross revenue from Week 1 to Week 4, and does the answer change if Week 2 is the starting point?

## Scope and definitions

One row covers one category in one reporting week. Four consecutive week labels and three categories produce 12 distinct pairs. The labels have no calendar dates. Visits count activity, so the same person could contribute multiple visits. All monetary amounts are gross Indian rupees (INR). Return counts contain neither refund values nor original order IDs. A count multiplied by average order value would assume an unknown refund amount. Net revenue and profit cannot be calculated.

The [field dictionary](../checkpoints/worksheet-01.csv) defines the six input columns. The [measure dictionary](../checkpoints/worksheet-03.csv) explains how filters change denominators. The [quality record](../checkpoints/worksheet-02.csv) reconciles the practice data to the canonical copy.

## First calculation

Books in Week 1 recorded 200 visits, 40 orders, INR 8,000 gross revenue and two returns. That gives 40 ÷ 200 = **20% conversion**, INR 8,000 ÷ 40 = **INR 200 per order** and 2 ÷ 40 = **5% returns per order**. Select Books and W1 in either dashboard to replicate the calculation. See [the automated check](../Test/test_analytics.py).

## Learning plan

The learning goal is to compute ratios from filtered totals, then explain how a change in visit mix can affect conversion. The proposed weekly schedule allocates two hours to preparing data, three to analysis and two to verification and writing. These are planning estimates.

| Relative target | Work | Evidence |
|---|---|---|
| Day 7 | Identify the decision and define each field | Brief and worksheet 01 |
| Day 14 | Reconcile the supplied practice file | Transformation log, clean CSV and model |
| Day 21 | Compare weighted measures | Editable dashboard and worksheet 03 |
| Day 28 | Challenge the two main trends | Insight memo and supporting tables |
| Day 35 | Test filters and specify next actions | Evidence log and recommendations |
| Day 45 | Hand the project to a manager and analyst | Five slides, workbook and refresh guide |

The supplied data are fictional. The work uses the alias Campus Analyst. No mentor feedback, external review or elapsed training time is assumed.
