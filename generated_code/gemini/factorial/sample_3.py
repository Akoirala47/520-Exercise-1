def factorial(n: int) -> int:
    """
    Compute n! for n >= 0 as an integer.

    Args:
        n: The non-negative integer for which to compute the factorial.

    Returns:
        The factorial of n.
    """
    if n == 0:
        return 1
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
