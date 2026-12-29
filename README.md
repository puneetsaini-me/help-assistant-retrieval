# Help-centre assistant

The assistant that answers customers' questions from their help centre's articles (retrieval
plus a language model), with stand-ins for the embedding service and the model so it runs
and tests offline.

How to run (Python 3.10+, no dependencies): `python3 -m unittest`

On Windows, run the command above with `py` (or `python`) instead of `python3`.

| File | What it holds |
| --- | --- |
| `kb.py` | The articles, as the content system exports them: one tenant each, for some product versions, published or archived, for customers or staff |
| `chunker.py` | Splits articles into passages for the index |
| `embeddings.py` | Stand-in for the embedding service |
| `vector_index.py` | Stand-in for the vector database: add vectors with a payload, search for the nearest |
| `llm.py` | Stand-in for the language model: answers from the best-matching passage it's given |
| `assistant.py` | The assistant: retrieves passages, builds the prompt, answers and cites |
| `test_assistant.py` | Its tests |

Every customer company (tenant) has its own help centre. A customer only ever gets answers
from their own company's published articles for customers, for the version of the product
they use.
