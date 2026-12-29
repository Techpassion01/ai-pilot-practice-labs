# A One-Hour Feasibility Test: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Test an idea in one hour, against today's way and against the cheapest alternative.

## What's inside
| Folder / file | What it is |
|---|---|
| `one_hour_test.ipynb` | The notebook of this demo |
| `data/` | Ten of the forty questions, with the words a right answer contains |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `one_hour_test.ipynb` in this folder.

## Steps (same order as the video)
1. Write the decision rule before you see any result.
2. Run the desk, the simple rule and the model.
3. Read all ten answers of the model, also the right ones.
4. Take the decision that your rule gives you.

## Expected output
```
The desk today: 9 of 10, 4.0 minutes on average.
The simple rule: 4 of 10.
The model: your own score, then the decision.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add two keywords to the simple rule. How good does it get?
- Take away the policy from the instructions and run the model again.

## What this lab covers
Test an idea in one hour, against today's way and against the cheapest alternative.

## How to run
Follow the steps in this README.
