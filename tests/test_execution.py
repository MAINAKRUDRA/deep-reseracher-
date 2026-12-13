from agent_system.execution import ExecutionPolicy, SkillExecutor
from agent_system.models import AgentRequest, PlannedStep
from agent_system.registry import ToolRegistry

class FakeTool:
    name = "web_search"
    capabilities = ("search", "research")
    def __init__(self):
        self.calls = []
    def run(self, action, payload):
        self.calls.append((action, payload))
        return {"items": ["result"], "evidence": ["https://example.test/source"]}

def test_executor_invokes_selected_capability_and_returns_evidence():
    registry, adapter = ToolRegistry(), FakeTool()
    registry.register(adapter)
    result = SkillExecutor(registry).execute(
        PlannedStep("deep-research", "Research the market", ("web_search",)),
        AgentRequest("Research the market"))
    assert result.status == "completed"
    assert adapter.calls[0][0] == "research"
    assert result.evidence == ["https://example.test/source"]

def test_executor_reports_missing_configuration_without_fake_success():
    result = SkillExecutor(ToolRegistry()).execute(
        PlannedStep("deep-research", "Research", ("web_search",)),
        AgentRequest("Research"))
    assert result.status == "needs_configuration"

def test_retry_limit_is_bounded():
    try:
        ExecutionPolicy(max_attempts=6)
    except ValueError as exc:
        assert "between 1 and 5" in str(exc)
    else:
        raise AssertionError("expected bounded retry validation")
