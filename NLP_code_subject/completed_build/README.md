# NLP Interview Platform

A desktop AI mock-interview tool built around a **Natural Language
Processing** pipeline. The user picks a role, answers a series of
questions in free text, and the platform scores each answer using
several NLP techniques.

> This is the completed version of the original "Enterprise AI Interview
> Platform" prototype. The original program only checked for substring
> keyword matches and counted words. This version replaces that with a
> proper NLP pipeline (the focus of the assignment).

## Features

| Layer        | What it does                                                          |
|--------------|-----------------------------------------------------------------------|
| Tokeniser    | Lowercases, strips punctuation, preserves contractions.               |
| Stopwords    | Removes high-frequency, low-information words.                        |
| Stemmer      | Porter-style suffix stripping so "encapsulated" matches "encapsulation". |
| TF-IDF + cosine similarity | Compares the candidate's answer to a reference answer per question. |
| Sentiment    | Lexicon-based positive / negative polarity in `[-1, 1]`.              |
| Readability  | Flesch Reading Ease score.                                            |
| Filler check | Counts hedge words like "basically", "kind of", "stuff".              |

## Scoring (out of 100)

| Component | Weight | Source                                    |
|-----------|--------|-------------------------------------------|
| Technical | 40     | Fraction of expected keywords hit         |
| Semantic  | 30     | TF-IDF cosine similarity vs. reference    |
| Clarity   | 20     | Flesch reading ease                       |
| Delivery  | 10     | Word count and filler-word penalty        |

## Project layout

```
.
├── main.py            # Tk entry point
├── ui.py              # Tkinter UI showing every NLP metric
├── logic.py           # Per-session orchestration (InterviewEngine)
├── ai_engine.py       # Runs the NLP pipeline + scoring
├── nlp_utils.py       # The NLP module - heart of the project
├── scoring.py         # Component score calculations
├── recommendation.py  # Targets the weakest component
├── analytics.py       # Cross-session summary
├── database.py        # SQLite persistence
├── questions.py       # Questions, keywords, and reference answers
└── tests/
    └── test_nlp.py    # unittest coverage for the NLP module
```

## Running

```bash
python main.py
```

Requires Python 3.8+ and Tkinter (bundled with most Python installs).
**No third-party dependencies** - the NLP pipeline is implemented from
scratch with the standard library.

## Running the tests

```bash
python -m unittest discover -s tests
```

## Notes on the NLP design

* **Stemming over lemmatisation** - lemmatisation would need an external
  dictionary (e.g. NLTK's WordNet). A suffix-stripping stemmer keeps the
  project dependency-free and is more than enough to fix the original
  "substring match" bug.
* **TF-IDF on a 2-document corpus** - we compute TF-IDF using just the
  candidate's answer and the reference answer. Inverse document frequency
  with `+1` smoothing prevents zero divisions when a term appears in both.
* **Cosine similarity** - bounded in `[0, 1]`, so it maps cleanly into a
  scoring weight.
* **Flesch reading ease** - syllable counts are estimated with a vowel
  group heuristic; results are approximate but consistent.
