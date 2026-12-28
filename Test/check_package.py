"""Check the packaged deliverables, internal links and recorded filter coverage."""
from __future__ import annotations

from csv import DictReader, reader
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def check(value, message):
    if not value:
        raise ValueError(message)


def read_rows(file):
    with (ROOT / file).open(encoding="utf-8-sig", newline="") as stream:
        return list(DictReader(stream))


def verify_package():
    files = [row["File or URL"] for row in read_rows("file-index.csv")]
    check(len(files) == len(set(files)), "Duplicate path in file-index.csv")
    for name in files:
        path = ROOT / name
        check(path.is_file() and path.stat().st_size, f"Missing or empty {name}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    check((path.parent / link).exists(), f"Broken link in {name}: {link}")
        if path.suffix == ".csv":
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(reader(stream))
            check(len(rows) > 1, f"Empty table in {name}")
            for i, row in enumerate(rows, 1):
                check(len(row) == len(rows[0]), f"Unexpected field count in {name}, line {i}")
                if "worksheet-" in name:
                    check(all(s.strip() for s in row), f"Blank checkpoint response in {name}")
        if path.suffix in (".xlsx", ".docx", ".pptx"):
            with ZipFile(path) as office:
                check(office.testzip() is None, f"Corrupt archive {name}")
                parts = office.namelist()
                check(not any("vbaProject" in part for part in parts), f"Unexpected macro in {name}")
                for part in parts:
                    if part.endswith((".xml", ".rels")):
                        ET.fromstring(office.read(part))
                if path.suffix == ".pptx":
                    slides = [p for p in parts if re.fullmatch(r"ppt/slides/slide\d+\.xml", p)]
                    check(len(slides) == 5, "Expected five slides")
                if path.suffix == ".xlsx":
                    charts = [p for p in parts if re.search(r"/charts/chart\d+\.xml$", p)]
                    check(len(charts) == 3, "Expected three Excel charts")
                if path.suffix == ".docx":
                    body = "".join(ET.fromstring(office.read("word/document.xml")).itertext())
                    check("Write here" not in body, "Unfilled student workbook")
    for i in range(1, 7):
        check(f"checkpoints/worksheet-{i:02}.csv" in files, f"Missing checkpoint {i}")
    expected = {(c, w) for c in ("All", "Books", "Stationery", "Accessories")
                for w in ("All", "1", "2", "3", "4")}
    for log in ("Test/browser-results.csv", "Test/excel-results.csv"):
        cases = read_rows(log)
        passed = {(r["category"], r["week"].removeprefix("W")) for r in cases if r["result"] == "Pass"}
        check(len(cases) == len(expected) and passed == expected, f"Incomplete coverage in {log}")
    print(f"Verified {len(files)} files, local links, six worksheets, Office packages and filter logs.")


if __name__ == "__main__":
    verify_package()
