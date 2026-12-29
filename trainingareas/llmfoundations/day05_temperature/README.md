# Day 5: system prompt, user prompt and temperature

## Question
Does temperature change an answer that must stay faithful to a given context?

## Setup (mini "fake RAG")
- `context.txt`: a short made-up company policy, used as the context.
- The system prompt tells the model to answer only from that context, or reply `NOT IN CONTEXT`.
- 5 questions: 3 answerable and 2 that are NOT in the context (these test hallucination).
- Each question runs 3 times at temperature 0.2 and 3 times at 1.0.

## Run it
```bash
uv add google-genai python-dotenv
cp .env.example .env        # then put your real key in .env
uv run python temperature_experiment.py
```

## My results (real numbers from my run on [DATE])
| Temperature | Passed |
|---|---|---|
| 0.2 | [0/15] |
| 1.0 | [0/15] |

Model used:gemini-3.5-flash

## Limits
- Only 5 questions and 3 runs each, so this shows a pattern, not a proof.
- The pass check looks for a keyword, so a correct answer worded differently counts as a fail.
- Results differ between models and between days.
