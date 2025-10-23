import json
import os
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple, Optional

import pandas as pd


PROBLEMS_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "problems", "problems.json")
GENERATED_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "generated_code")
EVAL_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "evaluation")


@dataclass
class TestResult:
    problem_id: str
    model: str
    sample_path: str
    passed: bool
    error: Optional[str]
    duration_s: float


def load_problems() -> List[Dict[str, Any]]:
    with open(PROBLEMS_PATH, "r") as f:
        problems = json.load(f)
    return problems


def _exec_user_code_and_tests(function_name: str, signature: str, code_body: str, tests: List[str]) -> Tuple[bool, Optional[str]]:
    user_ns: Dict[str, Any] = {}
    full_code = f"""
{signature}
{code_body}
"""
    try:
        exec(full_code, user_ns, user_ns)
    except BaseException as e:  # pragma: no cover
        return False, f"Code execution error: {e}"

    try:
        for t in tests:
            exec(t, user_ns, user_ns)
        return True, None
    except BaseException as e:  # pragma: no cover
        return False, str(e)


def run_tests_on_code(problem: Dict[str, Any], code_str: str) -> Tuple[bool, Optional[str], float]:
    signature = problem["signature"]
    tests: List[str] = problem["tests"]

    body = code_str
    sig_line = signature.strip()
    if code_str.strip().startswith(sig_line):
        body = code_str.split("\n", 1)[1]

    start = time.time()
    passed, error = _exec_user_code_and_tests(problem["function_name"], signature, body, tests)
    duration = time.time() - start
    return passed, error, duration


def evaluate_model(model_name: str, k: int = 3) -> Tuple[pd.DataFrame, List[TestResult]]:
    problems = load_problems()
    results: List[TestResult] = []

    model_root = os.path.join(GENERATED_DIR, model_name)
    if not os.path.isdir(model_root):
        raise FileNotFoundError(f"No generated code found for model '{model_name}' at {model_root}")

    for problem in problems:
        pid = problem["id"]
        sample_dir = os.path.join(model_root, pid)
        if not os.path.isdir(sample_dir):
            continue
        sample_files = sorted([f for f in os.listdir(sample_dir) if f.endswith(".py")])[:k]
        for sf in sample_files:
            path = os.path.join(sample_dir, sf)
            with open(path, "r") as f:
                code = f.read()
            passed, error, duration = run_tests_on_code(problem, code)
            results.append(TestResult(problem_id=pid, model=model_name, sample_path=path, passed=passed, error=error, duration_s=duration))

    rows = []
    for problem in problems:
        pid = problem["id"]
        subset = [r for r in results if r.problem_id == pid]
        pass_any = any(r.passed for r in subset)
        rows.append({
            "problem_id": pid,
            "model": model_name,
            "k": k,
            "pass_at_k": 1 if pass_any else 0,
            "num_samples": len(subset),
            "num_pass": sum(1 for r in subset if r.passed)
        })

    df = pd.DataFrame(rows)

    os.makedirs(EVAL_DIR, exist_ok=True)
    ts = time.strftime("%Y%m%d_%H%M%S")
    df.to_csv(os.path.join(EVAL_DIR, "results_summary.csv"), index=False)

    details = [r.__dict__ for r in results]
    with open(os.path.join(EVAL_DIR, f"complete_analysis_{ts}.json"), "w") as f:
        json.dump(details, f, indent=2)

    return df, results
