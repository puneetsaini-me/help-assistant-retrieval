"""A stand-in for the embedding service: same interface, no network.

`embed(text)` returns a unit vector. The real service is a model; this one hashes the words
of the text (lower-cased, without punctuation and common words) into a fixed number of
dimensions, so texts sharing words are close. Good enough to develop and test retrieval
against; don't tune anything to its quirks.
"""

import hashlib
import math
import re

DIMENSIONS = 256

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for", "from", "how",
    "i", "if", "in", "is", "it", "its", "my", "of", "on", "or", "our", "the", "their", "then",
    "this", "to", "we", "what", "when", "where", "which", "with", "you", "your",
}


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


def _bucket(word):
    return int(hashlib.sha256(word.encode()).hexdigest(), 16) % DIMENSIONS


def embed(text):
    vector = [0.0] * DIMENSIONS
    for word in words(text):
        vector[_bucket(word)] += 1.0
    norm = math.sqrt(sum(v * v for v in vector)) or 1.0
    return [v / norm for v in vector]


def similarity(a, b):
    """Cosine similarity of two unit vectors."""
    return sum(x * y for x, y in zip(a, b))
