from reliability.structured_logger import write_log


write_log(
    agent_name="Research Agent",
    event="agent_started",
    status="success",
    message="Research Agent started successfully",
    extra={
        "query": "access control"
    }
)

print("Structured log written.")