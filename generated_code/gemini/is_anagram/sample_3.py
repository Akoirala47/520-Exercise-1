import collections

def is_anagram(a: str, b: str) -> bool:
    """
    Returns True if two strings are anagrams (case-insensitive, ignoring spaces and punctuation).

    Args:
        a: The first string.
        b: The second string.

    Returns:
        True if the strings are anagrams, False otherwise.
    """
    
    # Normalize strings: convert to lowercase and keep only alphanumeric characters.
    # This handles case-insensitivity and ignores spaces/punctuation.
    normalized_a = "".join(char for char in a.lower() if char.isalnum())
    normalized_b = "".join(char for char in b.lower() if char.isalnum())

    # If the lengths of the normalized strings are different, they cannot be anagrams.
    # This is an early exit for efficiency and correctness.
    if len(normalized_a) != len(normalized_b):
        return False

    # Two strings are anagrams if and only if they have the same character counts.
    # collections.Counter provides an efficient way to count characters and compare the counts.
    return collections.Counter(normalized_a) == collections.Counter(normalized_b)
