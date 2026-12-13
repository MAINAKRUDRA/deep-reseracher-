"""Entry point for automatic routing, tool selection, and safe execution."""
from __future__ import annotations
from .execution import SkillExecutor
from .models import AgentRequest, AgentResult, RiskLevel, SkillSpec, TaskDomain
from .planner import Planner
from .registry import SkillRegistry, ToolRegistry

class AgentOrchestrator:
    def __init__(self, skills: SkillRegistry | None = None,
                 tools: ToolRegistry | None = None):
        self.skills = skills or SkillRegistry()
        self.tools = tools or ToolRegistry()
        self._install_default_skills()
        self.planner = Planner(self.skills, self.tools)
        self.executor = SkillExecutor(self.tools)

    def register_configured_providers(self) -> tuple[str, ...]:
        """Register provider adapters whose environment configuration is present."""
        from .adapters import configured_provider_adapters
        registered = []
        for adapter in configured_provider_adapters():
            if adapter.configured and adapter.name not in self.tools.available():
                self.tools.register(adapter)
                registered.append(adapter.name)
        return tuple(registered)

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
        return self.executor.execute_plan(self.plan(request), approved=approved)
