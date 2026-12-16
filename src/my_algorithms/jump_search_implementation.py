"""The array must be sorted in an ascending way."""

import math

def jump_search(numbers: list[int], target: int) -> int:
    n = len(numbers)

    if n == 0:
        return -1 

    jump = int(math.sqrt(n))
    prev = 0

    # find the block
    # check the last element of every block
    while numbers[min(jump, n) - 1] < target:
        prev = jump 
        jump += int(math.sqrt(n))

        if prev >= n:
            return -1

    # do linear search inside the block
    while prev < min(jump, n):
        if numbers[prev] == target:
            return prev

        prev += 1

    return -1


if __name__ == "__main__":
    numbers = [2, 4, 6, 8, 10, 12, 14, 16, 18]
    target = 6
    print("\n", "=" * 10, "List", "=" * 10)
    print(numbers)
    print("target:", target)
    print("\n", "=" * 10, "Result", "=" * 10)
    result = jump_search(numbers, target)
    print("found index at:", result)
    print()