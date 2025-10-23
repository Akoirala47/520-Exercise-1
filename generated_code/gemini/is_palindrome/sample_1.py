def is_palindrome(s: str) -> bool:
    """
    Checks if a string is a palindrome, considering only alphanumeric characters
    and ignoring case.

    Args:
        s: The input string.

    Returns:
        True if s is a palindrome, False otherwise.
    """
    left, right = 0, len(s) - 1

    while left < right:
        # Move the left pointer until it finds an alphanumeric character
        while left < right and not s[left].isalnum():
            left += 1
        
        # Move the right pointer until it finds an alphanumeric character
        while left < right and not s[right].isalnum():
            right -= 1
        
        # If pointers haven't crossed and both point to alphanumeric characters
        if left < right:
            # Compare the characters ignoring case
            if s[left].lower() != s[right].lower():
                return False
            
            # Move both pointers inwards
            left += 1
            right -= 1
            
    return True
