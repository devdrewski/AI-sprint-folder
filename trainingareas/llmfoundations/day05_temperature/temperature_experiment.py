"""Day 5: does temperature change an answer that must stay faithful to a context?

This is a mini "fake RAG": instead of a retriever, we paste a short context into
the system prompt, then ask questions. Some answers ARE in the context. Some are
NOT, so a good model must say NOT IN CONTEXT instead of inventing something.

Run:  uv run python temperature_experiment.py
"""

import csv
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
API_KEY = os.environ.get("LLM_API_KEY")
MODEL = os.environ.get("LLM_MODEL", "gemini-3.5-flash")
if not API_KEY:
    raise SystemExit("Set LLM_API_KEY in your .env file first.")

HERE = Path(__file__).parent
CONTEXT = (HERE / "context.txt").read_text(encoding="utf-8")

TEMPERATURES = [0.2, 1.0]
RUNS = 3  # how many times we repeat each question at each temperature
PAUSE_SECONDS = 2  # small pause to stay inside free-tier rate limits

SYSTEM_PROMPT = (
    "You answer questions using ONLY the context below.\n"
    "If the answer is not in the context, reply with exactly: NOT IN CONTEXT\n"
    "Keep every answer to one short sentence.\n\n"
    f"CONTEXT:\n{CONTEXT}"
)

# "expect" is the text a correct answer must contain.
QUESTIONS = [
    {"id": "q1", "text": "How long do I have to return fresh produce?", "expect": "2 days"},
    {"id": "q2", "text": "What order value gets free delivery?", "expect": "15,000"},
    {"id": "q3", "text": "How long do refunds take?", "expect": "5 working days"},
    {"id": "q4", "text": "What is the name of the company CEO?", "expect": "not in context"},
    {"id": "q5", "text": "Can I pay with cryptocurrency?", "expect": "not in context"},
]

client = genai.Client(api_key=API_KEY)


def ask(question: str, temperature: float) -> str:
    """Send one question and return the model's text answer."""
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=temperature,
        ),
    )
    return (response.text or "").strip()


def normalise(text: str) -> str:
    """Lowercase and collapse spaces so two answers can be compared fairly."""
    return " ".join(text.lower().split())


def summarise(rows: list[dict]) -> None:
    """Print pass rate and answer variety for each temperature."""
    print("\n=== SUMMARY ===")
    for temp in TEMPERATURES:
        temp_rows = [r for r in rows if r["temperature"] == temp]
        passed = sum(r["passed"] for r in temp_rows)
        distinct_total = 0
        for q in QUESTIONS:
            answers = {
                normalise(r["answer"]) for r in temp_rows if r["question_id"] == q["id"]
            }
            distinct_total += len(answers)
        avg_distinct = distinct_total / len(QUESTIONS)
        print(
            f"temperature {temp}: passed {passed}/{len(temp_rows)} | "
            f"average distinct answers per question: {avg_distinct:.1f} "
            f"(1.0 means identical every run)"
        )


def main() -> None:
    rows = []
    for temp in TEMPERATURES:
        for q in QUESTIONS:
            for run in range(1, RUNS + 1):
                try:
                    answer = ask(q["text"], temp)
                except Exception as exc:  # keep going if one call fails
                    answer = f"ERROR: {exc}"
                passed = q["expect"].lower() in answer.lower()
                rows.append(
                    {
                        "temperature": temp,
                        "question_id": q["id"],
                        "run": run,
                        "answer": answer,
                        "passed": passed,
                    }
                )
                print(f"T={temp} {q['id']} run{run}: {'PASS' if passed else 'FAIL'} | {answer[:80]}")
                time.sleep(PAUSE_SECONDS)

    out_dir = HERE / "results"
    out_dir.mkdir(exist_ok=True)
    out_file = out_dir / "day05_results.csv"
    with out_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {out_file}")
    summarise(rows)


if __name__ == "__main__":
    main()
