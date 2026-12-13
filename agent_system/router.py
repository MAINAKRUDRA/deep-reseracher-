"""Deterministic baseline router; an LLM planner can implement the same interface."""

from __future__ import annotations

from .models import AgentRequest, TaskDomain


KEYWORDS: dict[TaskDomain, tuple[str, ...]] = {
    TaskDomain.RESEARCH: ("research", "investigate", "compare", "sources", "report"),
    TaskDomain.LEAD_GENERATION: ("leads", "prospects", "find companies", "decision makers"),
    TaskDomain.SALES_INTELLIGENCE: ("apollo", "linkedin", "justdial", "sales", "outreach", "icp"),
    TaskDomain.CODING: ("code", "repo", "github", "debug", "implement", "test"),
    TaskDomain.DATA_ANALYSIS: ("dataset", "analyse", "analyze", "csv", "metrics", "forecast"),
    TaskDomain.BUSINESS_STRATEGY: ("strategy", "market", "competitor", "pricing", "business plan"),
    TaskDomain.AUTOMATION: ("automate", "workflow", "integrate", "schedule", "pipeline"),
}


def route_request(request: AgentRequest) -> tuple[TaskDomain, ...]:
    if request.requested_domains:
        return request.requested_domains
    text = request.goal.lower()
    ranked = [
        (sum(1 for word in words if word in text), domain)
        for domain, words in KEYWORDS.items()
    ]
    matches = [domain for score, domain in sorted(ranked, reverse=True) if score]
    return tuple(matches[:3]) or (TaskDomain.GENERAL,)
