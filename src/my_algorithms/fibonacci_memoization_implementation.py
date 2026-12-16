def fibonacci_memoization(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    
    cache = {0: 0, 1: 1}

    def calculate(n: int) -> int:
        if n == 0:
            return cache[0] 
        
        if n == 1:
            return cache[1]
        
        if n in cache:
            return cache[n]
        
        result = calculate(n - 1) + calculate(n - 2)
        cache[n] = result

        return result

    return calculate(n)


if __name__ == "__main__":
    print("fibo 0:", fibonacci_memoization(0))
    print("fibo 1:", fibonacci_memoization(1))
    print("fibo 4:", fibonacci_memoization(4))
    print("fibo 5:", fibonacci_memoization(5))
    print("fibo 7:", fibonacci_memoization(7))