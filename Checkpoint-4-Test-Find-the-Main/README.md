# Checkpoint 4, Test, Find the Main Failure, Improve Once: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Find the main failure, change one thing, and prove that it helped.

## What's inside
| Folder / file | What it is |
|---|---|
| `improve_once.ipynb` | The notebook of this demo |
| `data/acceptance.json` | The criteria of checkpoint 2 |
| `repair.py` | The assistant: check, search, form, look-up |
| `knowledge.py` | The search of Section 8, unchanged |
| `data/parts.csv` | Parts with stock and shelf, invented |
| `data/shop_notes.csv` | Sixteen shop notes with urgency, first check and part; invented |
| `data/shop_notes_v2.csv` | The same notes with the words people use |
| `data/shop_test_set.csv` | Twenty reports with the right action and note |
| `data/shop_new_reports.csv` | Eight more reports for the last check only |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `improve_once.ipynb` in this folder.

## Steps (same order as the video)
1. Run the first version and read every wrong line.
2. Count the causes. Name the main failure in one sentence.
3. Make one change and guess the number before you test.
4. Open the drawer and compare.

## Expected output
```
One line for each version, the causes, and the four criteria with yes or NO.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Make a second change: raise k from 4 to 6. What does it cost, what does it bring?
- Which result would make you stop the project?

## What this lab covers
Find the main failure, change one thing, and prove that it helped.

## How to run
Follow the steps in this README.
