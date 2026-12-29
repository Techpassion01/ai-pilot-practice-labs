# Build Your First Test Set: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Choose real questions, add difficult ones, write down the right result, and check the set.

## What's inside
| Folder / file | What it is |
|---|---|
| `build_test_set.ipynb` | The notebook of this demo |
| `data/questions_forty.csv` | Forty questions from the desk, invented |
| `data/expected_words.csv` | The chosen questions with kind, right passage, and expected words |
| `data/new_questions.csv` | Twelve added questions |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `build_test_set.ipynb` in this folder.

## Steps (same order as the video)
1. Choose ten questions from the list by yourself. Which kinds are missing?
2. Run the model for ideas and strike out the bad ones.
3. Read the column must: would it accept a right answer in other words?
4. Run the checks and look at the table of kinds.

## Expected output
```
28 questions chosen
40 questions saved in test_set.csv
For daily work: 31 | kept for the last check: 9
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add two questions from your own work with their expected words.
- Find a question whose expected words are too strict.

## What this lab covers
Choose real questions, add difficult ones, write down the right result, and check the set.

## How to run
Follow the steps in this README.
