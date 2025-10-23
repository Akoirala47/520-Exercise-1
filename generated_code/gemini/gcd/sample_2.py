def gcd(a: int, b: int) -> int:
    """
    Compute the greatest common divisor of two integers using the Euclidean algorithm.

    The Euclidean algorithm is based on the principle that the greatest common divisor of two
    numbers does not change if the larger number is replaced by its difference with the smaller
    number. This process is repeated until one of the numbers is zero, at which point the
    other number is the GCD. A more efficient version uses the modulo operator:
    gcd(a, b) = gcd(b, a % b) until b becomes 0, at which point a is the GCD.

    This implementation handles negative inputs by taking their absolute values,
    ensuring the GCD is always non-negative, and correctly handles cases involving zero.
    """
    a = abs(a)
    b = abs(b)

    while b:
        a, b = b, a % b
    return a
