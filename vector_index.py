"""An in-memory vector index, with the same interface as the vector database it stands in for:
add vectors with a payload, and search for the nearest ones."""

from dataclasses import dataclass

from embeddings import similarity


@dataclass(frozen=True)
class Hit:
    score: float
    payload: object


class VectorIndex:
    def __init__(self):
        self._entries = []

    def add(self, vector, payload):
        self._entries.append((vector, payload))

    def search(self, vector, k):
        """The k entries nearest to the vector, nearest first."""
        scored = [Hit(similarity(vector, stored), payload) for stored, payload in self._entries]
        scored.sort(key=lambda hit: hit.score, reverse=True)
        return scored[:k]
