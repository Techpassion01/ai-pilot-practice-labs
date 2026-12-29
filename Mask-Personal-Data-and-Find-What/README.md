# Mask Personal Data and Find What Slips Through: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Mask personal data with simple patterns and a list of names, and measure what is left.

## What's inside
| Folder / file | What it is |
|---|---|
| `mask_data.ipynb` | The notebook of this demo |
| `mask.py` | mask() and unmask() |
| `data/private_messages.csv` | Twelve messages with invented personal data |
| `data/contacts.csv` | Names from the customer list, invented |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `mask_data.ipynb` in this folder.

## Steps (same order as the video)
1. Read the twelve messages and mark every piece of personal data by hand.
2. Run the two patterns. What is left?
3. Add the names. What is still left, and what is masked by mistake?
4. Look at the three lines of the call, then at the log line.

## Expected output
```
12 messages with 17 pieces of personal data

Two patterns only:      Masked: 6 of 17
With the customer list: Masked: 12 of 17
   P08 ['Dusan Petrov']
   P09 ['five five five, oh one eight four']
   P10 ['priya at blueoak dot example']
   P11 ['1420 Alder Street']
   P12 ['Marya']
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add a pattern for street addresses. What does it hit by mistake?
- Which of your own data fields would you not send to a model at all?

## What this lab covers
Mask personal data with simple patterns and a list of names, and measure what is left.

## How to run
Follow the steps in this README.
