def caching_fibonacci():
    """
    Creates a fibonacci(n) function with caching.

    fibonacci(n) calculates the n-th Fibonacci number recursively.
    If the number has already been calculated, it is taken from the cache.
    """
    cache = {}

    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

# Get the fibonacci function
fib = caching_fibonacci()

# Use the fibonacci function to calculate Fibonacci numbers
print(fib(10))  # Output: 55
print(fib(15))  # Output: 610

# Assert tests to verify correctness
assert fib(0) == 0, "Fibonacci(0) should be 0"
assert fib(1) == 1, "Fibonacci(1) should be 1"
assert fib(2) == 1, "Fibonacci(2) should be 1"
assert fib(3) == 2, "Fibonacci(3) should be 2"
assert fib(4) == 3, "Fibonacci(4) should be 3"
assert fib(5) == 5, "Fibonacci(5) should be 5"
assert fib(10) == 55, "Fibonacci(10) should be 55"
assert fib(15) == 610, "Fibonacci(15) should be 610"
