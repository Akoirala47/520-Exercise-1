def is_anagram(a: str, b: str) -> bool:
            a = a.replace(' ', '').lower()
            b = b.replace(' ', '').lower()
            return sorted(a) == sorted(b)
