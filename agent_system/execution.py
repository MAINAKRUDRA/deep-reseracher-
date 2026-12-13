"""Adapter-driven skill execution with bounded retries and explicit evidence."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
from .models import AgentPlan, AgentResult, StepResult
from .registry import ToolRegistry

@dataclass(frozen=True)
class ExecutionPolicy:
    max_attempts: int = 2
    stop_on_error: bool = True
    def __post_init__(self) -> None:
        if not 1 <= self.max_attempts <= 5:
            raise ValueError("max_attempts must be between 1 and 5")

class SkillExecutor:
    """Execute planned steps through only the tools selected by the planner."""
    def __init__(self, tools: ToolRegistry, policy: ExecutionPolicy | None = None):
        self.tools = tools
        self.policy = policy or ExecutionPolicy()

    def execute(self, step: Any, request: Any) -> StepResult:
        if not step.tool_names:
            return StepResult(step.skill_name, "needs_configuration",
                {"objective": step.objective},
                warnings=["No compatible tool is registered for this skill."])
        outputs, evidence, warnings = {}, [], []
        for name in step.tool_names:
            if name not in self.tools.available():
                warnings.append(f"{name}: adapter is not registered")
                continue
            adapter = self.tools.get(name)
            action = self._select_action(adapter, step)
            if action is None:
                warnings.append(f"{name}: no matching capability for {step.skill_name}")
                continue
            payload = {"goal": request.goal, "objective": step.objective,
                "context": request.context, "constraints": list(request.constraints)}
            last_error = None
            for attempt in range(self.policy.max_attempts):
                try:
                    result = adapter.run(action, payload)
                    if not isinstance(result, dict):
                        raise TypeError(f"{name} adapter must return a dictionary")
                    outputs[name] = result
                    if isinstance(result.get("evidence"), list):
                        evidence.extend(str(item) for item in result["evidence"])
                    if isinstance(result.get("warnings"), list):
                        warnings.extend(str(item) for item in result["warnings"])
                    last_error = None
                    break
                except Exception as exc:
                    last_error = exc
                    if attempt + 1 < self.policy.max_attempts:
                        continue
            if last_error is not None:
                message = f"{name} failed after {self.policy.max_attempts} attempt(s): "
                warnings.append(message + type(last_error).__name__)
                if self.policy.stop_on_error:
                    return StepResult(step.skill_name, "failed", outputs, evidence, warnings)
        status = "completed" if outputs else (
            "needs_configuration" if warnings else "failed"
        )
        return StepResult(step.skill_name, status, outputs, evidence, warnings)

    @staticmethod
    def _select_action(adapter: Any, step: Any) -> str | None:
        capabilities = tuple(getattr(adapter, "capabilities", ()))
        preferred = {
            "deep-research": ("research", "search"),
            "lead-discovery": ("company_search", "people_search", "search"),
            "sales-intelligence": ("company_search", "people_search", "search"),
            "repository-engineering": ("repository_read", "repository_write"),
            "business-strategy": ("research", "search"),
            "workflow-automation": ("workflow",),
        }.get(step.skill_name, ())
        return next((item for item in preferred if item in capabilities), None)

    def execute_plan(self, plan: AgentPlan, *, approved: bool = False) -> AgentResult:
        if plan.requires_approval and not approved:
            return AgentResult("approval_required", plan,
                summary="Execution paused pending explicit approval.",
                warnings=list(plan.approval_reasons))
        results = []
        for step in plan.steps:
            result = self.execute(step, plan.request)
            results.append(result)
            if result.status == "failed" and self.policy.stop_on_error:
                break
        statuses = {item.status for item in results}
        if not results or statuses == {"needs_configuration"}:
            status = "needs_configuration"
        elif "failed" in statuses:
            status = "partial" if "completed" in statuses else "failed"
        elif "needs_configuration" in statuses:
            status = "partial"
        else:
            status = "completed"
        return AgentResult(status, plan, results,
            summary=f"Executed {len(results)} planned step(s); status: {status}.",
            warnings=[warning for item in results for warning in item.warnings])
