from agents.execution_log import log_step


def analyst_agent(state):

    findings = []

    for item in state["retrieved_chunks"]:

        content = item["content"].lower()

        if "access" in content:
            findings.append(
                {
                    "theme": "Access Control",
                    "source": item["source"],
                    "finding": "The document discusses access control or access restrictions."
                }
            )

        if "authentication" in content:
            findings.append(
                {
                    "theme": "Authentication",
                    "source": item["source"],
                    "finding": "The document refers to authentication requirements."
                }
            )

        if "privileged" in content:
            findings.append(
                {
                    "theme": "Privileged Access",
                    "source": item["source"],
                    "finding": "The document mentions privileged access management."
                }
            )

        if "policy" in content:
            findings.append(
                {
                    "theme": "Policy Requirement",
                    "source": item["source"],
                    "finding": "The document refers to policy-level security requirements."
                }
            )

    state["findings"] = findings

    log_step(
        state,
        "Analyst Agent",
        f"Generated {len(findings)} findings"
    )

    return state