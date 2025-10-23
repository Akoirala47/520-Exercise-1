def gcd(a: int, b: int) -> int:
    """
    Compute the greatest common divisor of two integers using the Euclidean algorithm.

    The GCD is defined as the largest positive integer that divides both numbers without a remainder.
    For negative inputs, it computes gcd(|a|, |b|).
    For gcd(0, 0), it returns 0, consistent with gcd(x, 0) returning abs(x).
    """
    a = abs(a)
    b = abs(b)

    while b:
        a, b = b, a % b
    return a
