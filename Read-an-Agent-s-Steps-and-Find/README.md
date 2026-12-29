# Read an Agent's Steps and Find the First Mistake: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Look behind the answer: which step went wrong first, and what repairs it?

## What's inside
| Folder / file | What it is |
|---|---|
| `read_steps.ipynb` | The notebook of this demo |
| `data/saved_runs.json` | Five saved runs of an early agent; invented mistakes, real tool results |
| `data/right_steps.json` | The steps a person would have taken |
| `agent.py` | The agent: a loop with tools and limits |
| `desk_tools.py` | The look-up tools; they only read |
| `data/fleet.csv` | Sample price list |
| `data/reservations.csv` | Sample reservations, invented |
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
3. Start JupyterLab with `jupyter lab` and open `read_steps.ipynb` in this folder.

## Steps (same order as the video)
1. Read only the five answers and write down which one you trust.
2. Read the steps of run 2 and find the mistake by eye.
3. Run the comparison for all five.
4. Repair the cause of run 3 and test it three times.

## Expected output
```
R1 | no mistake
R2 | step 1: equipment_no is SL-19, right is SL-26
R3 | step 1: first_day is 2025-06-13, right is 2027-02-04
R4 | step 1 is missing: search_documents
R5 | the steps are right, the answer is not: it must hold 'February 9'
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Which repair fits run 2: a better description, a question back, or another model?
- Write the right steps for a question of your own product.

## What this lab covers
Look behind the answer: which step went wrong first, and what repairs it?

## How to run
Follow the steps in this README.
