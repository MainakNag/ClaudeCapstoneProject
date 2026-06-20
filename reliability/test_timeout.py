import time

from reliability.timeout_handler import execute_with_timeout


def slow_llm_call():
    print("Calling slow LLM...")

    time.sleep(10)

    return "LLM response"


try:
    result = execute_with_timeout(
        operation=slow_llm_call,
        timeout_seconds=3
    )

    print(result)

except Exception as error:
    print(error)