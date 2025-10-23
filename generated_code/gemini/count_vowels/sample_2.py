def count_vowels(s: str) -> int:
    """
    Counts the number of vowels (a, e, i, o, u) in the string, case-insensitive.

    Args:
        s: The input string.

    Returns:
        The total count of vowels.
    """
    vowels = "aeiou"
    count = 0
    for char in s:
        if char.lower() in vowels:
            count += 1
    return count
