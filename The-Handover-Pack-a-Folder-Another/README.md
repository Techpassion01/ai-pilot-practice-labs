# The Handover Pack, a Folder Another Team Can Run: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Build a handover pack, find what must not be in it, and test it like the team that receives it.

## What's inside
| Folder / file | What it is |
|---|---|
| `handover_pack.ipynb` | The notebook of this demo |
| `project/app.py` | The complete assistant |
| `project/logbook.py` | Writes, reads and deletes the log lines |
| `project/assistant.py` | Conversation in, answer with its passages out |
| `project/mask.py` | mask() of Section 12 |
| `project/guard.py` | The amount check of Section 12 |
| `project/data/contacts.csv` | Names from the customer list, invented |
| `project/changes.py` | Tools for a change, and the only place that writes to the reservation system |
| `project/review.py` | The page of the person who decides |
| `project/desk_server.py` | The test copy of the reservation system; runs only on your computer |
| `project/desk_tools.py` | The look-up tools; they only read |
| `project/data/fleet.csv` | Sample price list |
| `project/data/reservations.csv` | Sample reservations, invented |
| `project/.streamlit/config.toml` | Settings of the page: only this computer can open it |
| `project/desk.py` | The assistant: search, then ask |
| `project/prompts/desk_v3.txt` | Prompt version 3 |
| `project/knowledge.py` | Builds the knowledge store and searches it |
| `project/data/knowledge.csv` | The prepared passages with their labels |
| `project/requirements.txt` | Packages of the course, with their versions |
| `project/.env.example` | Pattern for the .env file; holds no key |
| `project/helper.py` | ask(): sends one question and measures the call |
| `project/check.py` | Tests the folder on a new computer, without a key |
| `project/run_tests.py` | Runs the forty test questions with the real model |
| `project/grade.py` | Four checks for one answer |
| `project/tests/test_set.csv` | The test set with forty questions |
| `project/README.md` | The read-me for the other team |
| `project/LOG_FORMAT.md` | Every value of the log |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `handover_pack.ipynb` in this folder.

## Steps (same order as the video)
1. Look at the project folder. Which three files must not leave your computer?
2. Build the pack and run the check.
3. Repair, build again, check again.
4. Read the read-me as if you had never seen the project. What is missing?

## Expected output
<!-- expected: handover_pack -->
```text
.env
.env.example
.streamlit/config.toml
app.py
assistant.py
changes.py
check.py
data/contacts.csv
data/fleet.csv
data/knowledge.csv
data/reservations.csv
desk.py
desk_server.py
desk_tools.py
grade.py
guard.py
helper.py
knowledge.py
LOG_FORMAT.md
logbook.py
mask.py
pilot_log.jsonl
prompts/desk_v3.txt
prompts/notes.txt
README.md
requirements.txt
review.py
run_tests.py
tests/test_set.csv

28 files in the pack

PROBLEM prompts/notes.txt: looks like a key
PROBLEM prompts/notes.txt: a private phone number, 555-0128
2 problem(s).

27 files in the pack
Clean.

# Rental desk assistant

Answers questions of customers from the rental policy and the price list, prepares later return dates, and hands over to the desk.
It never changes a reservation by itself: Olivia Hart approves every change.

## Start it
1. Python 3.14. In this folder: `py install 3.14`, `py -V:3.14 --version`, `py -V:3.14 -m venv .venv` (macOS and Linux: `python3.14 -m venv .venv`), activate it, `python -m pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and write your own key into it.
3. `python check.py` tests the folder without a key. `streamlit run app.py` opens the page.

## Where things are
| File | What it is |
|---|---|
| `app.py`, `review.py` | The pages |
| `assistant.py`, `changes.py` | Answers, and changes with approval. The prompt version stands in `assistant.py` |
| `helper.py` | The model name and its prices, in one place |
| `prompts/` | The instructions. A new version gets a new number, the old one stays |
| `data/knowledge.csv` | What the assistant knows. New policy: change this file, then run the tests |
| `tests/test_set.csv`, `run_tests.py` | Forty questions with the right content |
| `LOG_FORMAT.md` | Every value of the log |

## Before every change
Run `python run_tests.py`. At least 36 of 40 must be right. Read what got worse, not only the total.

## When something goes wrong
1. Wrong answers: set the last good prompt version in `assistant.py` and start the page again.
2. The model service is down: the page shows the phone number of the desk by itself.
3. A customer sees data of somebody else: stop the page first, the

ok      packages have the versions of requirements.txt
ok      prompt version v3 is there
ok      the search finds the delivery rule
ok      a phone number is masked
ok      the test set has forty questions
ok      the page opens
Everything works.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Give the pack to a colleague. How long does it take until the page opens?
- Write the read-me of a product you know: start, change, stop, limits.

## What this lab covers
Build a handover pack, find what must not be in it, and test it like the team that receives it.

## How to run
Follow the steps in this README.
