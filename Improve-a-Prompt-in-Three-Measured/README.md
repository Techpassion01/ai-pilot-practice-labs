# Improve a Prompt in Three Measured Steps: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Improve a prompt with a test and a log instead of a feeling.

## What's inside
| Folder / file | What it is |
|---|---|
| `prompt_steps.ipynb` | The notebook of this demo |
| `prompts/` | Version 1: the start |
| `data/` | Twelve test questions with the words that must and must not appear |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `prompt_steps.ipynb` in this folder.

## Steps (same order as the video)
1. Read version 1 and guess which questions fail.
2. Run the versions one after the other. Before each run, read what changed.
3. Read the log and say which version you would use.

## Expected output
```
Four lines, one for each version, and a log with the column kept.
Your scores will differ; the way of working stays the same.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Write version 5: change one thing only, and add it to the log.
- Run the best version again tomorrow. How much does the score move without any change?

## What this lab covers
Improve a prompt with a test and a log instead of a feeling.

## How to run
Follow the steps in this README.
