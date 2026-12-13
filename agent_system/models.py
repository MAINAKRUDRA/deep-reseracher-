"""Shared, dependency-free contracts for requests, plans, and results."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class TaskDomain(StrEnum):
    RESEARCH = "research"
    LEAD_GENERATION = "lead_generation"
    SALES_INTELLIGENCE = "sales_intelligence"
    CODING = "coding"
    DATA_ANALYSIS = "data_analysis"
    BUSINESS_STRATEGY = "business_strategy"
    AUTOMATION = "automation"
    GENERAL = "general"


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True)
class AgentRequest:
    goal: str
    context: dict[str, Any] = field(default_factory=dict)
    constraints: tuple[str, ...] = ()
    requested_domains: tuple[TaskDomain, ...] = ()


@dataclass(frozen=True)
class SkillSpec:
    name: str
    domain: TaskDomain
    description: str
    keywords: tuple[str, ...] = ()
    required_tools: tuple[str, ...] = ()
    risk: RiskLevel = RiskLevel.LOW


@dataclass(frozen=True)
class PlannedStep:
    skill_name: str
    objective: str
    tool_names: tuple[str, ...] = ()


@dataclass(frozen=True)
class AgentPlan:
    request: AgentRequest
    domains: tuple[TaskDomain, ...]
    steps: tuple[PlannedStep, ...]
    requires_approval: bool
    approval_reasons: tuple[str, ...] = ()


@dataclass
class StepResult:
    skill_name: str
    status: str
    output: Any = None
    evidence: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass
class AgentResult:
    status: str
    plan: AgentPlan
    steps: list[StepResult] = field(default_factory=list)
    summary: str = ""
    warnings: list[str] = field(default_factory=list)
