from reliability.fallback_handler import execute_with_fallback


def primary_llm():
    raise Exception(
        "Claude API unavailable"
    )


def fallback_llm():
    return "Fallback response generated"


result = execute_with_fallback(
    primary_operation=primary_llm,
    fallback_operation=fallback_llm
)

print(result)