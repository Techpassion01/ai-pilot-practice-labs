# Checkpoint 3, Build from Known Parts: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
List what you already have, build the small rest, and test the search before the model.

## What's inside
| Folder / file | What it is |
|---|---|
| `build_repair.ipynb` | The notebook of this demo |
| `repair.py` | The assistant: check, search, form, look-up |
| `knowledge.py` | The search of Section 8, unchanged |
| `data/parts.csv` | Parts with stock and shelf, invented |
| `data/shop_notes.csv` | Sixteen shop notes with urgency, first check and part; invented |
| `data/shop_test_set.csv` | Twenty reports with the right action and note |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `build_repair.ipynb` in this folder.

## Steps (same order as the video)
1. Write the list of parts yourself: what stays, what changes, what is not needed?
2. Build it or draw the steps, then compare.
3. Test the search before you spend a cent on the model.
4. Send a report of your own through.

## Expected output
```
Right note among the four found: 14 of 16
Not found: T14 (N-09) and T16 (N-10)

The action and the sentence of the first two reports come from the model.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Why does the code, and not the model, set the urgency?
- Which part would you need for reports with a photo?

## What this lab covers
List what you already have, build the small rest, and test the search before the model.

## How to run
Follow the steps in this README.
