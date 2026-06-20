from reliability.retry_handler import retry_operation
from reliability.fallback_handler import execute_with_fallback


counter = {
    "attempts": 0
}


def anthropic_api_call():
    """
    Simulates Anthropic API failure.
    """

    counter["attempts"] += 1

    raise Exception(
        f"Anthropic API failed on attempt {counter['attempts']}"
    )


def fallback_model_call():
    """
    Simulates fallback model failure also.
    """

    raise Exception(
        "Fallback model also failed"
    )


def rule_based_response():
    """
    Final safe response when all AI calls fail.
    """

    return """
Rule-based fallback response:

Unable to generate AI response.

Please manually review:
1. Access control policy
2. Authentication requirements
3. Privileged access controls
4. Password policy
5. User access review process
"""


def primary_with_retry():
    """
    Primary API call protected with retry.
    """

    return retry_operation(
        operation=anthropic_api_call,
        max_attempts=3,
        delay_seconds=1
    )


def fallback_chain():
    """
    Fallback model, then rule-based response.
    """

    return execute_with_fallback(
        primary_operation=fallback_model_call,
        fallback_operation=rule_based_response
    )


result = execute_with_fallback(
    primary_operation=primary_with_retry,
    fallback_operation=fallback_chain
)

print(result)