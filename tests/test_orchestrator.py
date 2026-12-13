from agent_system.models import AgentRequest, TaskDomain
from agent_system.orchestrator import AgentOrchestrator


def test_routes_research_request():
    agent = AgentOrchestrator()
    plan = agent.plan(AgentRequest("Research competitors and cite sources"))
    assert TaskDomain.RESEARCH in plan.domains
    assert any(step.skill_name == "deep-research" for step in plan.steps)


def test_routes_sales_and_leads():
    agent = AgentOrchestrator()
    plan = agent.plan(AgentRequest("Find leads using Apollo and LinkedIn"))
    assert TaskDomain.LEAD_GENERATION in plan.domains
    assert TaskDomain.SALES_INTELLIGENCE in plan.domains


def test_unknown_task_has_general_domain():
    agent = AgentOrchestrator()
    plan = agent.plan(AgentRequest("Help me think through an idea"))
    assert plan.domains == (TaskDomain.GENERAL,)
    assert plan.steps == ()


def test_approval_gate_for_external_write_intent():
    agent = AgentOrchestrator()
    result = agent.run(AgentRequest("Send outreach emails to these prospects"))
    assert result.status == "approval_required"
    assert result.plan.requires_approval


def test_read_only_research_does_not_need_approval():
    agent = AgentOrchestrator()
    result = agent.run(AgentRequest("Research the market and prepare a report"))
    assert result.status == "needs_configuration"
    assert not result.plan.requires_approval
