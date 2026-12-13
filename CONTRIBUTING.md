# Contributing

1. Use Python 3.11 or newer.
2. Create a focused branch and add tests for behavior changes.
3. Keep provider integrations behind adapters; never hard-code credentials.
4. Keep external write actions approval-gated.
5. Run `python -m pytest` and `ruff check .` before submitting changes.
6. Document provider scopes, environment variables, rate limits, and failure behavior.

## Current limitation

The starter orchestrator performs routing and planning only. Live execution requires concrete, authorized adapters and skill executors; do not claim a connector works until it has been tested with valid credentials.
