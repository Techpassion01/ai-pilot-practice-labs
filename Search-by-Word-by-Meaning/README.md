# Search by Word, by Meaning, and by Both: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Run three kinds of search on the same passages and compare them.

## What's inside
| Folder / file | What it is |
|---|---|
| `three_searches.ipynb` | The notebook of this demo |
| `knowledge.py` | Builds the knowledge store and searches it by word, by meaning, and by both |
| `data/passages.csv` | Eleven policy sections and ten price lines, ready to load |
| `data/eight_questions.csv` | Eight questions with the right passage |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `three_searches.ipynb` in this folder.

## Steps (same order as the video)
1. Guess for each question which search will find it.
2. Search by word. Try small and capital letters.
3. Search by meaning and look at the distances.
4. Compare the three searches in the table.

## Expected output
<!-- expected: three_searches -->
```text
21 passages

RH-30      ['price-RH-30']
rh-30      []
deposit    ['policy-3']
insurance  []

Can I get my money back if the job is called off?
   policy-6       distance 0.60
   policy-1       distance 0.68
   policy-9       distance 0.70
Price for the RH-30 for three days?
   price-SK-75    distance 0.52
   price-RH-30    distance 0.54
   price-PC-90    distance 0.58
What is the capital of France?
   price-CM-9     distance 0.92
   price-GN-7     distance 0.92
   price-GN-20    distance 0.93

by word:    ['price-RH-30', 'policy-3', 'policy-4']
by meaning: ['price-SK-75', 'price-RH-30', 'price-PC-90']
by both:    ['price-RH-30', 'price-SK-75', 'policy-3']

                                            question        right by_word  \
0                Price for the RH-30 for three days?  price-RH-30       1   
1                           SL-26 price for one week  price-SL-26       1   
2                    How late can I cancel for free?     policy-6       2   
3  Can I get my money back if the job is called off?     policy-6       -   
4                             Can you ship it to us?     policy-7       -   
5  What do you charge to bring the machine to my ...     policy-7       1   
6                          Who pays for a flat tire?     policy-4       1   
7     Do I have to fill the tank before I return it?     policy-8       1   

   by_meaning  by_both  
0           2        1  
1           2        1  
2           1        1  
3           1        1  
4           1        1  
5           2        1  
6           2        1  
7           1        1

by_word     first place 5 of 8 | in the first three 6 of 8
by_meaning  first place 4 of 8 | in the first three 8 of 8
by_both     first place 8 of 8 | in the first three 8 of 8
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add two questions of your own to `data/eight_questions.csv`.
- Find a question that all three searches miss.

## What this lab covers
Run three kinds of search on the same passages and compare them.

## How to run
Follow the steps in this README.
