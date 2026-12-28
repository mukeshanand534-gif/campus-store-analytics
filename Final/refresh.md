# Refresh and handover guide

## Repeat the supplied four-week analysis

1. Extract a fresh copy of the repository. Open its root folder in VS Code. Keep the two original CSVs under `data/source/` unchanged. They are also checked by file hash.
2. Use **Terminal → Run Task → Rebuild dashboard and summaries** or run `python scripts/analytics.py` from the repository root. The script reads UTF-8 CSVs and validates all six fields. On failure, inspect the named source and line before changing any output.
3. Check [the change log](../Research/transformation-log.csv). Lines count the header as line 1. Confirm that the Week 2 Stationery blank came from line 6 of the canonical CSV, and that Week 1 Books occurs only once in the clean file.
4. Run `python scripts/analytics.py --check` and `python -m unittest discover -s Test -v`. The first compares the generated text files with a fresh in-memory build. The second checks the supplied baseline, failure cases and published outputs.
5. Open [the HTML report](../Build/dashboard.html) in a browser. If you changed the design, edit [the template](../scripts/dashboard.html) and rebuild. Changes made directly to the generated HTML will be overwritten.

## Update the Excel model

Open [Campus-Store.xlsx](../Build/Campus-Store.xlsx). Copy only the 12 data rows from [the clean CSV](../data/campus_store_clean.csv), excluding the header. Paste as **values** into **Data!B7:G18**, keeping the columns in this order — week, category, visits, orders, revenue, returns. Keep week and all measures numeric. Leave the formulas on the other tabs intact. Recalculate and check these selections on Dashboard.

| Category in C5 | Week in F5 | Visits | Orders | Gross INR | Returns | Conversion | AOV INR | Return rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| All | All | 3,060 | 624 | 80,550 | 43 | 20.39% | 129.09 | 6.89% |
| Books | All | 950 | 147 | 29,400 | 13 | 15.47% | 200.00 | 8.84% |
| All | W4 | 880 | 160 | 20,600 | 15 | 18.18% | 128.75 | 9.38% |
| Books | W4 | 280 | 28 | 5,600 | 5 | 10.00% | 200.00 | 17.86% |
| Stationery | W2 | 320 | 96 | 4,800 | 4 | 30.00% | 50.00 | 4.17% |

Restore **All** in both cells before saving. The Excel file, slides, Word workbook and written conclusions are editable snapshots. Update them separately when the data change.

## Independent arithmetic

For Books, 200 + 220 + 250 + 280 = 950 visits, 40 + 44 + 35 + 28 = 147 orders, and 8,000 + 8,800 + 7,000 + 5,600 = INR 29,400. Returns equal 2 + 2 + 4 + 5 = 13. Week 4 across all categories gives 28 + 108 + 24 = 160 orders and 5,600 + 5,400 + 9,600 = INR 20,600. The Books and W4 intersection contains one row.

Across all categories, the three order totals are 147 + 399 + 78 = 624. Divide by 950 + 1,330 + 780 = 3,060 visits. Return rate uses 13 + 14 + 16 = 43 returns and the same 624 orders. Gross revenue equals 29,400 + 19,950 + 31,200 = INR 80,550.

Run `python Test/check_package.py` from the repository root to check local file links, the completed worksheets, the Office file structure and both sets of recorded filter results.

## Optional browser regression test

The HTML works without a server or a JavaScript package installation. To repeat the automated browser checks, use Node.js, Google Chrome and the Playwright package. With Playwright available to Node, run `node Test/browser.cjs`. In a disposable copy without that package, run `npm install --no-save --no-package-lock playwright` first. To refresh both the preview PNG and the browser result CSV after the checks pass, run `node Test/browser.cjs --record`. Use the environment variable `BROWSER_CHANNEL=msedge` for Edge.

The browser test independently reads the original CSV. It checks each combination of one of four category options and five week options, a filtered CSV download, reset, chart boundaries and a 390-pixel layout.

## Optional Power BI comparison

Import the clean CSV as **campus_store_clean**. Set category to text and all other columns to whole numbers. The [DAX query](../Build/store-review.dax) defines seven measures and returns totals and week-by-category detail. Compare the first result with the unfiltered values above. Interpret conversion and return rate as fractions, displayed as percentages. The query is supplemental and remains untested in Power BI Desktop.

## Changing the scope

For a different period, branch or copy the project first. Archive the baseline and document which file is authoritative. Changing the number of weeks or the category list requires updating the validation rules, selectors, chart ranges, Excel input area and expected tests. Only revise expected values after reconciling the new source independently. Revisit each claim in the memo and presentation and update the file index and evidence log.

## Reflection

The biggest uncertainty is the delay between a purchase and its return. A rising same-week ratio could reflect earlier sales. The next useful improvement is a return file with original order IDs, sale and return dates, return reasons and refund amounts. Compare purchases over equal return windows before proposing a policy change.

The analysis and verification used VS Code 1.151.1, Python 3.12.14, Git 2.56.0.windows.4, Node.js 24.22.3 and Chrome 159.0.8154.113. No paid service or public deployment is required.
