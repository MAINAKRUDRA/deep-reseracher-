# Integrations

## Provider strategy

- **Web search:** default research fallback; retain canonical URLs, retrieval dates, and source snippets.
- **Apollo:** use the official API or connected Apollo plugin. Store credentials in a secret manager / environment variables.
- **LinkedIn:** use authorized partner/API access or approved connected tooling. Do not scrape behind login, evade rate limits, or automate prohibited actions.
- **Justdial:** use authorized data access or permitted public business information. Respect site terms, robots directives, privacy, and rate limits.
- **GitHub:** use a least-privilege GitHub App or OAuth connection scoped to selected repositories.

## Adapter contract

Each adapter exposes a stable name and capability list and implements `run(action, payload)`. Return structured data with provenance. Raise typed exceptions for authentication, rate limiting, invalid input, and provider outages. Never log secrets or silently substitute fabricated results.

## Environment

Provider-specific environment variables should be documented alongside each adapter. No credentials belong in source control, test fixtures, prompts, or committed example files.
