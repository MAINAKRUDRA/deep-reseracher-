"""Registries for skills and capability-based tool adapters."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from .models import SkillSpec


@runtime_checkable
class ToolAdapter(Protocol):
    name: str
    capabilities: tuple[str, ...]

    def run(self, action: str, payload: dict) -> dict: ...


class SkillRegistry:
    def __init__(self) -> None:
        self._skills: dict[str, SkillSpec] = {}

    def register(self, skill: SkillSpec) -> None:
        if skill.name in self._skills:
            raise ValueError(f"Skill already registered: {skill.name}")
        self._skills[skill.name] = skill

    def get(self, name: str) -> SkillSpec:
        return self._skills[name]

    def all(self) -> tuple[SkillSpec, ...]:
        return tuple(self._skills.values())


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolAdapter] = {}

    def register(self, adapter: ToolAdapter) -> None:
        if adapter.name in self._tools:
            raise ValueError(f"Tool already registered: {adapter.name}")
        self._tools[adapter.name] = adapter

    def get(self, name: str) -> ToolAdapter:
        return self._tools[name]

    def available(self) -> tuple[str, ...]:
        return tuple(self._tools)
