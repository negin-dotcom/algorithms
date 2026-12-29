def lis(numbers: list[int]) -> list:
    if not numbers: return []
    n = len(numbers)
    dp = [1] * n
    previous = [-1] * n

    for i in range(n):
        for j in range(i):
            if numbers[j] < numbers[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                previous[i] = j

    max_index = dp.index(max(dp))

    result = []
    while max_index != -1:
        result.append(numbers[max_index])
        max_index = previous[max_index]

    return result[::-1]
