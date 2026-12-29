# An Action That Waits for Approval: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match Streamlit and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Follow a change from the customer's message to the decision of a person.

## What's inside
| Folder / file | What it is |
|---|---|
| `app.py` | The page with two sides: customer and rental desk |
| `changes.py` | Tools for a change, and the only place that writes to the reservation system |
| `review.py` | The page of the person who decides |
| `desk_server.py` | The test copy of the reservation system; runs only on your computer |
| `desk_tools.py` | The look-up tools; they only read |
| `data/fleet.csv` | Sample price list |
| `data/reservations.csv` | Sample reservations, invented |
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
1. Find the only function that writes to the reservation system.
2. Start the page and ask for a longer rental as the customer.
3. Switch to Olivia, compare the message with the proposal, and approve it.
4. Ask for a second change and say no, with a reason.

## Expected output
```
number  person       reservation  new_return  outcome
1       Olivia Hart  R-4107       2027-02-06  changed
2       Olivia Hart  R-4107       2027-02-20  rejected
```

## Troubleshooting
- The page does not open by itself -> open the address that the terminal shows, usually http://localhost:8501
- `Port 8501 is already in use` -> another app is still running; stop it with Ctrl+C in its terminal
- `FileNotFoundError` for a file in `data` -> start the app from inside this folder, not from the folder above it
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then stop the page with Ctrl+C in the terminal and start it again
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Write 'two days longer' instead of a date. Is the proposal right?
- What would you show the reviewer in your own product, so that nobody approves without looking?

## What this lab covers
Follow a change from the customer's message to the decision of a person.

## How to run
Follow the steps in this README.
