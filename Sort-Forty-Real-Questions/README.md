# Sort Forty Real Questions from the Service Desk: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Use a model for the first sort of forty questions, and your own judgment for the final one.

## What's inside
| Folder / file | What it is |
|---|---|
| `sort_questions.ipynb` | The notebook of this demo |
| `data/` | Forty invented questions from the rental desk |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `sort_questions.ipynb` in this folder.

## Steps (same order as the video)
1. Read ten questions yourself before you run anything.
2. Let the model sort all forty and check that no line is missing.
3. Look at each difference and decide.
4. Name the three most common needs.

## Expected output
```
40 questions
Without a group: 0
The same group: <number> of 40

Price           9
Availability    8
Change          7
Delivery        5
Breakdown       4
Return          3
Invoice         2
Safety          2

Top three: Price, Availability, Change - 24 of 40 questions
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Remove the group Safety from the list. Where do Q39 and Q40 go?
- Sort the questions a second time and count how many change their group.

## What this lab covers
Use a model for the first sort of forty questions, and your own judgment for the final one.

## How to run
Follow the steps in this README.
