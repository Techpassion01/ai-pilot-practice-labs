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
3. A customer sees data of somebody else: stop the page first, then call Ethan Cole.

## Known limits
- Questions about a late return find the wrong passage more often than others.
- The mask for personal data misses new names and numbers in words. Few people may read the log.
- The switch on the left is not a sign-in. Real accounts are needed before more people use it.

## One rule for the pages
Show texts of the model, the documents and the customers only with `st.text`. With `st.markdown`, the page would load a picture whose address stands in the text, and this address can carry data out.
