"""Build or verify the offline campus store report using the Python standard library."""
from __future__ import annotations

import argparse
import csv
from dataclasses import asdict, dataclass, fields
from io import StringIO
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "data" / "source"
WEEKS = (1, 2, 3, 4)
CATEGORIES = ("Books", "Stationery", "Accessories")


@dataclass(frozen=True)
class Row:
    week: int
    category: str
    visits: int
    orders: int | None
    revenue: int
    returns: int

    @property
    def key(self):
        return self.week, self.category


COLUMNS = tuple(f.name for f in fields(Row))


def read_csv(path: Path, *, allow_blank_orders=False) -> list[Row]:
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        if tuple(next(reader, [])) != COLUMNS:
            raise ValueError(f"{path.name} must have columns {COLUMNS}")
        rows = []
        for line, values in enumerate(reader, 2):
            if len(values) != len(COLUMNS):
                raise ValueError(f"{path.name}:{line} wrong number of columns")
            week, category, visits, orders, revenue, returns = values
            if category not in CATEGORIES or week not in {str(w) for w in WEEKS}:
                raise ValueError(f"{path.name}:{line} invalid key")
            if orders == "" and not allow_blank_orders:
                raise ValueError(f"{path.name}:{line} missing orders")
            numbers = [visits, revenue, returns] + ([orders] if orders else [])
            if not all(n.isascii() and n.isdecimal() for n in numbers):
                raise ValueError(f"{path.name}:{line} counts and INR must be nonnegative integers")
            row = Row(int(week), category, int(visits), int(orders) if orders else None,
                      int(revenue), int(returns))
            if row.orders is not None and row.orders > row.visits:
                raise ValueError(f"{path.name}:{line} more orders than visits")
            rows.append(row)
        return rows


def clean(canonical: list[Row], dirty: list[Row]):
    """Reconcile by key, refusing ambiguous duplicates and unsupported replacements."""
    reference = {r.key: (line, r) for line, r in enumerate(canonical, 2)}
    required = {(w, c) for w in WEEKS for c in CATEGORIES}
    if len(reference) != len(canonical) or set(reference) != required:
        raise ValueError("Canonical data must contain each of the 12 expected keys once")
    if any(r.orders is None for r in canonical):
        raise ValueError("No canonical order count available")
    seen, result, audit = {}, {}, []
    for line, row in enumerate(dirty, 2):
        if row.key not in reference:
            raise ValueError(f"Unknown key {row.key}")
        if row.key in seen:
            first_line, first = seen[row.key]
            if row != first:
                raise ValueError(f"Conflicting duplicate at line {line} for {row.key}")
            audit.append([line, *row.key, "Remove identical duplicate",
                          f"Copy of dirty line {first_line}", "Keep first occurrence"])
            continue
        seen[row.key] = line, row
        ref_line, source = reference[row.key]
        record = asdict(row)
        if row.orders is None:
            record["orders"] = source.orders
            audit.append([line, *row.key, "Restore blank orders", "Unknown",
                          f"{source.orders} orders from canonical line {ref_line}"])
        repaired = Row(**record)
        if repaired != source:
            raise ValueError(f"Canonical mismatch at dirty line {line} for {row.key}")
        result[row.key] = repaired
    if set(result) != required:
        raise ValueError("Missing week/category in the practice file")
    return [result[r.key] for r in canonical], audit


def metrics(rows: list[Row]):
    if any(row.orders is None for row in rows):
        raise ValueError("Cannot calculate metrics with unknown orders")
    visits, orders, gross, returns = (
        sum(getattr(row, key) for row in rows) for key in COLUMNS[2:]
    )
    return (visits, orders, gross, returns, orders / visits if visits else None,
            gross / orders if orders else None, returns / orders if orders else None)


def to_csv(columns, rows):
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
    return stream.getvalue()


def summary(rows, field, options):
    def display(value, percent=False):
        if value is None:
            return "N/A"
        return f"{value:.2%}" if percent else f"{value:.2f}"

    table = []
    for option in [*options, "All"]:
        subset = [row for row in rows if option == "All" or getattr(row, field) == option]
        v, o, g, r, conv, aov, rate = metrics(subset)
        table.append([option, v, o, g, r, display(conv, True), display(aov), display(rate, True)])
    return to_csv([field, "visits", "orders", "gross_inr", "returns",
                   "conversion", "aov_inr", "return_rate"], table)


def outputs():
    source = read_csv(SOURCES / "campus_store_raw.csv")
    dirty = read_csv(SOURCES / "campus_store_dirty.csv", allow_blank_orders=True)
    rows, log = clean(source, dirty)
    template = (ROOT / "scripts" / "dashboard.html").read_text(encoding="utf-8")
    if template.count("{{ROWS}}") != 1:
        raise ValueError("Expected one data placeholder in dashboard template")
    data = json.dumps([asdict(r) for r in rows], separators=(",", ":")).replace("<", "\\u003c")
    return {
        "data/campus_store_clean.csv": to_csv(COLUMNS, (asdict(r).values() for r in rows)),
        "Research/transformation-log.csv": to_csv(
            ["Dirty CSV line", "Week", "Category", "Action", "Before", "After"], log),
        "Research/by-category.csv": summary(rows, "category", CATEGORIES),
        "Research/by-week.csv": summary(rows, "week", WEEKS),
        "Build/dashboard.html": template.replace("{{ROWS}}", data),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Detect missing or stale outputs without writing")
    args = parser.parse_args()
    stale = []
    for name, content in outputs().items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"Wrote {name}")
    if stale:
        parser.error(f"Rebuild stale files with python scripts/analytics.py: {', '.join(stale)}")
    print("All 12 records match the canonical week and category values.")


if __name__ == "__main__":
    main()
