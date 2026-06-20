from agents.execution_log import log_step


def reviewer_agent(state):

    comments = []

    findings_text = str(state["findings"]).lower()

    if "access control" in findings_text:
        comments.append(
            "Access control evidence is present."
        )

    else:
        comments.append(
            "No access control evidence found."
        )

    if "authentication" in findings_text:
        comments.append(
            "Authentication evidence is present."
        )

    else:
        comments.append(
            "Authentication evidence is missing."
        )

    if "privileged access" in findings_text:
        comments.append(
            "Privileged access evidence is present."
        )

    else:
        comments.append(
            "Privileged access evidence is missing."
        )

    state["review_comments"] = comments

    log_step(
        state,
        "Reviewer Agent",
        f"Produced {len(comments)} review comments"
    )

    return state