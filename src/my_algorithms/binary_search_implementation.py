"""Binary search for sorted arrays."""

def binary_search_iterative(array: list[int], target: int) -> int:
    low = 0
    high = len(array) - 1
    
    while low <= high:
        mid = (low + high) // 2

        if array[mid] == target:
            return mid
        
        elif array[mid] < target:
            low = mid + 1

        else:
            high = mid - 1 

    return -1

def binary_search_recursive(array: list[int], target: int,
                            low, high) -> int:
    mid = (low + high) // 2

    if low > high:
        return -1

    if array[mid] == target:
        return mid
    
    elif array[mid] < target:
        return binary_search_recursive(array, target, mid + 1, high)

    else:
        return binary_search_recursive(array, target, low, mid - 1)
    


if __name__ == "__main__":
    numbers = [4, 5, 7, 12, 13, 16, 18]
    target = 13
    print("\n", "=" * 10, "List", "=" * 10)
    print(numbers)
    print("target:", target)
    print("\n", "=" * 10, "Result Iterative", "=" * 10)
    result = binary_search_iterative(numbers, target)
    print("found index at:", result)
    print("\n", "=" * 10, "Result Recursive", "=" * 10)
    result = binary_search_recursive(numbers, target, 0, len(numbers) - 1)
    print("found index at:", result)
