"""Starter lexical baseline from the course sheet."""
from collections import Counter
from math import sqrt
import re


def vector(text):
    return Counter(re.findall(r"[a-z0-9]+", text.lower()))


def cosine(a, b):
    dot = sum(value * b.get(key, 0) for key, value in a.items())
    norm = sqrt(sum(x*x for x in a.values()) * sum(x*x for x in b.values()))
    return dot / norm if norm else 0.0


class LocalIndex:
    def __init__(self):
        self.records = {}

    def upsert(self, record_id, text):
        self.records[record_id] = (text, vector(text))

    def delete(self, record_id):
        self.records.pop(record_id, None)

    def search(self, query, k=2):
        q = vector(query)
        scores = [(cosine(q, v), rid, text)
                  for rid, (text, v) in self.records.items()]
        return sorted(scores, key=lambda row: (-row[0], row[1]))[:k]


if __name__ == "__main__":
    index = LocalIndex()
    index.upsert("L1", "Library books loan return")
    index.upsert("E1", "Exam timetable registration")
    print(index.search("library books"))
    index.delete("L1")
    assert len(index.records) == 1
