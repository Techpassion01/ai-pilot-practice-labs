# Let a Model Grade, and Check the Grader: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Write a grader with clear rules, and test the grader before you trust it.

## What's inside
| Folder / file | What it is |
|---|---|
| `model_grader.ipynb` | The notebook of this demo |
| `data/olivia_judgments.csv` | Twenty answers judged by a person, with reasons |
| `data/saved_v3.csv` | Forty saved answers, written for this course; sample data |
| `data/test_set.csv` | The test set with forty questions |
| `data/rental_policy.md` | Sample rental policy, version 4 |
| `data/fleet.csv` | Sample price list |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `model_grader.ipynb` in this folder.

## Steps (same order as the video)
1. Judge the twenty answers yourself before you open Olivia's file.
2. Run the vague grader, then the clear one.
3. Read each disagreement and decide who is right.
4. Run the grader twice.

## Expected output
```
grader 1: agrees with Olivia <number> of 20 | ...
grader 2: agrees with Olivia <number> of 20 | ...
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Remove the documents from grader 2. Which answers does it now let through?
- Add ten answers of your own and check the grader again.

## What this lab covers
Write a grader with clear rules, and test the grader before you trust it.

## How to run
Follow the steps in this README.
