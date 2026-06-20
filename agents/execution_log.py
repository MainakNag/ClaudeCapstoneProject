def log_step(state, agent_name, message):

    state["execution_trace"].append(
        {
            "agent": agent_name,
            "message": message
        }
    )