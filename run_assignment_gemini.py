import argparse
import json
import os
from typing import Any, Dict

import google.generativeai as genai

PROBLEMS_PATH = os.path.join(os.path.dirname(__file__), "problems", "problems.json")
OUT_DIR = os.path.join(os.path.dirname(__file__), "generated_code", "gemini")
PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "prompts")

SYSTEM_PROMPT = (
    "You are a precise Python coding assistant. You must output ONLY a Python function implementation "
    "matching the provided signature. Do not include tests or explanations."
)

USER_TEMPLATE = (
    "Problem: {title}\n\n"
    "Description: {description}\n\n"
    "Signature: {signature}\n\n"
    "Constraints: Write clean, efficient, and correct code. Handle edge cases. Output only code."
)


def strip_code_fences(text: str) -> str:
    t = text.strip()
    if t.startswith("```"):
        t = t[3:]
        if t.startswith("python"):
            t = t[len("python"):]
        if t.endswith("```"):
            t = t[:-3]
    return t.strip()


def ensure_dirs() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(PROMPTS_DIR, exist_ok=True)


def pick_model(api_key: str):
    genai.configure(api_key=api_key)
    last_err: Exception | None = None
    try:
        models = list(genai.list_models())
        for m in models:
            name = getattr(m, "name", "") or ""
            methods = set(getattr(m, "supported_generation_methods", []) or [])
            if "generateContent" in methods and name:
                try:
                    model = genai.GenerativeModel(name)
                    _ = model.generate_content("ok")
                    return model
                except Exception as e:
                    last_err = e
                    continue
    except Exception as e:
        last_err = e
    raise RuntimeError(f"Could not find a working Gemini model via list_models. Last error: {last_err}")


def main(k: int = 3) -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set. Export it or create a .env file.")

    model = pick_model(api_key)

    ensure_dirs()

    with open(PROBLEMS_PATH, "r") as f:
        problems = json.load(f)

    prompts_used: Dict[str, Any] = {}

    for p in problems:
        pid = p["id"]
        pdir = os.path.join(OUT_DIR, pid)
        os.makedirs(pdir, exist_ok=True)

        user_prompt = USER_TEMPLATE.format(
            title=p["title"], description=p["description"], signature=p["signature"]
        )

        prompts_used[pid] = {"system": SYSTEM_PROMPT, "user": user_prompt}

        full_prompt = SYSTEM_PROMPT + "\n\n" + user_prompt

        for i in range(1, k + 1):
            resp = model.generate_content(full_prompt)
            code = strip_code_fences(resp.text or "")
            path = os.path.join(pdir, f"sample_{i}.py")
            with open(path, "w") as f:
                f.write(code.strip() + "\n")

    with open(os.path.join(PROMPTS_DIR, "prompts_used_gemini.json"), "w") as f:
        json.dump(prompts_used, f, indent=2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    args = ap.parse_args()
    main(k=args.k)
