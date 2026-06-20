from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

from agents.state import AgentState
from agents.researcher import research_agent
from agents.reviewer import reviewer_agent
from agents.report_writer import report_writer_agent

from agents.access_control_agent import access_control_agent
from agents.authentication_agent import authentication_agent
from agents.risk_agent import risk_agent


def merge_parallel_agent_results(
    original_state: AgentState,
    parallel_states: list[AgentState]
) -> AgentState:
    """
    Merge findings and execution traces from parallel specialist agents.
    """

    merged_findings = []
    merged_trace = original_state["execution_trace"].copy()

    for agent_state in parallel_states:
        merged_findings.extend(
            agent_state["findings"]
        )

        new_trace_items = agent_state["execution_trace"][
            len(original_state["execution_trace"]):
        ]

        merged_trace.extend(
            new_trace_items
        )

    original_state["findings"] = merged_findings
    original_state["execution_trace"] = merged_trace

    return original_state


def run_security_analysis_agent(query: str) -> AgentState:
    """
    Orchestrator:
    Runs research first, then runs specialist agents in parallel.

    Flow:
    query
        ↓
    Research Agent adds retrieved_chunks
        ↓
    Access Control Agent
    Authentication Agent       run in parallel
    Risk Agent
        ↓
    Results are merged into shared state
        ↓
    Reviewer Agent adds review_comments
        ↓
    Report Writer Agent adds final_report
    """

    state: AgentState = {
        "query": query,
        "retrieved_chunks": [],
        "findings": [],
        "review_comments": [],
        "final_report": "",
        "execution_trace": [],
        "traces": []
    }

    print("Running Research Agent...")
    state = research_agent(state)

    print("Running Specialist Agents In Parallel...")

    with ThreadPoolExecutor(max_workers=3) as executor:
        access_future = executor.submit(
            access_control_agent,
            deepcopy(state)
        )

        auth_future = executor.submit(
            authentication_agent,
            deepcopy(state)
        )

        risk_future = executor.submit(
            risk_agent,
            deepcopy(state)
        )

        parallel_states = [
            access_future.result(),
            auth_future.result(),
            risk_future.result()
        ]

    state = merge_parallel_agent_results(
        original_state=state,
        parallel_states=parallel_states
    )

    print("Running Reviewer Agent...")
    state = reviewer_agent(state)

    print("Running Report Writer Agent...")
    state = report_writer_agent(state)

    return state


if __name__ == "__main__":
    result = run_security_analysis_agent(
        query="Analyze access control, authentication, and privileged access requirements."
    )

    print("\nEXECUTION TRACE")
    print("=" * 80)

    for item in result["execution_trace"]:
        print(
            f"[{item['agent']}] {item['message']}"
        )

    print("\nFINAL REPORT")
    print("=" * 80)
    print(result["final_report"])

    print("\nEXECUTION TRACE")
    print("=" * 80)

    for item in result["execution_trace"]:
        print(f"[{item['agent']}] {item['message']}")

    print("\nTRACES")
    print("=" * 80)

    for trace in result["traces"]:
        print(trace)