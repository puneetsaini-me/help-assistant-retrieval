import unittest

import kb
from assistant import Assistant
from chunker import chunk_article
from llm import DONT_KNOW


class ChunkerTest(unittest.TestCase):
    def test_keeps_sentences_whole_and_headed_by_the_title(self):
        article = kb.ARTICLES[1]
        chunks = chunk_article(article)
        self.assertGreater(len(chunks), 1)
        for chunk in chunks:
            self.assertTrue(chunk.text.startswith(f"{article.title}: "))
            self.assertTrue(chunk.text.endswith("."))
        self.assertEqual(" ".join(c.text.split(": ", 1)[1] for c in chunks), article.body)


class AssistantTest(unittest.TestCase):
    def setUp(self):
        self.assistant = Assistant(kb.ARTICLES)

    def test_answers_from_an_article_and_cites_it(self):
        answer = self.assistant.ask("How do I export my data?", tenant="acme", version="v2")
        self.assertIn("acme-export", answer.text)
        self.assertIn("acme-export", answer.sources)

    def test_says_it_does_not_know_without_matching_articles(self):
        assistant = Assistant([])
        answer = assistant.ask("How do I export my data?", tenant="acme", version="v2")
        self.assertEqual(answer.text, DONT_KNOW)
        self.assertEqual(answer.sources, [])

    # The bug report's first case
    def test_answers_a_version_2_customer_from_version_2_articles(self):
        answer = self.assistant.ask("How do I reset my API key?", tenant="acme", version="v2")
        self.assertIn("acme-api-keys-v2", answer.text)
        self.assertNotIn("acme-api-keys-v1", answer.sources)

    def test_does_not_return_another_tenant_or_staff_articles(self):
        answer = self.assistant.ask(
            "How do I rotate customer API keys from the admin console?",
            tenant="globex",
            version="v2",
        )
        self.assertEqual(answer.text, DONT_KNOW)
        self.assertNotIn("globex-api-keys-internal", answer.sources)

    def test_does_not_return_articles_for_another_version(self):
        answer = self.assistant.ask(
            "How do I reset my API key?",
            tenant="acme",
            version="v3",
        )
        self.assertEqual(answer.text, DONT_KNOW)
        self.assertEqual(answer.sources, [])

    def test_does_not_return_archived_articles(self):
        answer = self.assistant.ask(
            "How do I set up single sign-on?",
            tenant="acme",
            version="v2",
        )
        self.assertIn("acme-sso", answer.sources)
        self.assertNotIn("acme-sso-old", answer.sources)


if __name__ == "__main__":
    unittest.main()
