"""For a sorted array."""

def two_sum_sorted(numbers: list[int], target: int) -> tuple[int, int] | None:
    left = 0
    right = len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            return numbers[left], numbers[right]

        if current_sum < target:
            left += 1
        else:
            right -= 1

    return None 


if __name__ == "__main__":
    print("\n", "=" * 10, "List", "=" * 10)
    numbers = [0, 3, 4, 6, 8, 18]
    target = 10
    print(numbers)
    print("target: ", target)

    print("\n", "=" * 10, "Result", "=" * 10)
    result = two_sum_sorted(numbers, target)
    print(result)
