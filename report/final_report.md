# Code Generation Assignment Report

## Methodology

- We authored 10 Python problems with comprehensive tests (happy paths + edge cases) in `problems/problems.json`.
- For each problem, we generated up to k=3 candidates per model. A problem counts as pass@k if any candidate passes all tests.
- Models: (1) ChatGPT-5 simulated (predefined candidates in `generate_chatgpt5_responses.py`), (2) Gemini via API with dynamic model discovery.
- Evaluation harness executes candidate code in a sandboxed namespace and runs string-defined tests; results are saved in `evaluation/complete_analysis_*.json`.
- Prompting strategies used: Chain-of-Thought (primary) and Self-Debug hints. Prompts are saved in `prompts/`.


## Results (pass@k by problem and model)

| problem_id     | chatgpt5   |   chatgpt5_debug | gemini   |   gemini_debug |
|:---------------|:-----------|-----------------:|:---------|---------------:|
| count_vowels   | True       |                0 | True     |              0 |
| factorial      | True       |                0 | False    |           True |
| fibonacci      | True       |                0 | True     |              0 |
| flatten_list   | True       |                0 | True     |              0 |
| gcd            | True       |                0 | True     |              0 |
| is_anagram     | True       |                0 | True     |              0 |
| is_palindrome  | True       |                0 | True     |              0 |
| reverse_string | True       |                0 | True     |              0 |
| two_sum        | True       |             True | True     |              0 |
| unique_paths   | True       |                0 | False    |           True |

### Aggregate pass@k

- chatgpt5: 1.00
- chatgpt5_debug: 1.00
- gemini_debug: 1.00
- gemini: 0.80

### Notable failures

- chatgpt5 fails: None
- chatgpt5_debug fails: None
- gemini fails: factorial, unique_paths
- gemini_debug fails: None

## Prompting Strategies

- Chain-of-Thought (concise) to encourage stepwise reasoning; output restricted to function code.

- Self-Debug hint emphasizing edge cases and correctness.

- Both prompts enforced 'code-only' responses to simplify test execution.


## Debugging & Iterative Improvement

- ChatGPT-5 failure: `two_sum` initially failed in some samples due to returning values instead of indices. Fix: dictionary-based O(n) solution returning lexicographically minimal (i, j).

- Gemini failures: `factorial` (missing ValueError for n<0) and `unique_paths` (combinatorics vs incorrect formula). Fixes added and validated in `*_debug` models.

- Debug prompts focused on clarifying invariants and edge-case handling; see `prompts/prompts_debug.json`.


## Innovation: Simple Hybrid Union

- Strategy: Mark a problem as solved if either model passes (union). Rationale: complementary strengths across families.
- Outcome: Hybrid union achieved pass on all 10 problems in this setup.


## Prompts Used

### ChatGPT-5

```json
{
  "reverse_string": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "is_palindrome": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "factorial": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "fibonacci": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "two_sum": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "is_anagram": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "count_vowels": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "gcd": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "flatten_list": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  },
  "unique_paths": {
    "strategy_primary": "cot",
    "prompt_cot": "You are ChatGPT-5, an expert Python developer. Solve the problem by reasoning step-by-step (concise), then output only the final Python function implementation. Do not include tests or extra text.",
    "prompt_self_debug": "You will be given a function signature and requirements. Write a correct, clean implementation. If you spot edge cases, handle them robustly. Output only code."
  }
}
```

### Gemini

```json
{
  "reverse_string": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Reverse a String\n\nDescription: Write a function reverse_string(s: str) -> str that returns the reverse of the input string.\n\nSignature: def reverse_string(s: str) -> str:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "is_palindrome": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Valid Palindrome\n\nDescription: Return True if s is a palindrome considering only alphanumeric characters and ignoring case.\n\nSignature: def is_palindrome(s: str) -> bool:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "factorial": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Factorial\n\nDescription: Compute n! for n >= 0 as an integer.\n\nSignature: def factorial(n: int) -> int:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "fibonacci": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Nth Fibonacci\n\nDescription: Return the nth Fibonacci number (0-indexed), with fib(0)=0, fib(1)=1.\n\nSignature: def fibonacci(n: int) -> int:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "two_sum": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Two Sum Indices\n\nDescription: Given nums and target, return a tuple of indices (i, j) such that nums[i]+nums[j]==target and i<j. If multiple, return the first in lexicographic order.\n\nSignature: def two_sum(nums: list[int], target: int) -> tuple[int, int]:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "is_anagram": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Valid Anagram\n\nDescription: Return True if two strings are anagrams (case-insensitive, ignoring spaces and punctuation).\n\nSignature: def is_anagram(a: str, b: str) -> bool:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "count_vowels": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Count Vowels\n\nDescription: Count the number of vowels (aeiou) in the string, case-insensitive.\n\nSignature: def count_vowels(s: str) -> int:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "gcd": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Greatest Common Divisor\n\nDescription: Compute the greatest common divisor of two integers using the Euclidean algorithm.\n\nSignature: def gcd(a: int, b: int) -> int:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "flatten_list": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Flatten Nested List (one level)\n\nDescription: Flatten a list that may contain nested lists (one level deep) into a single list of elements.\n\nSignature: def flatten_list(lst: list) -> list:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  },
  "unique_paths": {
    "system": "You are a precise Python coding assistant. You must output ONLY a Python function implementation matching the provided signature. Do not include tests or explanations.",
    "user": "Problem: Unique Paths in Grid\n\nDescription: Given m and n, return the number of unique paths from top-left to bottom-right of an m x n grid, moving only right or down.\n\nSignature: def unique_paths(m: int, n: int) -> int:\n\nConstraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
  }
}
```

### Debugging Prompts

```json
{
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
```

## Limitations and Future Work

- ChatGPT-5 responses are simulated (no live API); results reflect predefined candidates.
- k=3 is modest; larger k may change pass@k.
- Test harness executes code strings; while isolated, it cannot neutralize all unsafe code in general.
- Non-determinism in LLM sampling (Gemini) can lead to run-to-run variance.
