# Present the Pilot and Hand It Over: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match Streamlit and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Present a pilot: a usual case, a dangerous one, one it cannot solve, and the handover.

## What's inside
| Folder / file | What it is |
|---|---|
| `app.py` | The page for the shop lead |
| `check.py` | Tests the folder on a new computer, without a key |
| `run_tests.py` | Runs the twenty test reports with the real model |
| `data/shop_test_set.csv` | Twenty reports with the right action and note |
| `HANDOVER.md` | The read-me for the other team |
| `acceptance.json` | The criteria of checkpoint 2 |
| `repair.py` | The assistant: check, search, form, look-up |
| `knowledge.py` | The search of Section 8, unchanged |
| `data/parts.csv` | Parts with stock and shelf, invented |
| `data/shop_notes_v2.csv` | The same notes with the words people use |
| `.streamlit/config.toml` | Settings of the page: only this computer can open it |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Go into this folder and start the page with `streamlit run app.py`. The browser opens it; stop it with Ctrl+C in the terminal.

## Steps (same order as the video)
1. Start the page and present the four cases aloud, as if Sam were sitting next to you.
2. Say what it cannot do before somebody asks.
3. Run `python check.py`.
4. Read `HANDOVER.md` as the team that receives it.

## Expected output
```
python check.py
ok      packages have the versions of requirements.txt
ok      every note has a part in the list
ok      the search finds the note about hydraulic oil
ok      urgency comes from the table
ok      an injury goes to a person without a model
ok      the page opens
Everything works.
```

## Troubleshooting
- The page does not open by itself -> open the address that the terminal shows, usually http://localhost:8501
- `Port 8501 is already in use` -> another app is still running; stop it with Ctrl+C in its terminal
- `FileNotFoundError` for a file in `data` -> start the app from inside this folder, not from the folder above it
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then stop the page with Ctrl+C in the terminal and start it again
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Choose four cases for your own product: usual, dangerous, unclear, impossible.
- Write the three sentences with which you end the presentation: result, limit, next step.

## What this lab covers
Present a pilot: a usual case, a dangerous one, one it cannot solve, and the handover.

## How to run
Follow the steps in this README.
