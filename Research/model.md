# Week and category model

The source has one row for each pair of week and category. The dashboards keep a single table at that level. Week and category serve as independent filters. The diagram shows the logical relationships.

```mermaid
erDiagram
    WEEK ||--|{ STORE_ACTIVITY : selects
    CATEGORY ||--|{ STORE_ACTIVITY : selects
    WEEK {
        int week PK
    }
    CATEGORY {
        string category PK
    }
    STORE_ACTIVITY {
        int week FK
        string category FK
        int visits
        int orders
        int revenue
        int returns
    }
```

**Unique key** — (week, category). Each of four week values matches three records and each of three category labels matches four. The workbook and HTML implement these dimensions as selectors over the flat file.

## Data flow

1. Read [canonical records](../data/source/campus_store_raw.csv) and the separate [practice copy](../data/source/campus_store_dirty.csv). Validate column names, field types, week range and category labels.
2. Match by the two-part key. Keep the first identical record. Stop on conflicting duplicates. Restore an unknown order count only when the original has a unique matching value.
3. Require full key coverage and equality of all six fields for each row. Write the [change log](transformation-log.csv) and [clean table](../data/campus_store_clean.csv). CSV line numbers include the header.
4. Group by week and category for the supporting tables. The browser report embeds the clean rows. The Excel model stores the same six columns in its Data sheet.
5. Filter first, sum counts and gross INR, then divide. For a zero denominator the browser shows a dash and the summary CSV reports N/A.

A category filter controls both trend lines. A week filter controls the category comparison. The headline values and detail rows use both selections. This preserves context while allowing the intersection to be checked separately.

## Reconciliation

| Stage | Rows | Visits | Orders | Gross INR | Returns |
|---|---:|---:|---:|---:|---:|
| Practice copy | 13 | 3,260 | 568 known, one blank | 88,550 | 45 |
| Without repeated Books record | 12 | 3,060 | 528 known, one blank | 80,550 | 43 |
| With 96 Stationery orders restored | 12 | 3,060 | 624 | 80,550 | 43 |
| Canonical file | 12 | 3,060 | 624 | 80,550 | 43 |

The partial order sums are diagnostic only. The reports use the reconciled values.
