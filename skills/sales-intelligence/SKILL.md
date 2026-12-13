---
name: sales-intelligence
domain: sales_intelligence
risk: medium
required_tools:
  - apollo
  - web_search
---

# Sales intelligence

## Provider selection
- Apollo: use the connected Apollo plugin or official API for authorized B2B company/contact enrichment.
- LinkedIn: use an authorized LinkedIn integration or user-provided/exported data. Otherwise use permitted public company pages and clearly label the reduced coverage.
- Justdial: use authorized access or permitted public business listings; follow site terms and applicable privacy requirements.
- Web search: use for independent corroboration and as a fallback when a specialist provider is unavailable.

## Output
Return account summary, ICP fit, buying signals, relevant stakeholders, verified contact fields, source URLs, confidence, and missing data. Distinguish sourced facts from inferred fit.

## Approval
Research and draft creation are read-only. Sending messages, connection requests, bulk exports to third-party systems, or CRM writes require explicit approval.
