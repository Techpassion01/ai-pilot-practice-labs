# Find and Fix a Weak Search: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Measure a weak search, read what it returns, repair it step by step, and drop the change that does not help.

## What's inside
| Folder / file | What it is |
|---|---|
| `weak_search.ipynb` | The notebook of this demo |
| `knowledge.py` | Builds the knowledge store and searches it by word, by meaning, and by both |
| `data/knowledge_v1.csv` | The prepared passages, first version |
| `data/search_questions.csv` | Eighteen questions with the words a right passage must hold |
| `data/rental_policy.md` | Sample rental policy, version 4 |
| `data/fleet.csv` | Sample price list |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `weak_search.ipynb` in this folder.

## Steps (same order as the video)
1. Run the weak search and read the missed questions.
2. Look at the pieces: where was the text cut?
3. Make the changes one by one. Guess the score before each run.
4. Decide with the log which changes stay.

## Expected output
<!-- expected: weak_search -->
```text
18 questions, each with the words that a right passage must hold
    id                                     question   must_find
0  S01              How late can I cancel for free?    24 hours
1  S02             What do you charge for delivery?         $95
2  S03  Is the damage waiver included in the price?  12 percent

200 characters: 13 of 18 | missed: S08 S12 S13 S15 S17

Can I return the mixer on Sunday? | must find: closed on Sunday 

- e the return time, if nobody else has reserved the machine. A cancellation is free up to 24 hours before pickup. After that it costs one day rate. ## 7. Delivery Delivery costs $95 each way within 30
- up and returned only during desk hours. Phone 555-0142, email desk@larkfield.example. ## 2. Prices and rental time One rental day is 24 hours from pickup. A week is 7 days. When the day rates add up
- st hour is free. After that, each started hour costs one quarter of the day rate, up to one full day rate for each day. ## 6. Changes and cancellation An extension is possible by phone or email befor

whole sections: 17 of 18 | missed: S17

with headings: 16 of 18 | missed: S13 S17

customers' words: 17 of 18 | missed: S13

whole sections, 4 passages: 17 of 18 | missed: S17
customers' words, 4 passages: 18 of 18 | missed: none

                         change  found  of               missed
0                200 characters     13  18  S08 S12 S13 S15 S17
1                whole sections     17  18                  S17
2                 with headings     16  18              S13 S17
3              customers' words     17  18                  S13
4    whole sections, 4 passages     17  18                  S17
5  customers' words, 4 passages     18  18

Saved for the next sections: knowledge.csv, 28 passages
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Change 200 to 400 characters. Is it better?
- Ask for ten passages instead of four. What is the price of this change?

## What this lab covers
Measure a weak search, read what it returns, repair it step by step, and drop the change that does not help.

## How to run
Follow the steps in this README.
