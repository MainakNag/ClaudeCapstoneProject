from datetime import datetime


def start_trace(state: dict, agent_name: str):

    trace_entry = {
        "agent": agent_name,
        "start_time": datetime.now().isoformat(),
        "end_time": None,
        "duration": None,
        "status": "running"
    }

    state["traces"].append(trace_entry)


def end_trace(state: dict, agent_name: str, duration: float):

    for trace in reversed(state["traces"]):

        if trace["agent"] == agent_name and trace["status"] == "running":

            trace["end_time"] = datetime.now().isoformat()
            trace["duration"] = round(duration, 3)
            trace["status"] = "completed"

            break