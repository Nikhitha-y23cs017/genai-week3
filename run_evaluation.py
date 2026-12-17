"""Runs the queries and record operations, then writes evaluation.csv."""
import csv

from data import RECORDS
from search_engine import SearchEngine

# (type, query, expected first ID or None for rejection)
QUERIES = [
    ("exact", "Python Basics", "W01"),
    ("synonym", "overcome stage fright", "W03"),
    ("paraphrase", "create a website", "W02"),
    ("misspelling", "pyhton programing", "W01"),
    ("out-of-domain", "chocolate cake recipe", None),
    ("rare code", "CS417", "W07"),
    ("relevant", "SQL database queries", "W04"),
    ("relevant", "job interview resume", "W06"),
]


def fmt(hits):
    return "; ".join(f"{r['id']}={s:.3f}" for s, r in hits) or "no result"


def main():
    engine = SearchEngine(RECORDS)
    rows = []

    def record(test, expected, actual, ok):
        rows.append([test, expected, actual, "PASS" if ok else "FAIL"])

    for kind, query, expected in QUERIES:
        hits = engine.search(query)
        first = hits[0][1]["id"] if hits else None
        record(f"{kind}: {query}", expected or "no result", fmt(hits), first == expected)

    updated = dict(RECORDS[7], title="Drone Photography",
                   description="Capture aerial images with a drone.")
    engine.upsert(updated)
    hits = engine.search("aerial drone")
    record("upsert W08", "W08 first, 8 records",
           f"{fmt(hits)}, {len(engine.records)} records",
           bool(hits) and hits[0][1]["id"] == "W08" and len(engine.records) == 8)

    engine.delete("W08")
    hits = engine.search("aerial drone")
    record("delete W08", "no result, 7 records",
           f"{fmt(hits)}, {len(engine.records)} records",
           not hits and len(engine.records) == 7)

    hits = engine.search("")
    record("zero vector (empty query)", "no result", fmt(hits), not hits)

    with open("evaluation.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["test", "expected", "actual", "status"])
        writer.writerows(rows)
    for row in rows:
        print(" | ".join(row))


if __name__ == "__main__":
    main()
