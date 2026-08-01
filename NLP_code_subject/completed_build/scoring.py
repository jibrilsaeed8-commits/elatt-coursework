# ================= SCORING SYSTEM =================
# Combines the raw NLP signals from nlp_utils into a single score.
#
# Score is out of 100 and broken into four components:
#     - Technical  (40 pts)  keyword coverage of the question
#     - Semantic   (30 pts)  cosine similarity vs. the reference answer
#     - Clarity    (20 pts)  Flesch reading ease, capped
#     - Delivery   (10 pts)  answer length minus filler words
#
# Each helper is small so the breakdown is easy to read in the UI.


# ---------- Technical: how many target keywords were hit ----------

def technical_score(hits, total_keywords):
    """Fraction of expected keywords found, scaled to 40."""
    if total_keywords == 0:
        return 0
    return round((len(hits) / total_keywords) * 40)


# ---------- Semantic: TF-IDF cosine similarity ----------

def semantic_score(similarity):
    """*similarity* is in [0, 1]; scale to 30."""
    return round(similarity * 30)


# ---------- Clarity: readability ----------

def clarity_score(flesch):
    """Map Flesch reading ease into [0, 20].

    A score of 60 is considered "plain English"; we award full marks at
    or above that point and scale linearly below it.
    """
    if flesch <= 0:
        return 0
    if flesch >= 60:
        return 20
    return round((flesch / 60) * 20)


# ---------- Delivery: enough words, not too many fillers ----------

def delivery_score(word_count, fillers):
    """Reward answers in the 20-80 word range, penalise filler words."""
    if word_count == 0:
        return 0
    if word_count < 10:
        base = 3
    elif word_count < 20:
        base = 6
    elif word_count <= 80:
        base = 10
    else:
        # Over-long answers lose a couple of points.
        base = 8
    return max(0, base - fillers)


# ---------- Total ----------

def total_score(parts):
    """Sum the four components, capped at 100."""
    return min(100, parts["technical"] + parts["semantic"]
               + parts["clarity"] + parts["delivery"])
