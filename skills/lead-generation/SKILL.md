---
name: lead-discovery
domain: lead_generation
risk: medium
required_tools:
  - apollo
  - web_search
---

# Lead discovery and qualification

## Workflow
1. Clarify the target market, geography, company size, industry, buyer role, and exclusion criteria from the request.
2. Discover accounts through authorized Apollo access and corroborate material company details with public sources.
3. Identify only business-relevant decision-maker information needed for the stated purpose.
4. Normalize company names, domains, roles, locations, and source URLs.
5. Score fit transparently against the user's ICP; show the reason for every score.
6. Deduplicate by company domain and person identity; mark uncertain matches.
7. Return structured records with source provenance and a concise prioritization rationale.

## Guardrails
- Use official APIs, connected plugins, or otherwise authorized access.
- Do not bypass login controls, CAPTCHAs, paywalls, rate limits, or platform restrictions.
- Do not guess email addresses or personal contact details.
- Respect opt-outs, applicable privacy laws, and provider terms.
- Do not send outreach or modify a CRM without explicit approval.
