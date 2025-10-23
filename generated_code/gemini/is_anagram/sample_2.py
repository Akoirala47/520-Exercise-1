import collections

def is_anagram(a: str, b: str) -> bool:
    def _normalize(s: str) -> str:
        """Helper function to normalize a string by keeping only alphanumeric
        characters and converting them to lowercase."""
        return "".join(char.lower() for char in s if char.isalnum())

    normalized_a = _normalize(a)
    normalized_b = _normalize(b)

    # If the lengths of the normalized strings are different, they cannot be anagrams.
    if len(normalized_a) != len(normalized_b):
        return False

    # Use collections.Counter to get character frequencies for both strings.
    # Anagrams will have identical character counts.
    return collections.Counter(normalized_a) == collections.Counter(normalized_b)
