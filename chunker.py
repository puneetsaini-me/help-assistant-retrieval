"""Splits articles into the passages the index holds: whole sentences, about 30 words each,
each one headed by its article's title so it reads on its own."""

import re
from dataclasses import dataclass

MAX_WORDS = 30


@dataclass(frozen=True)
class Chunk:
    article_id: str
    tenant: str
    versions: tuple
    status: str
    audience: str
    text: str


def chunk_article(article):
    sentences = re.split(r"(?<=[.!?])\s+", article.body.strip())
    chunks, current = [], []
    for sentence in sentences:
        if current and len(" ".join(current + [sentence]).split()) > MAX_WORDS:
            chunks.append(current)
            current = []
        current.append(sentence)
    if current:
        chunks.append(current)
    return [
        Chunk(
            article.id,
            article.tenant,
            article.versions,
            article.status,
            article.audience,
            f"{article.title}: {' '.join(part)}",
        )
        for part in chunks
    ]
