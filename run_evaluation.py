import argparse
from evaluation.framework import evaluate_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="model name directory under generated_code/")
    parser.add_argument("--k", type=int, default=3)
    args = parser.parse_args()

    df, _ = evaluate_model(args.model, k=args.k)
    print(df)


if __name__ == "__main__":
    main()
