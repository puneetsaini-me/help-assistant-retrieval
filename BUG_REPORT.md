# The assistant answers from the wrong articles

**Reported by:** Dana (Support lead)
**Where:** Help-centre assistant, Acme's help centre

Acme moved its customers to version 2 last month. Since then we've had complaints:

1. "How do I reset my API key?" gets the version 1 steps (the Account page, "Reset key"),
   which don't exist in version 2.
2. A customer was told how to "rotate keys from the admin console". That's from Globex's
   internal support runbook. Another customer company's internal article, shown to Acme!
3. "How many times are failed webhook deliveries retried?" got an answer about a limit of
   100 deliveries per minute. Our Webhooks article says five more attempts in an hour.
4. Someone was told to email us to set up single sign-on. We stopped doing that: owners set
   it up themselves now.

We tried telling the model to "only use version 2 articles" in the prompt; it didn't help.

There's a failing test for the first one in `test_assistant.py`.
