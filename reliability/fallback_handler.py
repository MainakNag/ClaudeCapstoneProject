def execute_with_fallback(
        primary_operation,
        fallback_operation
):
    try:
        print("Using primary operation...")
        return primary_operation()

    except Exception as error:

        print(
            f"Primary failed: {error}"
        )

        print(
            "Switching to fallback..."
        )

        return fallback_operation()