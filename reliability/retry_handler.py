import time
from typing import Callable, Any


def retry_operation(
    operation: Callable,
    max_attempts: int = 3,
    delay_seconds: float = 1.0
) -> Any:
    last_error = None

    for attempt in range(1, max_attempts + 1):
        try:
            return operation()

        except Exception as error:
            last_error = error

            print(
                f"Attempt {attempt} failed: {error}"
            )

            if attempt < max_attempts:
                time.sleep(delay_seconds)

    raise last_error