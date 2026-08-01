# ================= NLP UTILITIES =================
# Core NLP module for the AI Interview Platform.
#
# This is the heart of the project. It implements the NLP techniques the
# interviewer uses to evaluate a candidate's free-text answer:
#
#   1. Tokenisation             - split raw text into clean word tokens
#   2. Stopword removal         - drop low-information words ("the", "is"...)
#   3. Stemming                 - reduce words to a common root so that
#                                 "secure", "secured", "securing" all match
#                                 the keyword "secure"
#   4. TF-IDF + cosine          - measure semantic overlap between the
#      similarity                 candidate's answer and a reference answer
#   5. Sentiment analysis       - lexicon based positive/negative score
#   6. Readability (Flesch)     - approximate reading ease of the answer
#   7. Filler-word detection    - count vague "um / kind of / basically"
#
# Everything is implemented in pure Python with the standard library so
# that the project runs anywhere without installing NLTK / sklearn. The
# techniques themselves mirror the textbook NLP pipeline.

import math
import re
from collections import Counter


# ---------- Stopwords ----------
# Short, classic English stop-list. These words carry little meaning on
# their own so we remove them before scoring.
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "so", "of", "to",
    "in", "on", "at", "by", "for", "with", "as", "is", "are", "was", "were",
    "be", "been", "being", "am", "it", "its", "this", "that", "these",
    "those", "i", "you", "he", "she", "we", "they", "them", "his", "her",
    "their", "our", "my", "me", "us", "do", "does", "did", "have", "has",
    "had", "will", "would", "can", "could", "should", "shall", "may",
    "might", "must", "not", "no", "yes", "from", "into", "about", "than",
    "such", "which", "who", "whom", "what", "when", "where", "why", "how",
}


# ---------- Filler / hedge words ----------
# Spoken / weak language. Penalised lightly so good answers still score.
FILLERS = {
    "um", "uh", "er", "ah", "like", "basically", "literally", "obviously",
    "kinda", "sorta", "stuff", "things", "whatever", "maybe", "probably",
    "sometimes", "actually", "really", "very",
}


# ---------- Sentiment lexicon ----------
# Tiny lexicon, but enough to spot confident vs. uncertain phrasing.
POSITIVE_WORDS = {
    "good", "great", "excellent", "strong", "secure", "efficient", "robust",
    "clear", "clean", "accurate", "reliable", "scalable", "fast", "safe",
    "effective", "valuable", "useful", "important", "successful", "well",
}
NEGATIVE_WORDS = {
    "bad", "weak", "slow", "broken", "wrong", "insecure", "unreliable",
    "fail", "failed", "failure", "poor", "messy", "buggy", "vulnerable",
    "dangerous", "unsafe", "difficult", "hard", "confusing",
}


# ---------- Tokenisation ----------

_WORD_RE = re.compile(r"[a-z']+")


def tokenize(text):
    """Lowercase the text and return a list of word tokens.

    Punctuation is discarded. Contractions ("don't") are kept as a single
    token because removing the apostrophe would conflate "we'll" and "well".
    """
    return _WORD_RE.findall(text.lower())


def sentences(text):
    """Split into sentences using punctuation as the delimiter."""
    parts = re.split(r"[.!?]+", text)
    return [p.strip() for p in parts if p.strip()]


# ---------- Stemming ----------
#
# A small set of Porter-style suffix rules. Not a full Porter stemmer, but
# it collapses the inflections we actually care about for interview answers
# ("encapsulation" -> "encapsul", "queries" -> "queri", "running" -> "run").

# Porter-style "transform" rules applied first: ending -> replacement.
_REPLACE_RULES = [
    ("ies", "i"),
    ("ied", "i"),
]

# Plain "strip" suffixes, ordered longest-first so we are greedy.
_SUFFIXES = [
    "ational", "tional", "ization", "ousness", "iveness", "fulness",
    "ation", "ities", "ments", "ement", "ated", "ness", "ence", "ance",
    "ing", "ily", "ful", "ous", "ive", "ize", "ate",
    "ed", "es", "ly", "er", "or", "al", "s",
]


