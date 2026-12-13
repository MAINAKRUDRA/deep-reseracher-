# Execution engine and provider setup

The orchestrator executes planned steps through registered adapters. It passes the goal,
objective, context, and constraints to the selected capability; collects structured output,
evidence, and warnings; and reports failures without claiming success. Retries are bounded
to 1–5 attempts (default 2).

## Configure providers

Copy .env.example to a private environment file or configure values in a secret manager.
Never commit credentials. Provider URLs must be HTTPS endpoints for official APIs or
authorized gateways. The generic adapter posts JSON to a path derived from the capability
(for example, company_search maps to company/search). Confirm the endpoint contract with
the provider before enabling it.

- Web search: WEB_SEARCH_API_URL, WEB_SEARCH_API_KEY
- Apollo: APOLLO_API_URL, APOLLO_API_KEY
- LinkedIn: LINKEDIN_API_URL, LINKEDIN_API_TOKEN
- Justdial: JUSTDIAL_API_URL, JUSTDIAL_API_TOKEN

Call AgentOrchestrator.register_configured_providers() after setting environment values.
Only providers with both URL and credential are registered. The library does not invent
provider endpoints or bypass platform access controls. LinkedIn and Justdial use is
limited to authorized APIs or permitted public data.

## Execute

Create AgentOrchestrator, register configured adapters, and call run(request). Read-only
steps can execute directly. Requests classified as external writes return
approval_required; call run(request, approved=True) only after the operator explicitly
approves that exact action. Approval must not be inferred from a previous request.

Missing adapters or credentials are reported as needs_configuration, never as successful
execution. HttpJsonAdapter is a configurable transport, not proof that a provider account
or API is connected.
