# Look Up a Customer Record with a Tool: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Give the model one look-up tool, follow the three steps, and keep other customers' records closed.

## What's inside
| Folder / file | What it is |
|---|---|
| `look_up.ipynb` | The notebook of this demo |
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
3. Start JupyterLab with `jupyter lab` and open `look_up.ipynb` in this folder.

## Steps (same order as the video)
1. Call the tool yourself first. What does it return for a wrong number?
2. Read the description: this is all the model knows about the tool.
3. Run the three steps one by one and say after each one who has acted, the model or the code.
4. Ask for a record of another customer.

## Expected output
```
{'reservation_no': 'R-4107', 'equipment_no': 'SL-19', 'name': 'Scissor lift 19 ft', 'units': 1, 'pickup': '2027-02-01', 'return': '2027-02-04', 'status': 'out'}

This first line is the same for you. The answers of the model are worded differently.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Make the description worse: remove the sentence 'Use it when the customer gives a reservation number.' What changes?
- Ask about two reservations in one message. What does the function need?

## What this lab covers
Give the model one look-up tool, follow the three steps, and keep other customers' records closed.

## How to run
Follow the steps in this README.
