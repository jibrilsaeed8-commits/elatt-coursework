# Unit tests for the NLP utility module. Run with:  python -m unittest discover

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nlp_utils import (  # noqa: E402
    filler_count,
    keyword_hits,
    normalise,
    readability,
    semantic_similarity,
    sentiment,
    stem,
    tokenize,
)


class TestTokeniser(unittest.TestCase):

    def test_lowercases_and_strips_punctuation(self):
        self.assertEqual(tokenize("Hello, World!"), ["hello", "world"])

    def test_keeps_contractions(self):
        self.assertIn("don't", tokenize("I don't know."))


class TestStemmer(unittest.TestCase):

    def test_strips_common_suffix(self):
        self.assertEqual(stem("running"), "runn")
        self.assertEqual(stem("queries"), "queri")
        self.assertEqual(stem("encapsulation"), "encapsul")

    def test_short_words_unchanged(self):
        self.assertEqual(stem("the"), "the")


class TestKeywordMatching(unittest.TestCase):

    def test_matches_inflected_forms(self):
        hits = keyword_hits("Data is encapsulated within objects.",
                            ["encapsulation", "object", "polymorphism"])
        self.assertIn("encapsulation", hits)
        self.assertIn("object", hits)
        self.assertNotIn("polymorphism", hits)


class TestSimilarity(unittest.TestCase):

    def test_high_similarity_for_paraphrase(self):
        ref = "Phishing is a deceptive email attack to steal credentials."
        ans = "Phishing is a fraudulent email that tries to steal credentials."
        self.assertGreater(semantic_similarity(ans, ref), 0.3)

    def test_low_similarity_for_unrelated_text(self):
        ref = "Phishing is an email attack."
        ans = "I like to play football on weekends."
        self.assertLess(semantic_similarity(ans, ref), 0.1)


class TestSentiment(unittest.TestCase):

    def test_positive_polarity(self):
        self.assertGreater(sentiment("strong secure efficient code")["polarity"], 0)

    def test_negative_polarity(self):
        self.assertLess(sentiment("weak broken insecure system")["polarity"], 0)


class TestReadability(unittest.TestCase):

    def test_returns_zero_for_empty(self):
        self.assertEqual(readability(""), 0.0)

    def test_returns_positive_for_normal_text(self):
        text = "Cats are nice. Dogs are nice too."
        self.assertGreater(readability(text), 0)


class TestFillers(unittest.TestCase):

    def test_counts_hedge_words(self):
        self.assertEqual(filler_count("It is basically like, you know, stuff."), 3)


class TestNormalise(unittest.TestCase):

    def test_removes_stopwords_and_stems(self):
        result = normalise("The cats are running.")
        # 'the' and 'are' are stopwords, the rest should be stemmed.
        self.assertNotIn("the", result)
        self.assertNotIn("are", result)
        self.assertIn("cat", result)


if __name__ == "__main__":
    unittest.main()
