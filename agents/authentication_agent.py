from agents.state import AgentState
from agents.execution_log import log_step


def authentication_agent(state: AgentState) -> AgentState:

    findings = []

    for item in state["retrieved_chunks"]:

        text = item["content"].lower()

        if "authentication" in text:
            findings.append(
                {
                    "theme": "Authentication",
                    "source": item["source"],
                    "finding": "Authentication evidence found."
                }
            )

    state["findings"].extend(findings)

    log_step(
        state,
        "Authentication Agent",
        f"Generated {len(findings)} findings"
    )

    return state