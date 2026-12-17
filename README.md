# Week 3: Semantic Document Search Engine

Lexical vector search over eight fictional workshops. Mode: offline, Python 3, no external packages.

## Run
    python w3.py                                  # starter baseline
    python search_engine.py "python programming"  # search
    python run_evaluation.py                      # tests, writes evaluation.csv

Optional, not run for this submission:

    python -m pip install sentence-transformers
    python dense_search.py                        # downloads the model on first run

embeddings.py provides optional OpenAI and Gemini functions. It needs the packages, API keys and model names in environment variables.

## Design
- Title and description are vectorised as word counts; category and date are metadata.
- Common words are removed, results below cosine 0.15 are rejected, and the top 3 are returned.
- upsert replaces a record under the same ID; delete removes it. The index is held in memory.

The name says "semantic", but this baseline matches words, not meaning.

## Results
8 of 11 checks pass. The 3 failures are kept as evidence: synonym, paraphrase and misspelling queries share no exact word with the expected record. Details are in evaluation.csv.

## Learned embeddings comparison
Pending: dense_search.py has not been run, so no learned rankings are claimed. After running it, record the model (sentence-transformers/all-MiniLM-L6-v2), dimension and rankings here. Expected (to be verified): learned similarity helps with "overcome stage fright"; exact keywords may be preferable for a course code such as CS417. Lexical and learned vectors are never mixed.

## Bug report
- Smallest input: index only E1 "Exam timetable", then run `LocalIndex.search("cake", k=1)`.
- Expected: no result.
- Actual: E1 returned with score 0.0.
- Change: SearchEngine.search rejects scores below a threshold of 0.15 (w3.py is left as the starter).

## Limitations
- No synonym, spelling or word-form handling.
- The threshold was chosen for this tiny dataset and is not calibrated; the test queries are also few.
- "CS 417" with a space does not match "CS417".
- No persistence or access control.
