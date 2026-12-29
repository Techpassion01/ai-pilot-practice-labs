# Quality, Cost and Time in One Table: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Change one thing at a time and put quality, cost and time side by side.

## What's inside
| Folder / file | What it is |
|---|---|
| `trade_off.ipynb` | The notebook of this demo |
| `grade.py` | Four checks for one answer |
| `desk.py` | The assistant: search, then ask |
| `data/test_set.csv` | The test set with forty questions |
| `prompts/desk_v3.txt` | Prompt version 3 |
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
3. Start JupyterLab with `jupyter lab` and open `trade_off.ipynb` in this folder.

## Steps (same order as the video)
1. Write down your own rule: how many of 40, how many seconds?
2. Guess the cheapest and the best set-up.
3. Run the four set-ups.
4. Apply the rule. Do not change it now.

## Expected output
```
40 questions | 22 passages for customers

Then one line for each set-up and the choice.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add a fifth set-up with 8 passages.
- How many cents would you pay to avoid one wrong answer? Use the numbers of Section 5.

## What this lab covers
Change one thing at a time and put quality, cost and time side by side.

## How to run
Follow the steps in this README.
