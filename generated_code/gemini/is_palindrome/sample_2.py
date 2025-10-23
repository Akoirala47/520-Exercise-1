def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        # Move left pointer until it points to an alphanumeric character
        while left < right and not s[left].isalnum():
            left += 1
        
        # Move right pointer until it points to an alphanumeric character
        while left < right and not s[right].isalnum():
            right -= 1
        
        # If both pointers point to alphanumeric characters and haven't crossed
        if left < right:
            # Compare characters ignoring case
            if s[left].lower() != s[right].lower():
                return False
            
            # Move pointers inward
            left += 1
            right -= 1
    
    # If the loop completes, it means all alphanumeric characters matched
    return True
