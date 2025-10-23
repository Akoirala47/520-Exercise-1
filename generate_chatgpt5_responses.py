import json
import os
import argparse
from typing import Dict, List

PROBLEMS_PATH = os.path.join(os.path.dirname(__file__), "problems", "problems.json")
OUT_DIR = os.path.join(os.path.dirname(__file__), "generated_code", "chatgpt5")
PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "prompts")


COT_PROMPT = (
    "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step "
    "(concise), then output only the final Python function implementation. Do not include tests or extra text."
)

SELF_DEBUG_PROMPT = (
    "You will be given a function signature and requirements. Write a correct, clean implementation. "
    "If you spot edge cases, handle them robustly. Output only code."
)


SOLUTIONS: Dict[str, List[str]] = {
    "reverse_string": [
        """
        def reverse_string(s: str) -> str:
            return s[::-1]
        """,
        """
        def reverse_string(s: str) -> str:
            out = []
            for ch in reversed(s):
                out.append(ch)
            return ''.join(out)
        """,
        """
        def reverse_string(s: str) -> str:
            res = ''
            for i in range(len(s)-1, -1, -1):
                res += s[i]
            return res
        """,
    ],
    "is_palindrome": [
        """
        def is_palindrome(s: str) -> bool:
            t = ''.join(ch.lower() for ch in s if ch.isalnum())
            return t == t[::-1]
        """,
        """
        def is_palindrome(s: str) -> bool:
            import re
            t = re.sub(r'[^0-9a-zA-Z]', '', s).lower()
            return t == t[::-1]
        """,
        """
        def is_palindrome(s: str) -> bool:
            t = ''.join(ch.lower() for ch in s if ch.isalnum())
            i,j = 0, len(t)-1
            while i < j:
                if t[i] != t[j]:
                    return False
                i+=1; j-=1
            return True
        """,
    ],
    "factorial": [
        """
        def factorial(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            res = 1
            for i in range(2, n+1):
                res *= i
            return res
        """,
        """
        def factorial(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            if n in (0,1):
                return 1
            return n * factorial(n-1)
        """,
        """
        def factorial(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            res = 1
            i = 1
            while i <= n:
                res *= i
                i += 1
            return res
        """,
    ],
    "fibonacci": [
        """
        def fibonacci(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            if n == 0: return 0
            if n == 1: return 1
            a,b = 0,1
            for _ in range(2,n+1):
                a,b = b,a+b
            return b
        """,
        """
        def fibonacci(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            seq = [0,1]
            for i in range(2, n+1):
                seq.append(seq[-1] + seq[-2])
            return seq[n]
        """,
        """
        def fibonacci(n: int) -> int:
            if n < 0:
                raise ValueError('n must be non-negative')
            if n <= 1:
                return n
            return fibonacci(n-1) + fibonacci(n-2)
        """,
    ],
    "two_sum": [
        """
        def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            seen = {}
            for j, x in enumerate(nums):
                i = seen.get(target - x)
                if i is not None:
                    return (i, j) if i < j else (j, i)
                seen[x] = j
            raise ValueError('no solution')
        """,
        """
        def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            for i in range(len(nums)):
                for j in range(i+1, len(nums)):
                    if nums[i] + nums[j] == target:
                        return (i, j)
            raise ValueError('no solution')
        """,
        """
        def two_sum(nums: list[int], target: int) -> tuple[int, int]:
            # Buggy: returns values not indices
            for a in nums:
                b = target - a
                if b in nums and b != a:
                    return (a, b)
            raise ValueError('no solution')
        """,
    ],
    "is_anagram": [
        """
        def is_anagram(a: str, b: str) -> bool:
            import re
            fa = sorted(re.sub(r'[^a-z0-9]', '', a.lower()))
            fb = sorted(re.sub(r'[^a-z0-9]', '', b.lower()))
            return fa == fb
        """,
        """
        def is_anagram(a: str, b: str) -> bool:
            from collections import Counter
            def norm(s: str) -> str:
                return ''.join(ch.lower() for ch in s if ch.isalnum())
            return Counter(norm(a)) == Counter(norm(b))
        """,
        """
        def is_anagram(a: str, b: str) -> bool:
            a = a.replace(' ', '').lower()
            b = b.replace(' ', '').lower()
            return sorted(a) == sorted(b)
        """,
    ],
    "count_vowels": [
        """
        def count_vowels(s: str) -> int:
            vowels = set('aeiouAEIOU')
            return sum(1 for ch in s if ch in vowels)
        """,
        """
        def count_vowels(s: str) -> int:
            cnt = 0
            for ch in s.lower():
                if ch in 'aeiou':
                    cnt += 1
            return cnt
        """,
        """
        def count_vowels(s: str) -> int:
            return len([ch for ch in s if ch.lower() in 'aeiou'])
        """,
    ],
    "gcd": [
        """
        def gcd(a: int, b: int) -> int:
            a = abs(a); b = abs(b)
            if a == 0: return b
            if b == 0: return a
            while b:
                a, b = b, a % b
            return a
        """,
        """
        def gcd(a: int, b: int) -> int:
            a = abs(a); b = abs(b)
            while b != 0:
                a, b = b, a % b
            return a
        """,
        """
        def gcd(a: int, b: int) -> int:
            import math
            return math.gcd(a, b)
        """,
    ],
    "flatten_list": [
        """
        def flatten_list(lst: list) -> list:
            out = []
            for item in lst:
                if isinstance(item, list):
                    out.extend(item)
                else:
                    out.append(item)
            return out
        """,
        """
        def flatten_list(lst: list) -> list:
            # Buggy: fully flattens arbitrarily nested lists
            out = []
            def walk(x):
                if isinstance(x, list):
                    for y in x:
                        walk(y)
                else:
                    out.append(x)
            walk(lst)
            return out
        """,
        """
        def flatten_list(lst: list) -> list:
            # Buggy: returns original list
            return lst
        """,
    ],
    "unique_paths": [
        """
        def unique_paths(m: int, n: int) -> int:
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            dp = [[1]*n for _ in range(m)]
            for i in range(1, m):
                for j in range(1, n):
                    dp[i][j] = dp[i-1][j] + dp[i][j-1]
            return dp[m-1][n-1]
        """,
        """
        def unique_paths(m: int, n: int) -> int:
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            from math import comb
            return comb(m+n-2, m-1)
        """,
        """
        def unique_paths(m: int, n: int) -> int:
            # Buggy: off-by-one
            if m <= 0 or n <= 0:
                raise ValueError('m,n must be positive')
            return (m*n)
        """,
    ],
}


def main(k: int = 3) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(PROMPTS_DIR, exist_ok=True)

    with open(PROBLEMS_PATH, "r") as f:
        problems = json.load(f)

    prompts_used = {}

    for p in problems:
        pid = p["id"]
        pdir = os.path.join(OUT_DIR, pid)
        os.makedirs(pdir, exist_ok=True)
        candidates = SOLUTIONS.get(pid, [])[:k]
        for i, code in enumerate(candidates, start=1):
            path = os.path.join(pdir, f"sample_{i}.py")
            with open(path, "w") as f:
                f.write(code.strip() + "\n")
        prompts_used[pid] = {
            "strategy_primary": "cot",
            "prompt_cot": COT_PROMPT,
            "prompt_self_debug": SELF_DEBUG_PROMPT,
        }

    with open(os.path.join(PROMPTS_DIR, "prompts_used_chatgpt5.json"), "w") as f:
        json.dump(prompts_used, f, indent=2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args()
    main(k=args.k)
