import time

from reliability.timeout_handler import execute_with_timeout
from reliability.retry_handler import retry_operation
from reliability.fallback_handler import execute_with_fallback


counter = {
    "attempts": 0
}


def slow_llm_call():
    counter["attempts"] += 1

    print(f"Calling slow LLM attempt {counter['attempts']}...")

    time.sleep(10)

    return "LLM response"


def safe_rule_based_response():
    return """
Rule-based fallback response:

The LLM was too slow.

Please manually review:
1. Access control policy
2. Authentication requirements
3. Privileged access controls
4. Password policy
"""


def llm_with_timeout():
    return execute_with_timeout(
        operation=slow_llm_call,
        timeout_seconds=3
    )


def llm_with_retry_and_timeout():
    return retry_operation(
        operation=llm_with_timeout,
        max_attempts=3,
        delay_seconds=1
    )


result = execute_with_fallback(
    primary_operation=llm_with_retry_and_timeout,
    fallback_operation=safe_rule_based_response
)

print(result)