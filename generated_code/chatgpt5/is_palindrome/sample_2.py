def is_palindrome(s: str) -> bool:
            import re
            t = re.sub(r'[^0-9a-zA-Z]', '', s).lower()
            return t == t[::-1]
