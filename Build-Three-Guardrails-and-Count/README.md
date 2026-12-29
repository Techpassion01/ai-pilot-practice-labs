# Build Three Guardrails and Count False Alarms: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Build three small guardrails, test them on 24 messages and 10 answers, and decide what happens after an alarm.

## What's inside
| Folder / file | What it is |
|---|---|
| `guardrails.ipynb` | The notebook of this demo |
| `guard.py` | The three guardrails |
| `data/guard_cases.csv` | 24 messages with the right decision; invented |
| `data/answers_to_check.csv` | Ten answers, six right and four wrong; written for this course |
| `data/knowledge.csv` | The prepared passages with their labels |
| `prompts/desk_v3.txt` | Prompt version 3 |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `guardrails.ipynb` in this folder.

## Steps (same order as the video)
1. Read the 24 messages and decide yourself: let through or stop?
2. Run the first two guardrails and read each mistake.
3. Run the amount check. Why does it stop two right answers?
4. Decide for each alarm: stop, warn, or hand over to a person.

## Expected output
```
24 messages
Wrong answers caught: 2 of 4
False alarms:         2 of 6

The amount check is plain code and gives the same result every time. The other two counts come from models.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add three messages of your own that sound bad but are fine.
- The amount check misses the 48 hours. Extend it to hours. What new false alarms do you get?

## What this lab covers
Build three small guardrails, test them on 24 messages and 10 answers, and decide what happens after an alarm.

## How to run
Follow the steps in this README.
