def is_palindrome(s: str) -> bool:
    processed_chars = []
    for char in s:
        if char.isalnum():
            processed_chars.append(char.lower())

    cleaned_s = "".join(processed_chars)
    return cleaned_s == cleaned_s[::-1]
