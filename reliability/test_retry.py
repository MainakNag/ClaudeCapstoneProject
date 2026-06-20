from reliability.retry_handler import retry_operation


counter = {
    "attempts": 0
}


def unstable_operation():
    counter["attempts"] += 1

    if counter["attempts"] < 3:
        raise Exception("Temporary API failure")

    return "Operation succeeded"


result = retry_operation(
    operation=unstable_operation,
    max_attempts=3,
    delay_seconds=1
)

print(result)