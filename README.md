Assignment: Prompting, Debugging, and Innovation for Code Generation with LLMs

Quick start

- Create a venv (recommended)
- Install: `pip install -r requirements.txt`
- Set Gemini key: `export GEMINI_API_KEY=...`
- Generate ChatGPT-5 candidates: `python generate_chatgpt5_responses.py --k 3`
- Evaluate ChatGPT-5: `python run_evaluation.py --model chatgpt5 --k 3`
- Generate Gemini candidates: `python run_assignment_gemini.py --k 3`
- Evaluate Gemini: `python run_evaluation.py --model gemini --k 3`
- Results: `evaluation/results_summary.csv` and `evaluation/complete_analysis_*.json`

Notes

- Problems live in `problems/problems.json`.
- Pass@k is 1 if any sample passes all tests for a problem.
- Prompts saved in `prompts/`.
- Debugging and innovation scripts in `debugging/` and `innovation/`.
