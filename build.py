"""Generate a portable static site and flat dataset from dated observations."""

import csv
import io
import json
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent


def build(out):
    out.mkdir(exist_ok=True, parents=True)
    records = []
    for file in sorted((ROOT / "data").glob("*.json")):
        day = date.fromisoformat(file.stem).isoformat()
        seen = set()
        for row in json.loads(file.read_text()):
            key = (row["provider"], row["tier"])
            if (
                key in seen
                or type(row["micros"]) != int
                or not 0 < row["micros"] <= 100000000
                or set(row) != {"provider", "tier", "micros", "source", "terms"}
            ):
                raise ValueError(file)
            if (
                any(
                    not isinstance(x, str) or not x.strip() or x.lstrip()[0] in "=+-@"
                    for x in (*key, row["terms"])
                )
                or not row["source"].startswith("https://")
                or not urlsplit(row["source"]).hostname
            ):
                raise ValueError(file)
            seen.add(key)
            records.append(
                {
                    "date": day,
                    "model": "MiniMax H3",
                    "resolution": "768p",
                    "currency": "USD",
                    "unit": "output_second",
                    "reference_video": False,
                    **row,
                }
            )
        if not seen:
            raise ValueError(file)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=records[0].keys())
    w.writeheader()
    w.writerows(records)
    (out / "prices.csv").write_text(buf.getvalue())
    data = json.dumps(records, ensure_ascii=False)
    (out / "prices.json").write_text(data)
    html = (
        (ROOT / "page.html")
        .read_text()
        .replace("/*DATA*/", data.replace("<", "\\u003c"))
    )
    (out / "index.html").write_text(html)
    shutil.copyfile(ROOT / "space.md", out / "README.md")


if __name__ == "__main__":
    build(ROOT / "dist")
