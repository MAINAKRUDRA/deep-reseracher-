"""Entry point for automatic routing and safe execution."""

from __future__ import annotations

from .models import AgentRequest, AgentResult, RiskLevel, SkillSpec, StepResult, TaskDomain
from .planner import Planner
from .registry import SkillRegistry, ToolRegistry


class AgentOrchestrator:
    def __init__(self, skills: SkillRegistry | None = None, tools: ToolRegistry | None = None):
        self.skills = skills or SkillRegistry()
        self.tools = tools or ToolRegistry()
        self._install_default_skills()
        self.planner = Planner(self.skills, self.tools)

    def _install_default_skills(self) -> None:
        defaults = (
            SkillSpec("deep-research", TaskDomain.RESEARCH,
                      "Multi-source research, evidence mapping, and report synthesis.",
                      ("research", "sources", "report"), ("web_search",)),
            SkillSpec("lead-discovery", TaskDomain.LEAD_GENERATION,
                      "Discover and qualify companies and decision makers.",
                      ("leads", "prospects", "companies"), ("apollo", "web_search")),
            SkillSpec("sales-intelligence", TaskDomain.SALES_INTELLIGENCE,
                      "Build account intelligence using authorized sales data sources.",
                      ("apollo", "linkedin", "justdial", "sales"), ("apollo", "web_search")),
            SkillSpec("repository-engineering", TaskDomain.CODING,
                      "Inspect, implement, and test software repository changes.",
                      ("repo", "github", "code", "test"), ("github",)),
            SkillSpec("data-analysis", TaskDomain.DATA_ANALYSIS,
                      "Analyze datasets and produce reproducible findings.",
                      ("dataset", "csv", "metrics"), ()),
            SkillSpec("business-strategy", TaskDomain.BUSINESS_STRATEGY,
                      "Analyze markets, competitors, and business options.",
                      ("strategy", "market", "competitor"), ("web_search",)),
            SkillSpec("workflow-automation", TaskDomain.AUTOMATION,
                      "Design and execute approved cross-tool workflows.",
                      ("automate", "workflow", "integrate"), (), RiskLevel.MEDIUM),
        )
        existing = {skill.name for skill in self.skills.all()}
        for skill in defaults:
            if skill.name not in existing:
                self.skills.register(skill)

    def plan(self, request: AgentRequest):
        return self.planner.plan(request)

    def run(self, request: AgentRequest, *, approved: bool = False) -> AgentResult:
        plan = self.plan(request)
        if plan.requires_approval and not approved:
            return AgentResult(
                status="approval_required",
                plan=plan,
                summary="Plan prepared; execution paused pending explicit approval.",
                warnings=list(plan.approval_reasons),
            )
        results: list[StepResult] = []
        for step in plan.steps:
            # Execution is deliberately adapter-driven. No live provider is assumed.
            results.append(StepResult(
                skill_name=step.skill_name,
                status="planned" if not step.tool_names else "ready",
                output={"objective": step.objective, "tools": list(step.tool_names)},
                warnings=["No skill executor is registered; this is a validated execution plan."],
            ))
        return AgentResult(
            status="planned" if results else "needs_configuration",
            plan=plan,
            steps=results,
            summary=(
                "Task routed and plan generated. Connect adapters and skill executors "
                "to perform live work."
            ),
        )
