"""Optional learned-embedding search over the same eight records."""
from sentence_transformers import SentenceTransformer

from data import RECORDS, searchable_text
from run_evaluation import QUERIES

MODEL = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL, device="cpu")
vectors = model.encode([searchable_text(r) for r in RECORDS],
                       normalize_embeddings=True)
print(f"Model: {MODEL}, dimension: {vectors.shape[1]}")
for kind, query, expected in QUERIES:
    scores = vectors @ model.encode([query], normalize_embeddings=True)[0]
    top = scores.argsort()[::-1][:3]
    ranked = "; ".join(f"{RECORDS[i]['id']}={scores[i]:.3f}" for i in top)
    print(f"{kind}: {query} (expected {expected}) -> {ranked}")
