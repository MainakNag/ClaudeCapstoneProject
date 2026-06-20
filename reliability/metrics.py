from collections import defaultdict


metrics = {
    "requests": 0,
    "success": 0,
    "failures": 0,
    "agent_execution_count": defaultdict(int),
    "agent_execution_time": defaultdict(list)
}


def increment_request():
    metrics["requests"] += 1


def increment_success():
    metrics["success"] += 1


def increment_failure():
    metrics["failures"] += 1


def record_agent_execution(agent_name: str):
    metrics["agent_execution_count"][agent_name] += 1


def record_execution_time(agent_name: str, elapsed_time: float):
    metrics["agent_execution_time"][agent_name].append(elapsed_time)


def get_metrics():
    return metrics