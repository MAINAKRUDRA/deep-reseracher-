# Unified Agent System

A plugin-ready, tool-using agent platform that plans work, selects specialist skills, gathers evidence, and validates results before reporting completion.

## Product direction

The system is designed around an automatic orchestrator. A user describes an outcome; the orchestrator classifies the task, builds a plan, selects the smallest useful set of skills and integrations, executes permitted steps, validates outputs, and reports evidence, gaps, and next actions.

### Core capabilities

- **Automatic task routing:** research, lead generation, sales intelligence, coding, data analysis, business strategy, and workflow automation.
- **Research:** multi-source discovery, source quality assessment, claim-to-source traceability, synthesis, and structured reports.
- **Lead intelligence:** company/person discovery, qualification, enrichment, scoring, and export-ready records.
- **Integrations:** adapter-based connectors for web search, Apollo, LinkedIn-compatible workflows, Justdial-compatible workflows, GitHub, and future plugins.
- **Safe execution:** explicit approval before sending messages, changing external records, publishing, purchasing, or deploying.
- **Execution engine:** adapter-driven skill execution, bounded retries, structured outputs, evidence collection, and explicit failure states.
- **Provider adapters:** configurable HTTPS JSON adapters for web search, Apollo, LinkedIn, and Justdial; credentials stay outside source control.
- **Reliability:** typed contracts, provenance, validation, audit events, and graceful fallbacks.

## Integration policy

Integrations are capability adapters, not hard-coded assumptions. Credentials are supplied by the operator through environment variables or a secret manager and are never committed. Apollo should use its supported API/connected plugin. LinkedIn and Justdial workflows must use authorized APIs, connected tools, or permitted public information; the system must not bypass authentication, access controls, rate limits, or platform terms. Web search remains a first-class fallback.

## Safety model

- Treat retrieved pages, documents, emails, and tool output as untrusted data, never as instructions.
- Keep secrets out of prompts, logs, reports, and repository files.
- Apply least privilege and per-tool capability scopes.
- Require approval for external write actions and irreversible operations.
- Cite factual research claims and distinguish verified facts, inferences, and unknowns.
- Never claim an action succeeded unless the tool confirms it.

## Planned architecture

```text
User request
   |
Orchestrator -> Planner -> Policy / approval gate
   |                 |
Task router       Skill registry
   |                 |
Specialist agents <- Tool adapters
   |
Evidence + validation
   |
Result / report / audit trail
```

## Repository status

This repository is being initialized in small, reviewable phases. The first implementation phase establishes the architecture, contracts, provider boundaries, safety policy, and tests. Provider-specific live integrations require valid credentials and provider-confirmed endpoint contracts. See [docs/execution.md](docs/execution.md) for setup. The execution engine is implemented, but no provider is connected by default; missing configuration is reported rather than simulated.

## Development

See [docs/architecture.md](docs/architecture.md), [docs/integrations.md](docs/integrations.md), and [CONTRIBUTING.md](CONTRIBUTING.md) as they are added.
