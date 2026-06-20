from reliability.metrics import *

increment_request()
increment_request()

increment_success()

record_agent_execution("Research Agent")
record_agent_execution("Research Agent")
record_agent_execution("Reviewer Agent")

record_execution_time("Research Agent",0.45)
record_execution_time("Research Agent",0.50)
record_execution_time("Reviewer Agent",0.22)

print(get_metrics())