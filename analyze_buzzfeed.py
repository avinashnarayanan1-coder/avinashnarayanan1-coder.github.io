"""Reproduce descriptive statistics from the supplied top-20 dashboard sample.
Uses standard-library Python only. Format labels are editorial codes inferred
from headlines, not BuzzFeed metadata. No predictive or causal claims."""
import csv, statistics
from pathlib import Path
with (Path(__file__).parent / "buzzfeed-analysis-data.csv").open() as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["views"], r["comments"] = int(r["views"]), int(r["comments"])
print("Sample:", len(rows), "posts")
print("Approximate views:", sum(r["views"] for r in rows))
print("Reported comments:", sum(r["comments"] for r in rows))
print("Median views:", statistics.median(r["views"] for r in rows))
for fmt in sorted({r["format"] for r in rows}):
    a = [r for r in rows if r["format"] == fmt]
    v, c = sum(r["views"] for r in a), sum(r["comments"] for r in a)
    print(fmt, "n=", len(a), "median views=", statistics.median(r["views"] for r in a),
          "comments=", c, "comments / 1k pageviews=", round(1000*c/v, 3))
print("Pearson r (exploratory, selected sample):",
      round(statistics.correlation([r["views"] for r in rows], [r["comments"] for r in rows]), 3))