def stem(word):
    """Return a crude stem of *word*.

    Two passes:
      1. Apply Porter-style replace rules ("queries" -> "queri").
      2. Strip a known suffix if at least three characters remain.
    """
    if len(word) <= 3:
        return word
    for ending, replacement in _REPLACE_RULES:
        if word.endswith(ending) and len(word) - len(ending) >= 3:
            return word[: -len(ending)] + replacement
    for suf in _SUFFIXES:
        if not word.endswith(suf) or len(word) - len(suf) < 3:
            continue
        # Porter rule: don't strip a trailing "s" that follows another "s"
        # ("class" must stay "class", not "clas").
        if suf == "s" and word[-2] == "s":
            continue
        return word[: -len(suf)]
    return word


def normalise(text):
    """Tokenise, drop stopwords, and stem - the standard NLP front end."""
    return [stem(t) for t in tokenize(text) if t not in STOPWORDS]


# ---------- Keyword matching ----------

def keyword_hits(answer, keywords):
    """Return the keywords that appear in *answer* after stemming.

    Unlike a naive ``keyword in answer`` substring check, this handles
    inflections: the keyword "encapsulation" matches "encapsulated", and
    "query" matches "queries". This is the single most important upgrade
    over the original code.
    """
    answer_stems = set(stem(t) for t in tokenize(answer))
    hits = []
    for kw in keywords:
        kw_stem = stem(kw.lower())
        if kw_stem in answer_stems:
            hits.append(kw)
    return hits


# ---------- TF-IDF + cosine similarity ----------
#
# Given the candidate's answer and a single reference answer we build a
# two-document corpus, compute TF-IDF vectors, and return the cosine
# similarity. The result lives in [0, 1] and is the project's "semantic
# similarity" score.

def _term_freq(tokens):
    counts = Counter(tokens)
    total = sum(counts.values()) or 1
    return {t: c / total for t, c in counts.items()}


def _inverse_doc_freq(documents):
    n = len(documents)
    df = Counter()
    for doc in documents:
        for term in set(doc):
            df[term] += 1
    # +1 smoothing avoids div-by-zero and log(0).
    return {term: math.log((n + 1) / (count + 1)) + 1 for term, count in df.items()}


def _tfidf(tokens, idf):
    tf = _term_freq(tokens)
    return {t: f * idf.get(t, 0.0) for t, f in tf.items()}


def _cosine(vec_a, vec_b):
    shared = set(vec_a) & set(vec_b)
    dot = sum(vec_a[t] * vec_b[t] for t in shared)
    mag_a = math.sqrt(sum(v * v for v in vec_a.values()))
    mag_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


def semantic_similarity(answer, reference):
    """Cosine similarity of TF-IDF vectors for *answer* vs *reference*."""
    a = normalise(answer)
    r = normalise(reference)
    if not a or not r:
        return 0.0
    idf = _inverse_doc_freq([a, r])
    return _cosine(_tfidf(a, idf), _tfidf(r, idf))


# ---------- Sentiment ----------

def sentiment(text):
    """Return a dict with positive / negative / polarity in [-1, 1]."""
    tokens = tokenize(text)
    if not tokens:
        return {"positive": 0, "negative": 0, "polarity": 0.0}
    pos = sum(1 for t in tokens if t in POSITIVE_WORDS)
    neg = sum(1 for t in tokens if t in NEGATIVE_WORDS)
    polarity = (pos - neg) / len(tokens)
    return {"positive": pos, "negative": neg, "polarity": polarity}


# ---------- Readability ----------

_VOWELS = "aeiouy"


def _count_syllables(word):
    """Approximate syllable count using a vowel-group heuristic."""
    word = word.lower()
    if not word:
        return 0
    count, prev_was_vowel = 0, False
    for ch in word:
        is_vowel = ch in _VOWELS
        if is_vowel and not prev_was_vowel:
            count += 1
        prev_was_vowel = is_vowel
    if word.endswith("e") and count > 1:
        count -= 1
    return max(count, 1)


def readability(text):
    """Flesch Reading Ease. Higher = easier to read.

    Returns 0 for empty input. Typical answers fall in the 30-80 range.
    """
    sents = sentences(text)
    words = tokenize(text)
    if not sents or not words:
        return 0.0
    syllables = sum(_count_syllables(w) for w in words)
    asl = len(words) / len(sents)
    asw = syllables / len(words)
    return round(206.835 - 1.015 * asl - 84.6 * asw, 2)


# ---------- Filler-word detection ----------

def filler_count(text):
    """Number of vague / hedge words in the answer."""
    return sum(1 for t in tokenize(text) if t in FILLERS)
