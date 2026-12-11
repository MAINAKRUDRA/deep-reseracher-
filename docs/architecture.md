# Architecture

## Execution lifecycle

1. Normalize the user's goal and constraints into an `AgentRequest`.
2. Route to one or more domains.
3. Select the best matching skill for each domain.
4. Resolve required capabilities against registered tool adapters.
5. Evaluate risk and pause for approval when a plan may cause external side effects.
6. Execute only through explicit skill executors and adapters.
7. Validate output, attach evidence, and return a structured result.

## Extension points

- `SkillRegistry`: domain-specific skill specifications.
- `ToolRegistry`: provider adapters implementing the `ToolAdapter` protocol.
- `Planner`: replaceable deterministic planner; future model-backed planners must preserve contracts and policy checks.
- `AgentOrchestrator`: top-level lifecycle and execution boundary.

The initial release intentionally generates plans instead of pretending provider integrations are live. Add provider adapters and tested skill executors incrementally.
