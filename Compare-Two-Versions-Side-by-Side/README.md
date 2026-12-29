# Compare Two Versions Side by Side: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Compare two prompt versions and read the changed answers, not only the totals.

## What's inside
| Folder / file | What it is |
|---|---|
| `compare_versions.ipynb` | The notebook of this demo |
| `desk.py` | The assistant: search, then ask |
| `grade.py` | Four checks for one answer |
| `data/test_set.csv` | The test set with forty questions |
| `prompts/desk_v3.txt` | Prompt version 3 |
| `prompts/desk_v5.txt` | Prompt version 5: version 3 plus a rule for gaps |
| `knowledge.py` | Builds the knowledge store and searches it |
| `data/knowledge.csv` | The prepared passages with their labels |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `compare_versions.ipynb` in this folder.

## Steps (same order as the video)
1. Guess which kind of question gets better, and which could get worse.
2. Run both versions.
3. Read the worse answers first.
4. Run version 5 against itself before you believe a small difference.

## Expected output
```
v3 passed <number> of 40
v5 passed <number> of 40
Then the table of changes, the changed answers, and the second run.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Compare version 3 with a version of your own. Change one thing only.
- Would you release version 5? Write your rule first, then look at the table.

## What this lab covers
Compare two prompt versions and read the changed answers, not only the totals.

## How to run
Follow the steps in this README.
