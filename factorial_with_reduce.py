from functools import reduce


def second_max(numbers: list) -> int:
    if len(numbers) < 2:
        raise ValueError(f"Need at least 2 elements, got {len(numbers)}.")

    def update(top_two, current):
        largest, second = top_two
        is_new_record = current >= largest
        is_in_between = current > second
        if is_new_record:
            return current, largest
        if is_in_between:
            return largest, current
        return top_two              

    initial = (numbers[0], numbers[0])
    _, second = reduce(update, numbers[1:], initial)
    return second


# Example:
print(second_max([5, 4, 3, 2, 5]))
print(second_max([-1, 3, -2, 9, 1]))