import time

from reliability.timeout_handler import execute_with_timeout
from reliability.retry_handler import retry_operation
from reliability.fallback_handler import execute_with_fallback


def slow_claude():
    time.sleep(10)

    return "Claude response"

def rag_summary():

    return """
RAG FALLBACK RESPONSE

Source: ISO_IEC-270012022-ed.3.pdf
Chunk 28:
Use of privileged utility programs shall be controlled.

Source: ISO_IEC-270012022-ed.3.pdf
Chunk 26:
Access controls shall protect sensitive information.

Source: Information-Security-Policy.pdf
Chunk 7:
Protected data must be securely handled.
"""


def llm_call():

    return execute_with_timeout(
        operation=slow_claude,
        timeout_seconds=3
    )


def retry_chain():

    return retry_operation(
        operation=llm_call,
        max_attempts=3,
        delay_seconds=1
    )


result = execute_with_fallback(
    primary_operation=retry_chain,
    fallback_operation=rag_summary
)

print(result)