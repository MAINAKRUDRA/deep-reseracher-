---
name: provider-selection
domain: automation
risk: low
---

# Automatic provider and tool selection

1. Convert the user goal into required capabilities, not a preferred vendor list.
2. Check which adapters are connected, enabled, authorized, and within scope.
3. Prefer the most direct, authoritative provider for each field.
4. Use a second independent source to corroborate important claims.
5. If a provider is missing, rate-limited, or unauthorized, fall back to an approved alternative and disclose the substitution.
6. Never claim a provider was queried unless an adapter confirms execution.
7. Keep all write-capable actions disabled until the approval gate is satisfied.
