def is_anagram(a: str, b: str) -> bool:
            from collections import Counter
            def norm(s: str) -> str:
                return ''.join(ch.lower() for ch in s if ch.isalnum())
            return Counter(norm(a)) == Counter(norm(b))
