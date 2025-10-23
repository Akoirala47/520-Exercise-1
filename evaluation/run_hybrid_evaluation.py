import argparse
import os
import sys
import pandas as pd

THIS_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.dirname(THIS_DIR)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from evaluation.framework import evaluate_model  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs=2, required=True, help="two model names, e.g., chatgpt5 gemini")
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args()

    df1, _ = evaluate_model(args.models[0], k=args.k)
    df2, _ = evaluate_model(args.models[1], k=args.k)

    m1 = df1.set_index("problem_id")["pass_at_k"].to_dict()
    m2 = df2.set_index("problem_id")["pass_at_k"].to_dict()

    problems = sorted(set(m1) | set(m2))
    rows = []
    for pid in problems:
        p1 = int(m1.get(pid, 0))
        p2 = int(m2.get(pid, 0))
        rows.append({
            "problem_id": pid,
            "hybrid_pass": 1 if (p1 or p2) else 0,
            "model_a": args.models[0],
            "model_b": args.models[1]
        })

    hybrid_df = pd.DataFrame(rows)
    print(hybrid_df)


if __name__ == "__main__":
    main()
