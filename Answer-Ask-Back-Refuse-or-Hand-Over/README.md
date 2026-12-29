# Answer, Ask Back, Refuse or Hand Over: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Write one rule with four behaviors and see how well the assistant follows it.

## What's inside
| Folder / file | What it is |
|---|---|
| `four_behaviors.ipynb` | The notebook of this demo |
| `prompts/` | The rule with the four behaviors |
| `data/` | Ten questions with the expected behavior |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `four_behaviors.ipynb` in this folder.

## Steps (same order as the video)
1. Decide for each of the ten questions what you expect, before you run anything.
2. Run the ten questions and compare.
3. Read the wrong ones first. Is the answer wrong, or your expectation?

## Expected output
```
Right behavior: <number> of 10

Then one short answer for each behavior, and a list of the wrong ones.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Write a condition for a fifth behavior that your own product needs.
- Swap the order of the four behaviors in the rule and test again.

## What this lab covers
Write one rule with four behaviors and see how well the assistant follows it.

## How to run
Follow the steps in this README.
