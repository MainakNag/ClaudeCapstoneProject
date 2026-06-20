from agents.state import AgentState
from agents.execution_log import log_step


def access_control_agent(state: AgentState) -> AgentState:

    findings = []

    for item in state["retrieved_chunks"]:

        text = item["content"].lower()

        if "access" in text:
            findings.append(
                {
                    "theme": "Access Control",
                    "source": item["source"],
                    "finding": "Access control evidence found."
                }
            )

    state["findings"].extend(findings)

    log_step(
        state,
        "Access Control Agent",
        f"Generated {len(findings)} findings"
    )

    return state