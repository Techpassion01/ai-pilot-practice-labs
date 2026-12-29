# Make a Safe Change in the Customer's System: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Separate preparing from changing, ask for an approval, and make a repeated request harmless.

## What's inside
| Folder / file | What it is |
|---|---|
| `safe_change.ipynb` | The notebook of this demo |
| `desk_server.py` | The test copy of the reservation system; runs only on your computer |
| `desk_tools.py` | The look-up tools; they only read |
| `data/fleet.csv` | Sample price list |
| `data/reservations.csv` | Sample reservations, invented |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `safe_change.ipynb` in this folder.

## Steps (same order as the video)
1. Start the test desk and read one reservation.
2. Send the risky request twice and look at the date.
3. Let the model prepare the change. Check that the system is still the same.
4. Approve it, send it twice, and read it back.
5. Try the change that must fail.

## Expected output
```
attempt 1 | 200 | return date: 2027-02-06
attempt 2 | 200 | return date: 2027-02-08
Wanted: two days more, 2027-02-06

This is the risky request. The safe one shows the same date twice.
```

## Troubleshooting
- The notebook cannot start the test desk -> restart the kernel; an old one may still be running
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Change the name in `approved_by` to your own. What does the system say?
- Send a third change with another date. How does the list of changes look?

## What this lab covers
Separate preparing from changing, ask for an approval, and make a repeated request harmless.

## How to run
Follow the steps in this README.
