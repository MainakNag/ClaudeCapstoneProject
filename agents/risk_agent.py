from agents.state import AgentState
from agents.execution_log import log_step


def risk_agent(state: AgentState) -> AgentState:

    findings = []

    for item in state["retrieved_chunks"]:

        text = item["content"].lower()

        if "risk" in text or "security" in text:
            findings.append(
                {
                    "theme": "Risk",
                    "source": item["source"],
                    "finding": "Potential security risk identified."
                }
            )

    state["findings"].extend(findings)

    log_step(
        state,
        "Risk Agent",
        f"Generated {len(findings)} findings"
    )

    return state