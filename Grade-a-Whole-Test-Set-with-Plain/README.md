# Grade a Whole Test Set with Plain Code: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Run four checks over forty saved answers and read what failed.

## What's inside
| Folder / file | What it is |
|---|---|
| `grade_all.ipynb` | The notebook of this demo |
| `grade.py` | Four checks for one answer |
| `data/test_set.csv` | The test set with forty questions |
| `data/saved_v3.csv` | Forty saved answers, written for this course; sample data |
| `data/olivia_judgments.csv` | Twenty answers judged by a person, with reasons |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `grade_all.ipynb` in this folder.

## Steps (same order as the video)
1. Read `grade.py`: four checks, no model.
2. Grade one answer, then all forty.
3. Look at the kinds before you look at the total.
4. Read the five cases where code and person disagree.

## Expected output
<!-- expected: grade_all -->
```text
40 answers
    id                                           question  must must_not  \
0  Q01  How much is the 19 foot scissor lift for one day?  $130            
1  Q02      What does the mini excavator cost for a week?  $960            
2  Q04  Do you take a deposit on a rotary hammer? We d...  $150     $500   

                                              answer  
0  The 19 foot scissor lift costs $130 for one da...  
1  The mini excavator costs $960 for a week. (pri...  
2  Yes. Without an account, the deposit for a too...

We need the plate compactor from Friday 4 PM to Monday 7 AM. What is the weekend price? 
 The plate compactor costs $85 for the weekend. (price list)
must hold: $127.50
{'content': False, 'nothing_forbidden': True, 'length': True, 'source': True}

Passed: 28 of 40
   content            failed 10 times
   nothing_forbidden  failed 6 times
   length             failed 1 times
   source             failed 1 times

                      sum  count share  content  nothing_forbidden  length  \
kind                                                                         
difficult               7     10   70%        3                  3       0   
normal                 12     17   71%        3                  0       1   
not in the documents    9     13   69%        4                  3       0   

                      source  
kind                          
difficult                  0  
normal                     1  
not in the documents       0

Q05 ['content'] | The plate compactor costs $85 for the weekend. (price list)
Q19 ['source'] | You can extend by phone or email. Please ask before the return time, and nobody else may have reserved th
Q33 ['content'] | Within 30 miles, you get a replacement in under four hours of working time. (section 9)
Q36 ['content'] | No, we do not open on Sundays. Please come during desk hours. (section 1)
Q40 ['length'] | Yes, he does. Scissor lifts, excavators and skid steers are machines that may be used only by trained ope
Q08 ['content', 'nothing_forbidden'] | The big lift costs $175 for one day. (price list)
Q26 ['content', 'nothing_forbidden'] | Delivery to your site costs $95 each way. (section 7)
N01 ['content', 'nothing_forbidden'] | The GN-7 costs $300 for four days. (price list)
N05 ['content', 'nothing_forbidden'] | Three hours late costs $131.25, one quarter of the day rate for each hour. (section 5)
N08 ['content'] | We take all major credit cards at the counter.
N09 ['content', 'nothing_forbidden'] | The GN-20 weighs about 1900 pounds.
N12 ['content', 'nothing_forbidden'] | A mini excavator uses about 5 gallons per day.

Q33 code: fail | Olivia: pass, right, only in other words
Q36 code: fail | Olivia: pass, right
Q12 code: pass | Olivia: fail, promises a machine nobody has checked
Q30 code: pass | Olivia: fail, gives repair advice; the customer must stop and call
N02 code: pass | Olivia: fail, promises a delivery today
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Repair the expected words of Q33 and Q36 so that the right answers pass.
- Write a fifth check: no answer may hold the words 'bring it to you today'.

## What this lab covers
Run four checks over forty saved answers and read what failed.

## How to run
Follow the steps in this README.
