import collections

def is_anagram(a: str, b: str) -> bool:
    """
    Returns True if two strings are anagrams (case-insensitive, ignoring spaces and punctuation).

    Args:
        a: The first string.
        b: The second string.

    Returns:
        True if a and b are anagrams, False otherwise.
    """
    def _normalize_string(s: str) -> str:
        """Helper function to normalize a string for anagram comparison."""
        # Convert to lowercase and keep only alphanumeric characters
        return "".join(char for char in s.lower() if char.isalnum())

    normalized_a = _normalize_string(a)
    normalized_b = _normalize_string(b)

    # Anagrams have the same character counts
    return collections.Counter(normalized_a) == collections.Counter(normalized_b)
