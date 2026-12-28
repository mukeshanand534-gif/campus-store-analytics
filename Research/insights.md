# Check book availability and trace accessory returns

**Decision memo for the store manager · Weeks 1–4**

Start with an availability check for the titles visitors searched for in Weeks 3 and 4. At the same time, link accessory returns to their original sales. Defer any change in return policy until the team knows what came back, when it sold and how much was refunded.

## Gross sales rose, then levelled off

Gross sales rose from INR 18,500 in Week 1 to INR 20,600 in Week 4, up INR 2,100. Accessories added INR 3,600 and Stationery added INR 900, while Books lost INR 2,400. The comparison looks different starting at the Week 2 peak of INR 20,800. By Week 4, the store was down INR 200 from that peak despite 160 additional visits.

| Week | Visits | Orders | Conversion | Gross INR | Returns | Return rate |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 650 | 145 | 22.31% | 18,500 | 7 | 4.83% |
| 2 | 720 | 158 | 21.94% | 20,800 | 9 | 5.70% |
| 3 | 810 | 161 | 19.88% | 20,650 | 12 | 7.45% |
| 4 | 880 | 160 | 18.18% | 20,600 | 15 | 9.38% |

The four-week total is **INR 80,550** across **624 orders**. Conversion is 624 ÷ 3,060 = **20.39%**. The unweighted mean of the 12 row percentages is 18.67% because it gives 150 visits the same influence as 360. Average order value is **INR 129.09**. The recorded return rate is **6.89%**.

## Books attracted more visits and fewer orders

| Books | Week 1 | Week 2 | Week 3 | Week 4 |
|---|---:|---:|---:|---:|
| Visits | 200 | 220 | 250 | 280 |
| Orders | 40 | 44 | 35 | 28 |
| Conversion | 20% | 20% | 14% | 10% |
| Gross INR | 8,000 | 8,800 | 7,000 | 5,600 |

Visits grew 40% from Week 1 to Week 4. Orders fell 30%, with average order value steady at INR 200. The decline begins after Week 2. A shortage of required titles, less purchase intent among new visitors or a change in traffic source could all fit these observations.

**How much of the store decline reflects visit mix?** Apply each category’s Week 1 conversion to its Week 4 visits. The calculation gives 280 × 20% + 360 × 30% + 240 × 10% = 188 orders, or 21.36%. Holding these rates fixed, the new mix accounts for 0.94 percentage points of the store’s 4.13-point conversion decline. The remaining 3.18 points come from the lower Books rate, as the other two rates stayed constant. The parts differ from the rounded total by 0.01 point. This calculation isolates the arithmetic effect of the mix. It cannot establish why shoppers behaved differently or how many orders an intervention would recover.

## Accessory returns rose faster than orders

| Accessories | Week 1 | Week 2 | Week 3 | Week 4 |
|---|---:|---:|---:|---:|
| Orders | 15 | 18 | 21 | 24 |
| Returns | 2 | 3 | 5 | 6 |
| Returns ÷ orders | 13.33% | 16.67% | 23.81% | 25.00% |
| Gross INR | 6,000 | 7,200 | 8,400 | 9,600 |

Orders grew 60% and returns tripled. The ratio increased by 11.67 percentage points. Across the four weeks, Accessories recorded 16 of the store’s 43 returns and 78 of its 624 orders. One additional return in Week 4 alone would move that week’s ratio by 4.17 percentage points.

A return logged this week could relate to an earlier sale. A different product mix or a delay in recording returns could also explain the pattern. Compare items sold in the same period after an equal return window and inspect reasons before drawing conclusions about product quality. Gross sales do not establish profit.

## What to check next

Use the [recommendation table](recommendations.csv) to assign the two investigations. Stationery provides a useful reference because its conversion stayed at 30% each week. It serves a different market, so it cannot establish what would have happened to Books.

[Weekly totals](by-week.csv) · [Category totals](by-category.csv) · [Source rows](../data/campus_store_clean.csv) · [Validation evidence](../Test/evidence-log.csv)
