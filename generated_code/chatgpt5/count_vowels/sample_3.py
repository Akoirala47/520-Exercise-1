def count_vowels(s: str) -> int:
            return len([ch for ch in s if ch.lower() in 'aeiou'])
