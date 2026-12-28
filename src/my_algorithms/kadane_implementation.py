"""Find the contiguous subarray with the largest sum."""

def kadane(numbers: list[int]) -> tuple[int, list]:
    if not numbers: raise ValueError("numbers cannot be empty")

    max_sum = current_sum = numbers[0]
    start = end = temp_start = 0

    for i in range(1, len(numbers)):
        if numbers[i] > current_sum + numbers[i]:
            current_sum = numbers[i]
            temp_start = i
        else:
            current_sum += numbers[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i 

    return max_sum, numbers[start:end + 1]
