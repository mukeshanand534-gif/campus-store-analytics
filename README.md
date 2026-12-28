# Campus store analytics

Books drew **40% more visits** in Week 4 than in Week 1, yet orders fell from 40 to 28. Check whether shoppers could find the titles they needed. Over the same period, Accessories returns rose from 2 to 6 as orders increased from 15 to 24. Match the returns to their sales before considering a change in policy.

| Weeks 1–4 | Visits | Orders | Gross sales | Returns | Conversion | Average order | Return rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| All categories | 3,060 | 624 | ₹80,550 | 43 | 20.39% | ₹129.09 | 6.89% |

## Open the project

Download the repository ZIP and extract it, or clone the repository. In VS Code, use **File → Open Folder** and select the directory containing this README.

- **Explore the data.** Open [Build/dashboard.html](Build/dashboard.html) locally in a browser. Choose a category and week, download the matching rows or use **Reset filters**. The page runs offline. GitHub shows the source when you click the HTML file.
- **Edit the model.** Open [the Excel dashboard](Build/Campus-Store.xlsx) in Excel. Choose the category in C5 and the week in F5 on Dashboard. Set both to **All** to reset.
- **Review the decision.** Open the [five-slide presentation](Final/Store-Review.pptx), read the [insight memo](Research/insights.md) or see the [actions and open questions](Research/recommendations.csv).
- **Review the coursework.** See the [completed student workbook](Final/Student-Workbook.docx), [six checkpoint worksheets](checkpoints/) and [file index](file-index.csv).

![Campus store dashboard with all weeks and categories selected](Final/dashboard-preview.png)

The headline values use both filters. The two trend charts keep all weeks for the selected category. Gross revenue compares all categories over the selected period. The browser table and CSV include only matching records.

## Reproduce the analysis

In VS Code, choose **Terminal → Run Task** and run **Rebuild dashboard and summaries**, then **Check data and dashboard**. The equivalent commands below use Python 3.10 or newer and the standard library. Run them from the repository root. On Windows, substitute `py` if that is your Python launcher.

```sh
python scripts/analytics.py
python scripts/analytics.py --check
python -m unittest discover -s Test -v
```

The build regenerates the clean CSV, change log, two summary tables and the offline dashboard. The [refresh guide](Final/refresh.md) covers the Excel input area, presentation updates, optional Power BI query and browser checks.

## What was checked

The [two original CSV files](data/source/) remain byte-for-byte copies of the supplied kit. The cleanup removes an exact duplicate and restores Week 2 Stationery orders from the canonical value of 96. The code rejects conflicting duplicates or a different value under an existing key. Each rate divides sums after filtering.

- [Data model and reconciliation](Research/model.md)
- [Test evidence and known limits](Test/evidence-log.csv)
- [Browser results for all 20 filter combinations](Test/browser-results.csv)
- [Project questions and learning plan](Brief/project.md)

The data cover four fictional weeks. Sales are gross INR. Returns have no purchase links or refund values, and the source contains no costs. The data cannot establish causes, net revenue or profit.

## Source and credits

The **Data Analytics & PowerBI student starter kit** supplied the fictional records, project brief and worksheet formats. The source material remains subject to its original rights. No third-party datasets or stock assets were added. OpenAI Codex assisted with the code, analysis, dashboards, presentation, workbook and tests. The checks are documented as technical verification and self-review. External grading and reviewer access are outside this handover.

The kit accepts an editable spreadsheet dashboard. This project includes an Excel model and an offline browser report. The [optional DAX query](Build/store-review.dax) is provided for Power BI users. It has not been run in Power BI Desktop.
