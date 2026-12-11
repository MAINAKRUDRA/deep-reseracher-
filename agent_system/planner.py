"""Simple planner with transparent matching and approval aggregation."""

from __future__ import annotations

from .models import AgentPlan, AgentRequest, PlannedStep, TaskDomain
from .policy import assess_skill
from .registry import SkillRegistry, ToolRegistry
from .router import route_request


class Planner:
    def __init__(self, skills: SkillRegistry, tools: ToolRegistry) -> None:
        self.skills = skills
        self.tools = tools

    def plan(self, request: AgentRequest) -> AgentPlan:
        domains = route_request(request)
        steps: list[PlannedStep] = []
        approval_reasons: list[str] = []
        for domain in domains:
            candidates = [s for s in self.skills.all() if s.domain == domain]
            if not candidates:
                continue
            # Prefer the most specific skill by keyword overlap; stable name tie-break.
            words = set(request.goal.lower().split())
            skill = max(
                candidates,
                key=lambda item: (len(words.intersection(item.keywords)), item.name),
            )
            tool_names = tuple(
                name for name in skill.required_tools if name in self.tools.available()
            )
            steps.append(PlannedStep(skill.name, request.goal, tool_names))
            decision = assess_skill(skill, request.goal)
            approval_reasons.extend(decision.reasons)
            if decision.requires_approval and not decision.reasons:
                approval_reasons.append(f"Approval required for {skill.name}")
        return AgentPlan(
            request=request,
            domains=domains,
            steps=tuple(steps),
            requires_approval=bool(approval_reasons),
            approval_reasons=tuple(dict.fromkeys(approval_reasons)),
        )
