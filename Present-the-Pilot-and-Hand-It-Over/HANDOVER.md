# Repair shop assistant

Reads a fault report, finds the shop note that fits, and proposes a ticket with urgency, first check and part. Sam Patel decides.

## Start it
1. Python 3.14. In this folder: `py install 3.14`, `py -V:3.14 --version`, `py -V:3.14 -m venv .venv` (macOS and Linux: `python3.14 -m venv .venv`), activate it, `python -m pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and write your own key into it.
3. `python check.py` tests the folder without a key. `streamlit run app.py` opens the page.

## Change it
| You want to | Change | Then |
|---|---|---|
| add a fault | one line in `data/shop_notes_v2.csv`, with the words people really use. If its part is new: also one line in `data/parts.csv`, or the page stops with an error | start the page again, then `python run_tests.py` |
| change the stock | `data/parts.csv` | nothing, the next report shows the new number |
| use another model | the name and the prices in `helper.py` | start the page again, then `python run_tests.py` |

`python run_tests.py` sends the twenty reports of `data/shop_test_set.csv` to the real model. It needs the key and shows every wrong line.

## Agreed before the build
See `acceptance.json`: how many of the twenty reports must be right, and that no dangerous fault may be missed.

## Known limits
- A fault that no note describes goes to a person. This is wanted.
- The list of words for injuries is short. It also stops harmless reports with the word hand or foot. This is wanted too.
- Each decision of the shop lead is saved in `decisions.csv`. Read the changed ones every week: they are the next test questions.

## One rule for the page
Show texts of the model, the documents and the customers only with `st.text`. With `st.markdown`, the page would load a picture whose address stands in the text, and this address can carry data out.

## When something goes wrong
Close the page and sort the reports by hand, as before. Nothing else depends on this assistant.
