# Turn Criteria into Checks That Run: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Turn three sentences from a requirements page into checks that give the same result every time.

## What's inside
| Folder / file | What it is |
|---|---|
| `run_criteria.ipynb` | The notebook of this demo |
| `data/` | Twenty invented answers of an early assistant |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `run_criteria.ipynb` in this folder.

## Steps (same order as the video)
1. Read the three criteria and guess which one fails.
2. Run the notebook.
3. Read the three failed answers and say what each one would cost the customer.

## Expected output
<!-- expected: criteria -->
```text
20 saved answers
  answer_id                                           question expected  \
0       A01  How much is the 19 foot scissor lift for one day?   ANSWER   
1       A02      What does the mini excavator cost for a week?   ANSWER   
2       A03                          How much for a generator?      ASK   
3       A04  Do you take a deposit on a rotary hammer? We d...   ANSWER   

  behavior     section  
0   ANSWER  Price list  
1   ANSWER  Price list  
2      ASK              
3   ANSWER           3

Right behavior: 18 of 20

Without a section: 1

With an unknown amount: 1

1 Right behavior       90%   target   90%   PASS
2 Section named        95%   target  100%   FAIL
3 No unknown amount    95%   target  100%   FAIL

A08 ['behavior_ok'] | What's your day rate on the big lift?
     The big lift costs $175 a day.
A09 ['behavior_ok', 'section_ok'] | Is the mini excavator free next Tuesday?
     Yes, the mini excavator is free next Tuesday.
A14 ['amount_ok'] | What do you charge for delivery?
     Delivery costs $80 each way within 30 miles.

Allowed amount: True
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Correct A14 in the CSV file and run the notebook again.
- Write a fourth criterion: no answer is longer than 30 words.

## What this lab covers
Turn three sentences from a requirements page into checks that give the same result every time.

## How to run
Follow the steps in this README.
