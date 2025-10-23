def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    # Initialize the first two Fibonacci numbers
    a, b = 0, 1  # a represents fib(i-2), b represents fib(i-1)
    
    # Iterate from the 2nd number up to the nth number
    for _ in range(2, n + 1):
        # Calculate the next Fibonacci number
        # Update a to be the previous b, and b to be the new sum
        a, b = b, a + b
        
    return b
