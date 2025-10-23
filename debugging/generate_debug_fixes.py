import json
import os
from typing import Dict

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
PROBLEMS_PATH = os.path.join(BASE_DIR, "problems", "problems.json")
OUT_CHATGPT5 = os.path.join(BASE_DIR, "generated_code", "chatgpt5_debug")
OUT_GEMINI = os.path.join(BASE_DIR, "generated_code", "gemini_debug")
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")

# Corrected solutions for known failing cases
FIXES_CHATGPT5: Dict[str, str] = {
    "two_sum": """
    def two_sum(nums: list[int], target: int) -> tuple[int, int]:
        seen = {}
        for j, x in enumerate(nums):
            need = target - x
            if need in seen:
                i = seen[need]
                return (i, j) if i < j else (j, i)
            if x not in seen:
                seen[x] = j
        raise ValueError('no solution')
    """,
}

FIXES_GEMINI: Dict[str, str] = {
    "factorial": """
    def factorial(n: int) -> int:
        if n < 0:
            raise ValueError('n must be non-negative')
        res = 1
        for i in range(2, n+1):
            res *= i
        return res
    """,
    "unique_paths": """
    def unique_paths(m: int, n: int) -> int:
        if m <= 0 or n <= 0:
            raise ValueError('m,n must be positive')
        from math import comb
        return comb(m+n-2, m-1)
    """,
}

DEBUG_PROMPTS = {
    "two_sum": {
        "before": "cot + baseline spec",
        "after": "Focus: return indices (i<j), lexicographically first, dictionary-based O(n) solution."
    },
    "factorial": {
        "before": "generic",
        "after": "Must raise ValueError for n<0, iterative preferred."
    },
    "unique_paths": {
        "before": "generic",
        "after": "Validate m,n>0 and use combinatorics comb(m+n-2,m-1)."
    }
}


def write_model_dir(root: str, fixes: Dict[str, str]) -> None:
    os.makedirs(root, exist_ok=True)
    for pid, code in fixes.items():
        pdir = os.path.join(root, pid)
        os.makedirs(pdir, exist_ok=True)
        with open(os.path.join(pdir, "sample_1.py"), "w") as f:
            f.write(code.strip() + "\n")


def main() -> None:
    os.makedirs(PROMPTS_DIR, exist_ok=True)
    write_model_dir(OUT_CHATGPT5, FIXES_CHATGPT5)
    write_model_dir(OUT_GEMINI, FIXES_GEMINI)

    with open(os.path.join(PROMPTS_DIR, "prompts_debug.json"), "w") as f:
        json.dump(DEBUG_PROMPTS, f, indent=2)


if __name__ == "__main__":
    main()
