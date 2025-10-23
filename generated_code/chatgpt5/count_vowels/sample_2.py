def count_vowels(s: str) -> int:
            cnt = 0
            for ch in s.lower():
                if ch in 'aeiou':
                    cnt += 1
            return cnt
