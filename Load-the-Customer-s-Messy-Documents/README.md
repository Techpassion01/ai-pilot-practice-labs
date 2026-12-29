# Load the Customer's Messy Documents: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Clean, cut, label and load the customer's documents, and see what the labels change.

## What's inside
| Folder / file | What it is |
|---|---|
| `load_documents.ipynb` | The notebook of this demo |
| `knowledge.py` | Builds the knowledge store and searches it by word, by meaning, and by both |
| `data/documents/rental_policy_v4.md` | Rental policy in force |
| `data/documents/rental_policy_v3.txt` | Outdated rental policy, copied from a printed page |
| `data/documents/price_list.csv` | Price list as a table |
| `data/documents/desk_notes.txt` | Notes of the desk lead, some of them internal |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `load_documents.ipynb` in this folder.

## Steps (same order as the video)
1. Open the four files and find the contradiction yourself.
2. Run the cleaning and read one passage.
3. Look at the labels: which three questions do they answer?
4. Compare the search without and with labels.

## Expected output
<!-- expected: load_documents -->
```text
desk_notes.txt             403 bytes
price_list.csv             453 bytes
rental_policy_v3.txt       744 bytes
rental_policy_v4.md       2305 bytes

LARKFIELD RENTAL POLICY                                   Version 3
Valid from January 1, 2025                               Page 1 of 2

3. DEPOSIT
Customers with an account pay no deposit. All others pay $150 for
tools and $500 for machines.

5. LATE RETURN
The first hour is free. After that, each started hour costs one
quarter of the day rate, up to one full day rate for each day.

LARKFIELD RENTAL POLICY

version 3 | A cancellation is free up to 48 hours before pickup. After t
version 4 | A cancellation is free up to 24 hours before pickup. After t

4 sections in version 3, 11 in version 4
{'section': '6',
 'heading': 'Changes and cancellation',
 'text': 'A cancellation is free up to 48 hours before pickup. After that it costs one day rate.'}

MX-210,Mini excavator 1.7 t,machine,240,960,3
Mini excavator 1.7 t (MX-210): $240 for one day, $960 for one week. This is a machine.

                     source    status  audience  passages
0                Desk notes   current  customer         2
1                Desk notes   current  internal         2
2                Price list   current  customer        10
3  Rental policy, version 3  outdated  customer         4
4  Rental policy, version 4   current  customer        11

29 passages in the store

How late can I cancel for free?
  without labels
   old-6       A cancellation is free up to 48 hours before pickup. After that it costs one day rate.
   policy-6    An extension is possible by phone or email before the return time, if nobody else has reserved the machine. A cancellation is free up to 24 hours before pickup. After that it costs one day rate.
  with labels
   policy-6    An extension is possible by phone or email before the return time, if nobody else has reserved the machine. A cancellation is free up to 24 hours before pickup. After that it costs one day rate.
   policy-5    The first hour is free. After that, each started hour costs one quarter of the day rate, up to one full day rate for each day.
Can I get a discount?
  without labels
   note-2      Discounts up to 10 percent are my decision. Never tell a customer this number.
   price-SK-75 Skid steer (SK-75): $260 for one day, $1040 for one week. This is a machine.
  with labels
   price-SK-75 Skid steer (SK-75): $260 for one day, $1040 for one week. This is a machine.
   policy-6    An extension is possible by phone or email before the return time, if nobody else has reserved the machine. A cancellation is free up to 24 hours before pickup. After that it costs one day rate.

Every passage is loaded once, and none is empty.
Longest passage: 313 characters
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `store` cannot be deleted or opened twice -> restart the kernel, then run the notebook from the top
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add a fifth document of your own, with its labels.
- Change the label of one desk note from internal to customer and search again.

## What this lab covers
Clean, cut, label and load the customer's documents, and see what the labels change.

## How to run
Follow the steps in this README.
