"""The help-centre assistant: answers a customer's question from their help centre's
articles, citing them."""

from dataclasses import dataclass

import llm
from chunker import chunk_article
from embeddings import embed
from vector_index import VectorIndex

PROMPT = """You answer customers' questions about our product from the help centre articles
below. Only use these articles. If they don't answer the question, say you don't know.

{passages}

Question: {question}
"""


@dataclass(frozen=True)
class Answer:
    text: str
    # The articles the answer was given from, by id
    sources: list


class Assistant:
    def __init__(self, articles, k=3, complete=llm.complete):
        self.k = k
        self.complete = complete
        self.index = VectorIndex()
        for article in articles:
            for chunk in chunk_article(article):
                self.index.add(embed(chunk.text), chunk)

    def ask(self, question, tenant, version):
        """Answers a question from a customer of `tenant`, who uses `version` of the product."""
        hits = self.index.search(
            embed(question),
            self.k,
            filter_fn=lambda chunk: (
                chunk.tenant == tenant
                and version in chunk.versions
                and chunk.status == "published"
                and chunk.audience == "customers"
            ),
        )
        passages = "\n".join(f"[{i}] ({hit.payload.article_id}) {hit.payload.text}" for i, hit in enumerate(hits, 1))
        text = self.complete(PROMPT.format(passages=passages, question=question))
        return Answer(text=text, sources=[hit.payload.article_id for hit in hits])
