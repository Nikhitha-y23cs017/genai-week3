"""Semantic Document Search Engine: lexical baseline (standard library only)."""
import sys

from data import RECORDS, searchable_text
from w3 import cosine, vector

STOP_WORDS = set("a an and are can do for how i in is learn me my of on the to "
                 "use using want what when where with your".split())
THRESHOLD = 0.15


def terms(text):
    counts = vector(text)
    for word in STOP_WORDS:
        counts.pop(word, None)
    return counts


class SearchEngine:
    def __init__(self, records=()):
        self.records = {}
        self.version = 0
        for record in records:
            self.upsert(record)

    def upsert(self, record):
        self.records[record["id"]] = (dict(record), terms(searchable_text(record)))
        self.version += 1

    def delete(self, record_id):
        removed = self.records.pop(record_id, None) is not None
        self.version += removed
        return removed

    def search(self, query, k=3, category=None, threshold=THRESHOLD):
        """Return up to k (score, record) pairs scoring at least threshold."""
        q = terms(query)
        hits = [(cosine(q, v), r) for r, v in self.records.values()
                if category is None or r["category"] == category]
        hits = [h for h in hits if h[0] >= threshold]
        return sorted(hits, key=lambda h: (-h[0], h[1]["id"]))[:k]


def show(hits):
    if not hits:
        print("No relevant result.")
    for score, r in hits:
        print(f"{r['id']}  {score:.3f}  {r['title']} [{r['category']}, {r['date']}]")


if __name__ == "__main__":
    engine = SearchEngine(RECORDS)
    query = " ".join(sys.argv[1:]) or "python programming"
    print(f"Query: {query}")
    show(engine.search(query))
