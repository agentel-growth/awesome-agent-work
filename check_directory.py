"""Run python3 check_directory.py before submitting a change. No network needed."""
import csv
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree

root = Path(__file__).resolve().parent


def rows(name):
    with (root / name).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        result = list(reader)
    assert result and len({r["Project"] for r in result}) == len(result), name
    for r in result:
        assert None not in r and all(v and v.strip() for v in r.values()), r
        assert r["Source"].startswith("https://"), r
    return result


catalog = rows("resources.csv")
evidence = rows("evidence.csv")
readme = (root / "README.md").read_text(encoding="utf-8")
note = (root / "EVIDENCE.md").read_text(encoding="utf-8")
chart = " ".join(ElementTree.parse(root / "coverage.svg").getroot().itertext())
assert len(set(r["Source"] for r in catalog)) == len(catalog)
assert f"{len(catalog)} resources" in chart and f"{len(catalog)} resources" in readme
for category, count in Counter(r["Category"] for r in catalog).items():
    assert f"{category} · {count}" in chart, category
for r in catalog:
    assert f"**[{r['Project']}]({r['Source']})**" in readme, r["Project"]
for r in evidence:
    assert r["Project"] in {x["Project"] for x in catalog}, r
    assert f"[{r['Project']}]({r['Source']})" in note, r
    date.fromisoformat(r["Checked UTC"])
print(f"{len(catalog)} resources and {len(evidence)} evidence rows checked.")
