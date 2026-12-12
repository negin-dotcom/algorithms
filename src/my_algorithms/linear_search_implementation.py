def linear_search(numbers: list[int], target: int) -> int:
    for idx, num in enumerate(numbers):
        if num == target:
            return idx 

    return -1 


if __name__ == "__main__":
    print("\n", "=" * 10, "List", "=" * 10)
    numbers = [10, 2, 1, 5, 7, 0, 2, 4, 7]
    print(numbers)
    target = 2
    print("target:", target)
    result = linear_search(numbers, target)
    print("\n", "=" * 10, "Result", "=" * 10)
    print("found index at:", result)
    print()
