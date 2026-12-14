"""Jump search for sorted arrays."""


def jump_search(array: list[int], target: int) -> int:
    n = len(array)

    if n == 0:
        return -1 
    
    jump_size = int(n ** 0.5)
    prev = 0

    # jump between blocks
    while array[min(jump_size, n) - 1] < target:
        prev = jump_size
        jump_size += int(n ** 0.5)

        if prev >= n:
            return -1 

    # linear search within the candidate block
    while prev < min(jump_size, n):
        if array[prev] == target:
            return prev 

        if array[prev] > target:
            return -1 

        prev += 1

    return -1


numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17]

print(jump_search(numbers, 13))  # 6
print(jump_search(numbers, 7))   # 3
print(jump_search(numbers, 20))  # -1
print(jump_search([], 10))       # -1