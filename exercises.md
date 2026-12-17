# Week 3 Exercises

## 1. Lexical vs semantic match
Paraphrases: "create a website" and "overcome stage fright". A semantic model would be expected to link them to Web Design Studio and Public Speaking Lab. The lexical baseline needs shared words ("website" is not "web" or "pages"), so it misses them. See evaluation.csv. The semantic expectation is a prediction until dense_search.py is run.

## 2. Vector space (query q = (1,0))
    y
    1 | C(0,1)   B(1,1)
    0 +--------- q(1,0) ----------------- A(5,0)  -> x

| Point | Cosine | Euclidean distance |
|---|---|---|
| A (5,0) | 1.000 | 4.000 |
| B (1,1) | 0.707 | 1.000 |
| C (0,1) | 0.000 | 1.414 |

Cosine picks A (same direction). Euclidean picks B (shortest distance).

## 3. Pseudocode
    index(records, provider, model):
        meta = {provider, model, dimension: none, version: 1}
        for r in records:
            v = embed(provider, model, r.title + r.description, task=document)
            meta.dimension = meta.dimension or len(v)
            require len(v) == meta.dimension
            store(r.id, v, r.text, r.category, r.date)
        save(meta)

    query(text):
        meta = load_meta()
        q = embed(meta.provider, meta.model, text, task=query)
        require len(q) == meta.dimension
        return top_k(cosine(q, each stored vector), above threshold)

Use task types only if the chosen model supports them.

## 4. Cosine by hand
(1,0) vs (1,1): 1 / (1 x sqrt 2) = 0.7071. (1,0) vs (0,1): 0 / (1 x 1) = 0.

## 5. Three relevant queries and one unrelated
"Python Basics", "SQL database queries" and "job interview resume" should be displayed. "chocolate cake recipe" should not. Scores are in evaluation.csv.

## 6. Record fields
Vectorised: title, description. Metadata: id, category, date (used for identity and filtering). Original text is kept so the index can be rebuilt.

## 7. Insert, replace, delete
| Step | Size | Result of query "drone" |
|---|---|---|
| insert A "camera walk", B "python class" | 2 | none |
| replace A with "drone camera" | 2 | A |
| delete A | 1 | none |

## 8. FAISS, ChromaDB, Pinecone
| Option | What it is | 30 records, offline | Large hosted app |
|---|---|---|---|
| Python list/dict | exact search | Good choice | Too slow, no persistence |
| FAISS | similarity index library | Optional | Needs your own storage and metadata layer |
| ChromaDB | vector store with metadata | Good if persistence is needed | Possible, depends on deployment |
| Pinecone | hosted service | Needs account and network | Good if managed hosting and cost are acceptable |

Migration condition: move off the in-memory index when measured query latency misses the target, data must survive restarts, or several users or servers must share the index.
