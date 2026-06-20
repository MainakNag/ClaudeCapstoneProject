from agents.execution_log import log_step


def report_writer_agent(state):

    report = []

    report.append("SECURITY ANALYSIS REPORT")
    report.append("=" * 80)

    report.append("\nUser Query:")
    report.append(state["query"])

    report.append("\n1. Evidence Retrieved")
    report.append("-" * 80)

    for item in state["retrieved_chunks"]:

        report.append(
            f"Source: {item['source']} | Chunk: {item['chunk']}"
        )

        report.append(
            f"Preview: {item['content'][:250]}"
        )

        report.append("")

    report.append("\n2. Analysis Findings")
    report.append("-" * 80)

    for finding in state["findings"]:

        report.append(
            f"Theme: {finding['theme']}"
        )

        report.append(
            f"Source: {finding['source']}"
        )

        report.append(
            f"Finding: {finding['finding']}"
        )

        report.append("")

    report.append("\n3. Review Comments")
    report.append("-" * 80)

    for comment in state["review_comments"]:

        report.append(
            f"- {comment}"
        )

    report.append("\n4. Final Note")
    report.append("-" * 80)

    report.append(
        "This report was generated using specialized agent modules over the enterprise knowledge base."
    )

    state["final_report"] = "\n".join(report)

    log_step(
        state,
        "Report Writer Agent",
        "Generated final executive report"
    )

    return state