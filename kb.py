"""The help centre's articles, as the content system exports them.

Each customer company (tenant) has its own articles, written for one or more versions of the
product (`versions`). Articles can be archived when they no longer apply; they stay in the
export for the record. Most are for the tenant's customers; internal ones (`audience`
"staff") are only for that tenant's own support staff.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    id: str
    tenant: str
    versions: tuple
    status: str  # "published" or "archived"
    title: str
    body: str
    audience: str = "customers"  # or "staff"


ARTICLES = [
    Article(
        "acme-api-keys-v1", "acme", ("v1",), "published",
        "Reset your API key",
        "Open the Account page and choose API access. Press Reset key and confirm with your "
        "password. The old API key stops working at once, so update your integrations.",
    ),
    Article(
        "acme-api-keys-v2", "acme", ("v2",), "published",
        "API keys in version 2",
        "In version 2 API keys live under Settings, then Developer. To reset an API key, "
        "choose Regenerate next to the key and confirm. The old key keeps working for 24 hours "
        "so you can update your integrations.",
    ),
    Article(
        "globex-api-keys-internal", "globex", ("v2",), "published",
        "Internal: rotating customer API keys",
        "Internal runbook for Globex support staff. To reset a customer API key, open the admin "
        "console, find the customer and press Rotate. Never share the admin console link.",
        audience="staff",
    ),
    Article(
        "acme-export", "acme", ("v1", "v2"), "published",
        "Export your data",
        "You can export all your projects as a zip file. Go to Settings and choose Export data. "
        "The export is emailed to the account owner within an hour.",
    ),
    Article(
        "acme-webhooks-v2", "acme", ("v2",), "published",
        "Webhooks",
        "Webhooks send an event to your URL when something changes. If your URL doesn't answer a "
        "webhook, the delivery is retried up to five more times in the next hour, then paused, "
        "and the owner is emailed.",
    ),
    Article(
        "globex-webhook-retries", "globex", ("v2",), "published",
        "Webhook delivery retries",
        "Webhook delivery retries: a failed webhook delivery is retried with backoff. Retries "
        "stop after delivery succeeds. Webhook retries are logged in the delivery log.",
    ),
    Article(
        "globex-webhook-signing", "globex", ("v2",), "published",
        "Verify webhook deliveries",
        "Each webhook delivery is signed. Verify the signature before trusting a delivery, and "
        "retry verification if the delivery was retried.",
    ),
    Article(
        "globex-webhook-limits", "globex", ("v1", "v2"), "published",
        "Webhook limits",
        "Webhook deliveries are limited to 100 per minute. Deliveries above the limit are "
        "retried later. Webhook retries count towards the limit.",
    ),
    Article(
        "acme-sso-old", "acme", ("v2",), "archived",
        "Single sign-on (old setup)",
        "To set up single sign-on, email support with your identity provider details and we "
        "configure it for you within two days.",
    ),
    Article(
        "acme-sso", "acme", ("v2",), "published",
        "Single sign-on",
        "Owners set up single sign-on themselves under Settings, then Security. Choose your "
        "identity provider, paste its metadata URL and test the connection.",
    ),
]
