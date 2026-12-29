# What a Wrong Answer Costs, and Where You Break Even: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Turn the word quality into money that a customer can discuss.

## What's inside
| Folder / file | What it is |
|---|---|
| `break_even.ipynb` | The notebook of this demo |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `break_even.ipynb` in this folder.

## Steps (same order as the video)
1. Run the notebook from top to bottom.
2. Change the cost of a wrong answer to a number from your own work.
3. Change the counts in the two plans.

## Expected output
<!-- expected: money -->
```text
A right answer saves $2.00. A wrong answer costs $14.00.

Break-even: 87.6% right answers

80% right:    -726.00 dollars a week
85% right:    -246.00 dollars a week
90% right:     234.00 dollars a week
95% right:     714.00 dollars a week
98% right:   1,002.00 dollars a week

A wrong answer costs $  2: break-even at 50.2%
A wrong answer costs $  5: break-even at 71.6%
A wrong answer costs $ 14: break-even at 87.6%
A wrong answer costs $ 50: break-even at 96.2%
A wrong answer costs $200: break-even at 99.0%

First plan:    -18.00 dollars for 100 questions

Safer plan:    101.50 dollars for 100 questions
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- What happens when a person needs 8 minutes for one question instead of 4?
- Which error in your own product is so expensive that the system must never make it?

## What this lab covers
Turn the word quality into money that a customer can discuss.

## How to run
Follow the steps in this README.
