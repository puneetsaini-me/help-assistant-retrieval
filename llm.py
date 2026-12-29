"""A stand-in for the language model, for developing and testing without calling it.

`complete(prompt)` reads the numbered passages in the prompt (lines like `[1] (article-id)
text`) and its `Question:` line, answers from the passage that best matches the question, and
says which article it came from. With no passage that matches, it
says it doesn't know. Like the real model, it trusts the passages it's given: it can't tell
an outdated or someone else's article from the right one.
"""

import re

from embeddings import words

DONT_KNOW = "I don't know. Please contact support."


def complete(prompt):
    question = re.search(r"^Question: (.*)$", prompt, re.MULTILINE)
    passages = re.findall(r"^\[\d+\] \(([^)]+)\) (.*)$", prompt, re.MULTILINE)
    asked = set(words(question.group(1))) if question else set()
    best, best_overlap = None, 0
    for article_id, text in passages:
        overlap = len(asked & set(words(text)))
        if overlap > best_overlap:
            best, best_overlap = (article_id, text), overlap
    if not best:
        return DONT_KNOW
    article_id, text = best
    return f"According to {article_id}: {text}"
