from concurrent.futures import ThreadPoolExecutor, TimeoutError


def execute_with_timeout(
    operation,
    timeout_seconds: int = 5
):
    with ThreadPoolExecutor(max_workers=1) as executor:

        future = executor.submit(operation)

        try:
            return future.result(timeout=timeout_seconds)

        except TimeoutError:
            raise Exception(
                f"Operation timed out after {timeout_seconds} seconds"
            )