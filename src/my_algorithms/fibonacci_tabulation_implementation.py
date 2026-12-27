def fibonacci_tabulation(n: int) -> int:
    if n < 0: raise ValueError("n must be non-negative")
    elif n <= 1: return n
    else:
        dp = [0, 1]
        for i in range(2, n + 1):
            new_result = dp[i - 1] + dp[i - 2]
            dp.append(new_result)
        print(dp)
        return dp[n]


def fibonacci_tabulation_optimized(n: int) -> int:
    if n < 0: raise ValueError("n must be non-negative")
    elif n <= 1: return n
    else:
        previous = 0
        current = 1
        counter = 2
        while counter <= n:
            new_current = previous + current 
            previous, current = current, new_current

            counter += 1

        return current
